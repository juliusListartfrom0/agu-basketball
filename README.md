# AGU Basketball · 0.3.0

Use Codex and Astra to review a basketball game with local evidence, resumable drafts and auditable reports. 默认安装视频复核、统计审核两个 Skill 和 28 个本地 MCP 工具。无需启动 FastAPI，无需模型权重。需要 Python 3.12、uv 和支持 `codex plugin` 的 Codex CLI。仅使用 stdio 时无需 Codex CLI。

Skill 告诉 Astra 如何复核和处理不确定项。MCP 把具体操作交给本地 Python 代码，负责建立视频索引、生成证据、保存进度和复算统计。模型由客户端提供。首次体验可全程使用合成数据。

## 快速安装 · Quick start

On Apple Silicon the pinned PyAV wheel requires macOS 14 or later. Apple 芯片请使用 macOS 14 或更高版本。本仓库的安装入口为 `scripts/run_workflow.py`。安装只需本项目和锁定的依赖，不需要原 AGU 服务仓库或它的 Git 历史。

Use a permanent directory for the unpacked ZIP or source checkout. Verify the ZIP against its separately provided SHA-256 first. The portable ZIP includes sbom.cdx.json. The Git checkout uses uv.lock. Keep the hidden `.agents` folder. Run commands at the package root. Choose **one** setup below. 安装时保留隐藏目录。源码包与 Git 仓库二选一。

查看解压后根目录。含 `requirements.txt` 和 `SHA256SUMS` 的是便携包。含 `pyproject.toml` 和 `uv.lock` 的是完整源码，用 Git checkout 步骤。两种包都要保留 `.agents`，请勿只复制可见文件。

**Portable ZIP** · 在解压目录中首次创建项目环境。Python and uv must be on PATH.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv --require-hashes -r requirements.txt
```

**Git checkout** · 已有开发环境时用 inexact 保留现有可选依赖。

```sh
uv sync --locked --no-dev --inexact --extra codex
```

## 首次体验 · Synthetic demo

两种安装方式均可使用下面的命令。请选择有写入权限的私有父目录，`../agu-demo` 必须尚不存在。前两步可以独立运行。后两步会使用支持插件的 Codex CLI（测试版本 0.135.0），其中 `install` 会修改当前 Codex 配置。如果只想查看本机文件，请给 `install` 加上 `--prepare-only` 并跳过最后一步。

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py doctor
.venv/bin/python scripts/run_workflow.py demo ../agu-demo
.venv/bin/python scripts/run_workflow.py install --media ../agu-demo/media --state ../agu-demo/state
codex plugin list -m agu-local
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py doctor
.\.venv\Scripts\python.exe scripts/run_workflow.py demo ..\agu-demo
.\.venv\Scripts\python.exe scripts/run_workflow.py install --media ..\agu-demo\media --state ..\agu-demo\state
codex plugin list -m agu-local
```

`doctor` checks Python, SQLite, required imports, libx264 and FFV1 encoders, the two local Skills and CLI presence. Expect `plugin` to be `0.3.0`. If `codex_cli` is false, the demo and standalone stdio still work. For a missing Skill, extract the entire matching archive again, including hidden files.

Open the HTML file at the printed `path`. The demo contains 20 synthetic grayscale frames over two seconds, without sound. In a new Codex session, ask “对 demo 只调用 review_summary 和 box_score，解释未决事件，不修改账本”。Expect `frames=20`, `events=1` and `reviewed=0`. The single pending shot has no confirmed outcome or player.

## 使用自己的录像 · Authorized footage

先核对[媒体授权和保留范围](THIRD_PARTY_NOTICES.md)。如已注册演示插件，先按下文执行 `uninstall`。只做过 `--prepare-only` 可直接安装。为真实比赛另选两个互不包含的私有目录，素材目录须已存在。请替换示例路径。PowerShell 用户将解释器改为 `.\.venv\Scripts\python.exe`。

```sh
.venv/bin/python scripts/run_workflow.py install --media "/path/to/footage" --state "/path/to/private-state"
```

Re-running the same install reuses its registered marketplace. If the settings, source, or version changed, back up your ledger and follow the upgrade procedure. If a marketplace with the same name is unrecognized, the installer will leave it alone. 重复安装请保留相同的参数和目录。旧版或来源不明的同名市场需要先手动核对。

Open a **new Codex session**. Try “List my authorized clips without indexing them”, “Resume the last draft for game g1” or “Explain the score gap and export a private report”. 也可以说“列出授权目录里的视频，先别建索引”“续看 g1 上次未完成的回合”“核对比分差额，导出本地报告”。The model can only judge evidence it actually receives. Model access is supplied by the client. Verify tool availability separately.

## 权限、升级和卸载 · Privacy and lifecycle

- The installer creates a machine-local marketplace under the private state directory and registers it in the current Codex profile. `--prepare-only` skips registration. Paths in the resulting manifest point to this interpreter and checkout. Never distribute that manifest, your ledger, media, identity data or exports. Keep the original files and their paths stable.
- 媒体路径由 `--media` 或 `BASKETBALL_MEDIA_ROOT` 指定。账本路径由 `--state` 或 `BASKETBALL_WORKFLOW_ROOT` 指定，缺省为当前目录下的 `analysis_outputs/workflow`。命令行优先，工具不加载项目 .env。两个目录需分开，不能互相包含。
- Processing and storage are local. Tool results, paths, frames or sound shared with a model may leave the device through the client. Only share authorized material. 仅限本地时，不将素材或身份信息交给可能上传内容的工具。导出、草稿同步、发布与回退各需相应授权。
- Close active reviews and back up the private state directory before upgrading. Verify `codex plugin marketplace list` identifies your AGU marketplace. Remove the old registration with the command below, then install from the new version with the **same media and state paths**. For a legacy 0.2 installation, run the two Codex commands below instead. No schema migration is required from 0.2. Reopen a session and compare game ID, revision and latest checkpoint. Keep the previous installation for rollback.
- 卸载只移除 Codex 注册。保留本机配置副本、账本、素材和报告。若市场名已被其他项目占用，先核对来源，不要移除其他项目的市场。

```sh
.venv/bin/python scripts/run_workflow.py uninstall
```

**Legacy 0.2 or an earlier unmarked candidate** · 仅在核实来源属于自己的 AGU 后，手动解除旧版注册

```sh
codex plugin remove agu-basketball@agu-local
codex plugin marketplace remove agu-local
```

If installation was interrupted, inspect `codex plugin marketplace list` and repeat the same install command on the verified source. If imports fail, reinstall dependencies with the matching command above. If a media file changes, keep the original evidence and start a new game ID. Missing optional OCR leaves scores unknown. The repository checkout supports `uv sync --locked --no-dev --inexact --extra codex --extra ocr`.

## 数据范围 · What the client receives

`box_score` replaces bound accounts with revision-local labels such as P001. Do not reuse these as account IDs. Authorized draft handoff uses actual IDs only for actors included in the statistics. A private report may contain free text, recording times, evidence references and anonymous track names. Treat it as private even after pseudonymization.

工具按需返回媒体文件名、证据文件路径、复核说明和草稿内容。请使用匿名比赛编号和场上代号，不要在备注中写入个人资料。球员账号在 `box_score` 中以当前版本内的代号显示。新建账本、索引、导出文件和市场配置 JSON 在 POSIX 系统上仅限当前用户读写。Windows 用户请检查私有目录的访问权限。已有文件权限不会自动修改。请选择私有目录，安装时和独立启动时都要将素材与状态分开。旧配置如有嵌套，请在停用旧进程后备份并将整个状态目录移到素材目录之外，保持原片路径不变。

## 独立 MCP · Standalone use

Launch the absolute path to the project Python with arguments `-B`, the absolute path to `scripts/run_workflow.py`, and `local`. Set both root variables above in the client's server environment. Use stdio. Do not expose it as a network service. Inspect `tools/list` and [all 28 examples](docs/workflow-tools.md). The ZIP includes the input schemas. Check the workflow version with `.venv/bin/python scripts/run_workflow.py --version`.

## 可选交接 · Operator access

`--with-handoff` adds the optional third Skill and separate operator server. It requires a separately deployed, authorized gateway and runtime configuration for `BASKETBALL_HANDOFF_URL`, `BASKETBALL_HANDOFF_ENVIRONMENT` and `BASKETBALL_HANDOFF_TOKEN`. No gateway, credentials or cloud writes are installed by default. Review-only exports always carry `independent_acceptance_passed=false`. 本地复核不能作为模型自主准确率证明。

请先阅读[交接数据和七个独立工具](docs/workflow-tools.md#optional-handoff)。使用独立操作员环境，避免把网关令牌传给日常复核进程。

AGU source is licensed under MIT. See [LICENSE](LICENSE) and [third-party terms and media permissions](THIRD_PARTY_NOTICES.md). No model, weights, dependency binaries or real footage are bundled.
