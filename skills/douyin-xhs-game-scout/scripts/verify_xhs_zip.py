"""Check one local Xiaohongshu dist directory against its ZIP. No extraction."""
import argparse
import hashlib
import json
from pathlib import Path
import stat
import sys
from zipfile import BadZipFile, ZipFile


def digest(stream):
    h = hashlib.sha256()
    for data in iter(lambda: stream.read(1024 * 128), b""):
        h.update(data)
    return h.hexdigest()


def require(ok, why):
    if not ok:
        raise ValueError(why)


def compare(root, package):
    require(root.is_dir() and package.is_file(), "需要已构建的目录和 ZIP 文件")
    require(root not in package.parents, "交付 ZIP 应放在 dist 之外")
    files = {}
    folders = set()
    for path in root.rglob("*"):
        key = path.relative_to(root).as_posix()
        require(not path.is_symlink() and not getattr(path, "is_junction", lambda: False)()
                and root in path.resolve().parents, f"目录里包含链接或越界路径 {key}")
        if path.is_dir():
            folders.add(key)
        else:
            require(path.is_file(), f"非常规文件 {key}")
            files[key] = path
    require("index.html" in files, "构建目录根部缺少 index.html")
    checked, seen = set(), set()
    unpacked = 0
    with ZipFile(package) as archive:
        for item in archive.infolist():
            raw = item.orig_filename
            key = raw[:-1] if item.is_dir() else raw
            require(raw == item.filename and "\\" not in key and ":" not in key
                    and all(part not in ("", ".", "..") for part in key.split("/")),
                    f"无效压缩路径 {raw!r}")
            require(key.casefold() not in seen, f"重复条目或大小写冲突 {key}")
            seen.add(key.casefold())
            kind = stat.S_IFMT(item.external_attr >> 16)
            require(kind in (0, stat.S_IFDIR if item.is_dir() else stat.S_IFREG)
                    and not item.flag_bits & 1, f"拒绝链接、特殊文件或加密条目 {key}")
            if item.is_dir():
                require(key in folders and item.file_size == 0, f"多余或异常目录 {key}")
                continue
            require(key in files, f"多余条目 {key}")
            local = files[key]
            require(item.file_size == local.stat().st_size, f"大小不同 {key}")
            with archive.open(item) as zipped, local.open("rb") as direct:
                require(digest(zipped) == digest(direct), f"内容不同 {key}")
            unpacked += item.file_size
            checked.add(key)
    missing = sorted(files.keys() - checked)
    require(not missing, f"缺少文件 {missing}")
    with package.open("rb") as fp:
        return dict(match=True, files=len(checked), unpacked_bytes=unpacked,
                    zip_bytes=package.stat().st_size, zip_sha256=digest(fp))


def main():
    for stream in (sys.stdout, sys.stderr):
        if not stream.isatty():
            stream.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dist", type=Path)
    ap.add_argument("zip", type=Path)
    args = ap.parse_args()
    try:
        result = compare(args.dist.resolve(), args.zip.resolve())
    except (BadZipFile, OSError, ValueError, RuntimeError, EOFError) as exc:
        print(json.dumps(dict(match=False, error=str(exc)), ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
