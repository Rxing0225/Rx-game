# Rx-game

为抖音小站和小红书小工具筛选原创小游戏的 Codex Skill。优先考虑抖音推荐流里一次点击能产生什么变化，同时给出能在小红书独立使用的玩法。

**默认先给 3 个候选，推荐 1 个。等你选定后，才开始开发、测试和打包。**

[查看 Skill v1.1](skills/douyin-xhs-game-scout/SKILL.md) · [浏览 200 个玩法机制](skills/douyin-xhs-game-scout/references/mechanics.md) · [查看资料来源](skills/douyin-xhs-game-scout/references/sources.md)

## 安装

在 Codex 中发送这条指令。

```text
请用 $skill-installer 安装 https://github.com/Rxing0225/Rx-game/tree/main/skills/douyin-xhs-game-scout
```

也可以下载仓库并解压，将 `skills/douyin-xhs-game-scout` 整个目录复制到 `$CODEX_HOME/skills/`（默认是 `~/.codex/skills/`）。保留目录结构。如果已安装同名版本，请先备份自己的修改。重启 Codex 后，用 `$douyin-xhs-game-scout` 调用。

## 从选题到交付

**第一步，找题。** 可以直接发送下面这句话，也可以加上题材或玩法限制。

```text
用 $douyin-xhs-game-scout 找 3 个值得做的小游戏。手机竖屏，单手能玩，结合国内热点和真实评论推荐 1 个，等我选。
```

每轮查 [itch.io](https://itch.io/)、[Poki 中文站](https://poki.com/zh) 和 [CrazyGames.org](https://www.crazygames.org/)，再对照国内话题和实际评论。候选会说明玩家要做的决定、抖音外层和详情的差异、小红书能留下的成果、开发成本和主要风险。若某站不可用或评论不可见，结果会注明证据缺口。

**第二步，比较。** 追问某个方向不会触发开发。

```text
展开 B。第一下点错会发生什么？进入详情后，玩家有什么新选择？小红书版怎么让人愿意再试？
```

**第三步，选定。** 可在同一对话里指定范围和停止点。

```text
就选 B，开发双端版本，完成测试和本地打包。列出已验证和未验证的设备，不上传、不发布。
```

## 按需使用

| 任务 | 说明 |
| --- | --- |
| 选题与证据 | [三站调研、国内评论与候选比较](skills/douyin-xhs-game-scout/references/discovery.md) |
| 双端制作 | [交互、平台自检、构建与验收](skills/douyin-xhs-game-scout/references/delivery.md) |
| 体验审查 | [沿玩家路径检查并复测](skills/douyin-xhs-game-scout/references/review.md) |
| 活动与素材 | [核对赛道、计数条件和使用范围](skills/douyin-xhs-game-scout/references/campaign.md) |
| 展示与复盘 | [内容与指标](skills/douyin-xhs-game-scout/references/creator.md) · [发布准备和复盘](skills/douyin-xhs-game-scout/references/operations.md) |

实时选题需要联网。离线时可利用机制索引构思，不能据此判断近期热度。实际构建与平台验证取决于本机工具、目标平台版本和账号权限。仓库附带的 [小红书 ZIP 校验脚本](skills/douyin-xhs-game-scout/scripts/verify_xhs_zip.py) 使用 Python 3.10+ 标准库，核对入口、文件路径和内容一致性。真机手感和平台审核需另外验证。

[GameDev Craft Audit](https://github.com/ndragun92/gamedev-craft/tree/main/skills/gamedev-craft-audit) 是可选的独立审查工具。未安装时可按内置清单检查。仓库未打包第三方技能、游戏素材或平台 SDK。引用的案例和活动规则保留来源与核查日期，实际使用时请核对当期规则和授权范围。
