# 安装 AGU Basketball 0.3.0

[中文首页](../README.md) · [English guide](install.en.md) · [排查问题](#help) · [升级与卸载](#upgrade)

首次使用，先选一种安装方式，再运行本地演示。想让模型访问比赛时，才需要连接客户端。

1. 安装 [uv](https://docs.astral.sh/uv/getting-started/installation/)，重新打开终端，运行 `uv --version`。项目使用 Python 3.12，如缺少可运行 `uv python install 3.12`。Apple 芯片需要 macOS 14 或更高版本。
2. 选择私有、可写、能长期保留的目录。首次安装通常需要联网下载依赖。便携包内有锁定版本和哈希，不含 Python 或依赖二进制文件。
3. 根据根目录文件选择 **[便携 ZIP](#zip)** 或 **[完整源码](#source)**。只走一条路径。后续命令都在含 `scripts/run_workflow.py` 的项目根目录执行，无需激活环境。

## ZIP

从 [v0.3.0 Release](https://github.com/juliusListartfrom0/agu-basketball/releases/tag/v0.3.0) 下载 [agu-basketball-0.3.0.zip](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip) 和 [同名 .sha256 文件](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip.sha256)，放在同一目录。GitHub 自动生成的 **Source code** 走[完整源码](#source)步骤。

在下载目录中选一条命令。macOS 和 Linux 应显示 `OK`。PowerShell 用户请核对输出与校验文件第一列的 64 位哈希，忽略字母大小写。若不一致，请停止安装并重新下载。

| 系统 | 校验命令 |
| --- | --- |
| macOS | `shasum -a 256 -c agu-basketball-0.3.0.zip.sha256` |
| Linux | `sha256sum -c agu-basketball-0.3.0.zip.sha256` |
| Windows PowerShell | `Get-FileHash .\agu-basketball-0.3.0.zip -Algorithm SHA256` |

完整解压，保留隐藏的 `.agents` 目录。进入含 `requirements.txt`、`sbom.cdx.json` 和 `SHA256SUMS` 的目录。首次安装运行以下命令，已有本包的 `.venv` 时只重跑第二行。

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv --require-hashes -r requirements.txt
```

接下来直接[运行演示](#demo)。

<a name="source"></a>

## 完整源码

适用于 Git 克隆、GitHub 的 Download ZIP 或 Release 的 Source code。进入含 `pyproject.toml`、`uv.lock` 和 `.agents` 的目录。`--inexact` 会保留已安装的可选依赖。

```sh
uv sync --locked --no-dev --inexact --extra codex
```

<a name="demo"></a>

## 运行演示并检查结果

如果刚按首页生成了报告，可直接跳到 [Codex](#codex)。否则选择适合自己系统的一组命令。`../agu-demo` 是项目旁边的新目录，若已存在，请换一个名称，并同步修改后续路径。

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py doctor
.venv/bin/python scripts/run_workflow.py demo ../agu-demo
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py doctor
.\.venv\Scripts\python.exe scripts/run_workflow.py demo ../agu-demo
```

- `doctor` 检查 Python、SQLite、依赖、libx264 与 FFV1 编码器、两个本地 Skill 和 Codex CLI 是否在 PATH 中。正常时 `plugin` 为 `0.3.0`。`codex_cli: false` 不影响演示或独立 MCP。
- `demo` 输出一行 JSON。复制 `path` 对应的文件路径，用浏览器打开本地 `index.html`。报告与校验清单保存在 `../agu-demo/state/exports/demo/` 下。`independent_recount_differences: []` 表示两次复算一致。
- 示例是 2 秒无声灰度录像。报告顶部的「提交 1/2 窗口」表示两段中有一段提交了记录。该记录仍待确认，所以完整复核数为 0。`independent_acceptance_passed: false` 是预期结果。只想体验本地报告，可以到这里结束。

## Codex

**这一步会修改当前 Codex 配置。** 安装支持插件的 [Codex CLI](https://developers.openai.com/codex/cli/)，运行 `codex plugin --help` 确认支持。已测试 0.135.0。若只想生成本机插件文件，给 `install` 追加 `--prepare-only`，跳过注册验证。

先运行 `codex plugin marketplace list`。如果已有 `agu-local`，请先核对来源。正在使用其他账本的用户可跳过演示注册，直接查看[切换目录](#media)。

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py install --media ../agu-demo/media --state ../agu-demo/state
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py install --media ../agu-demo/media --state ../agu-demo/state
```

1. 运行 `codex plugin list -m agu-local`，确认 `agu-basketball@agu-local` 显示 `installed, enabled`，版本为 `0.3.0`。
2. 打开新的 Codex 会话，确认可用工具中有 `review_summary` 和 `box_score`。
3. 发送“只读查询 demo 的 review_summary 和 box_score，解释待确认事件，不修改账本”。预期摘要含 `frames=20`、`events=1` 和 `reviewed=0`。`box_score` 中的 `pending` 表示该投篮仍待确认。更多用法见[对话示例](../README.md#在-codex-中试一试)。

<a name="media"></a>

## 切换到自己的录像

先阅读[媒体授权清单](../THIRD_PARTY_NOTICES.md)。客户端可能将文件名、证据、复核说明和草稿发给模型。如果授权仅限本机，请勿让可能上传内容的客户端访问资料。

1. 如果注册过演示插件，请先[解除注册](#upgrade)。只运行过 `demo` 或 `--prepare-only` 可跳过。
2. 在项目旁边新建 `game media`，只放获准处理的录像。另选 `game state` 保存账本、索引、证据和报告。可以替换这两个示例路径。素材目录必须已存在，状态目录可由安装器创建。两个目录不能相同或互相包含。
3. 运行下面的一组命令，重新打开 Codex 会话。以后不要移动项目、解释器或素材。用同样的设置重复安装会复用已注册市场。

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py install --media "../game media" --state "../game state"
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py install --media "../game media" --state "../game state"
```

先问“只列出授权目录顶层的视频”。`list_media` 只查当前指定目录中的 MOV、MP4、MKV 和 WebM。子目录须单独指定。请用新的比赛编号，保留 `demo` 原有的合成规则。录像内容变更时保留原片，另建比赛。

### 隐私与存储

命令行 `--media` 和 `--state` 优先于 `BASKETBALL_MEDIA_ROOT` 和 `BASKETBALL_WORKFLOW_ROOT`。状态目录缺省为当前工作目录下的 `analysis_outputs/workflow`。工具不读取项目 `.env`。旧配置若有嵌套，先停用进程、备份，再把整个状态目录移到素材目录外。

市场配置含本机绝对路径，请勿分享。POSIX 下新建的账本、索引、导出文件和市场配置 JSON 仅允许当前用户读写。已有文件权限保持不变。Windows 用户请核对目录访问权限。`box_score` 用 `P001` 等当前修订内的代号代替账号。导出仍可能包含自由文本、时间和轨迹标识，请保持私有。

<a name="help"></a>

## 排查问题

| 症状 | 处理方法 |
| --- | --- |
| 找不到 `requirements.txt` 或 `pyproject.toml` | 检查是否多解压了一层。根据包内文件重新选择 ZIP 或源码步骤。 |
| 缺少 Skill、依赖或编码器 | 重新完整解压并保留 `.agents`。确认使用本项目的 Python 3.12，重跑对应依赖安装和 `doctor`。 |
| 演示目录已存在 | 保留原目录，换新名称。查看旧报告时直接打开之前返回的 `path`。 |
| CLI 存在但没有插件命令 | 用 `codex plugin --help` 检查支持情况。也可使用下面的 stdio 配置。 |
| 安装中断或会话看不到工具 | 核对当前配置中的市场来源和插件状态。用原参数重试安装，再开新会话。 |
| 提示设置或版本变化 | 先备份账本并核对市场归属，再按下方步骤切换。 |
| OCR 不可用 | 基础安装保留未知比分。需要 OCR 时在完整源码目录运行 `uv sync --locked --no-dev --inexact --extra codex --extra ocr`。 |

<a name="upgrade"></a>

## 升级与卸载

关闭复核会话，备份整个状态目录。用 `codex plugin marketplace list` 确认 `agu-local` 属于本次安装。若来源不明，请勿删除。用当前安装的解释器解除注册。

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py uninstall
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py uninstall
```

卸载保留素材、账本、报告和本机市场文件。升级时保留旧安装以便回退，使用新版本和原有素材、状态路径重新安装。重开会话后核对比赛编号、修订号和最近检查点。

从 0.2 升级无需迁移账本。仅当已核实旧版或无标记的候选版属于自己的 AGU 时，使用以下两条命令代替上面的卸载命令。

```sh
codex plugin remove agu-basketball@agu-local
codex plugin marketplace remove agu-local
```

## stdio

独立 MCP 客户端无需 Codex CLI。为客户端添加一个本地 stdio 服务，按下表填写。请勿将它作为网络服务公开。

| 字段 | 值 |
| --- | --- |
| command | 本项目 `.venv/bin/python` 或 `.venv\Scripts\python.exe` 的绝对路径 |
| args | 依次传入三个独立参数 `-B`、`scripts/run_workflow.py` 的绝对路径、`local` |
| env | `BASKETBALL_MEDIA_ROOT` 和 `BASKETBALL_WORKFLOW_ROOT`，分别指向素材和状态目录的绝对路径 |

连接后用 `tools/list` 核对 [28 个工具](workflow-tools.md)。若指向演示目录，调用 `review_summary`，参数为 `{"game":"demo"}`。

### 可选交接

`install --with-handoff` 会增加第三个 Skill 和独立操作员服务。需要单独部署的授权网关及运行时的 `BASKETBALL_HANDOFF_URL`、`BASKETBALL_HANDOFF_ENVIRONMENT` 和 `BASKETBALL_HANDOFF_TOKEN`。请使用独立操作员环境。私有草稿会发送计入统计的球员真实账号。先了解[交接字段和权限](workflow-tools.md#optional-handoff)，草稿同步、发布、回退分别授权。
