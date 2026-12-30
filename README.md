# AGU Basketball

**中文** · [English](README.en.md) · [安装指南](docs/install.zh-CN.md) · [下载 v0.3.0](https://github.com/juliusListartfrom0/agu-basketball/releases/tag/v0.3.0)

用 Codex 和 Astra 复核篮球录像。你可以从比分差额找到需要回看的片段，接着上次的进度继续看球，最后导出能追溯到原片的统计报告。

例如，画面能确认进球，却看不清球衣号码。AGU 可以把已确认的分数计入球队，保留未知的球员身份，等你找到更多证据再更正。

## 从哪里开始

| 我想做什么 | 第一步 |
| --- | --- |
| 不装 Git，先看一份报告 | 下载[便携 ZIP](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip) 和[校验文件](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip.sha256)，按[便携包步骤](docs/install.zh-CN.md#zip)操作 |
| 已经装了 Git 和 uv | 运行下方的源码演示 |
| 已生成演示报告 | [在 Codex 中启用插件](docs/install.zh-CN.md#codex)，或[连接其他 MCP 客户端](docs/install.zh-CN.md#stdio) |
| 准备用自己的比赛录像 | [切换到授权素材目录](docs/install.zh-CN.md#media)，再试下面的对话 |

## 用源码生成第一份报告

准备 Git、[uv](https://docs.astral.sh/uv/getting-started/installation/) 和 Python 3.12。Apple 芯片需要 macOS 14 或更高版本。请在可写的私有目录中运行，确保 `agu-basketball` 和 `agu-demo` 还不存在。已克隆仓库的用户请在项目根目录从 `uv sync` 那行开始。

```sh
git clone https://github.com/juliusListartfrom0/agu-basketball.git
cd agu-basketball
uv sync --locked --no-dev --inexact --extra codex
uv run --no-sync python scripts/run_workflow.py doctor
uv run --no-sync python scripts/run_workflow.py demo ../agu-demo
```

用浏览器打开最后一条命令输出的 `path`，它指向 `index.html`。你会看到 **1 个待确认的投篮，0 个完整复核的窗口**。在「逐条待核」中能找到这次投篮。演示用 20 帧合成灰度画面展示证据不足时的处理方式。无需真实录像、模型权重或 Codex 账号。这一步不会注册插件。

## 在 Codex 中试一试

[注册插件](docs/install.zh-CN.md#codex)后打开新会话。演示比赛编号固定为 `demo`。先用这一句验证工具已连接。

> 只调用 review_summary 和 box_score 查看 demo。解释为什么有投篮记录却没有确认得分。不要修改账本。

切换到[自己的录像](docs/install.zh-CN.md#media)后，按需逐条尝试。将 `first.mkv` 换成第一步返回的相对路径，`game1` 换成自己的匿名比赛编号。

| 目标 | 可以这样说 |
| --- | --- |
| 先看目录 | 列出授权目录顶层的视频。先别建索引，也别读取画面。 |
| 建立索引 | 新建比赛 game1，把 first.mkv 作为第 1 节、第 1 段建索引。跟踪到结束，报告帧数和状态，暂不判定事件。 |
| 复核一段 | 只看 game1 的下一个待审窗口。给出可核实动作和对应帧号，把看不清的内容保留为未知。保存草稿并返回检查点，先别提交统计。 |
| 从草稿继续 | 查 game1 最近未提交的草稿，告诉我上次看到哪一帧。如果没有草稿，列出下一段待复核区间。 |
| 核对比分 | 我已核实 game1 终场主队 68 分、客队 66 分。请定位有差额的区间，列出需要回看的证据，不要补记得分。 |
| 导出报告 | 把 game1 当前版本导出为本地 HTML、CSV 和 JSON。告诉我报告路径、未决事件和未覆盖区间。不要同步或发布。 |

比分仅为示例。没有独立核实终场比分时，请省略数字。索引完成只表示已读取素材，复核进度要另看 `review_summary`。

## 工作方式与数据边界

两个 Skill 指导模型复核视频和审核统计。28 个本地 MCP 工具调用 Python 引擎生成证据、保存进度和复算账本。模型由客户端提供。无需启动 FastAPI。可选 OCR 和远程交接默认关闭。

素材和账本保存在本机。客户端可能将工具结果、文件名、画面或音频发给模型。请只处理已获授权的内容，保持报告私有。辅助复核结果不能证明模型自主判罚的准确率。

[28 个工具与 JSON 示例](docs/workflow-tools.md) · [排查问题](docs/install.zh-CN.md#help) · [升级与卸载](docs/install.zh-CN.md#upgrade) · [媒体权限与第三方说明](THIRD_PARTY_NOTICES.md) · [MIT 许可](LICENSE)
