# Install AGU Basketball 0.3.0

[English home](../README.en.md) · [中文指南](install.zh-CN.md) · [Troubleshooting](#help) · [Upgrade or uninstall](#upgrade)

Pick one installation method, then run the local demo. Connect a client only when you want a model to access a game.

1. [Install uv](https://docs.astral.sh/uv/getting-started/installation/), reopen your terminal and run `uv --version`. Use Python 3.12. If needed, run `uv python install 3.12`. Apple Silicon requires macOS 14 or later.
2. Choose a private, writable directory you can keep. The first installation typically needs internet access. The portable ZIP includes pinned versions and hashes. Python and dependency binaries are installed separately.
3. Choose the [portable ZIP](#zip) or [full source](#source) based on the files you have. Run subsequent commands in the directory containing `scripts/run_workflow.py`. No environment activation is required.

## ZIP

Download [agu-basketball-0.3.0.zip](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip) and the matching [checksum](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip.sha256) from the [v0.3.0 release](https://github.com/juliusListartfrom0/agu-basketball/releases/tag/v0.3.0) to the same folder. If you picked GitHub’s **Source code** archive, use the [source steps](#source).

Run one check in your download folder. Expect `OK` on macOS or Linux. In PowerShell compare all 64 digits of the hash with the first field of the checksum file, ignoring case. Stop and download again if they differ.

| Platform | Verification command |
| --- | --- |
| macOS | `shasum -a 256 -c agu-basketball-0.3.0.zip.sha256` |
| Linux | `sha256sum -c agu-basketball-0.3.0.zip.sha256` |
| Windows PowerShell | `Get-FileHash .\agu-basketball-0.3.0.zip -Algorithm SHA256` |

Extract everything, including the hidden `.agents` directory. Enter the folder containing `requirements.txt`, `sbom.cdx.json` and `SHA256SUMS`. For a new installation run both commands. If this package already has its own `.venv`, rerun only the second line.

```sh
uv venv --python 3.12 .venv
uv pip install --python .venv --require-hashes -r requirements.txt
```

Continue to the [demo](#demo).

<a name="source"></a>

## Full source

For a Git clone, GitHub Download ZIP or Release Source code archive, enter the directory containing `pyproject.toml`, `uv.lock` and `.agents`. The `--inexact` option preserves previously installed optional dependencies.

```sh
uv sync --locked --no-dev --inexact --extra codex
```

<a name="demo"></a>

## Run the demo and check the result

If you already created the report from the README, skip to [Codex](#codex). Otherwise use the commands for your platform. The new `../agu-demo` directory will sit beside the project. If it already exists, choose another name and adjust all later paths.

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

- `doctor` checks Python, SQLite, imports, the libx264 and FFV1 encoders, the two local Skills and whether the Codex CLI is on PATH. Expect `plugin` to be `0.3.0`. The demo and standalone MCP work with `codex_cli: false`.
- `demo` prints one JSON object. Open the file at `path` in your browser. The report and checksums are under `../agu-demo/state/exports/demo/`. An empty `independent_recount_differences` list means the two counts agree.
- The example is a two-second silent grayscale video with one pending event and zero fully reviewed windows. The Chinese heading `提交 1/2 窗口` means one of two windows has a submission. Open the adjacent `audit.json` and check `summary.submitted=1` and `summary.reviewed=0`. Expect `independent_acceptance_passed: false`. You can stop here to keep the demo local.

## Codex

**Registration changes the current Codex profile.** Install a plugin-capable [Codex CLI](https://developers.openai.com/codex/cli/) and check `codex plugin --help`. We tested 0.135.0. To generate files only, append `--prepare-only` to `install` and skip the registration checks.

Run `codex plugin marketplace list` first. Verify the source of any existing `agu-local` entry. If you already use another ledger, you can skip demo registration and read [switching directories](#media).

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py install --media ../agu-demo/media --state ../agu-demo/state
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py install --media ../agu-demo/media --state ../agu-demo/state
```

1. Run `codex plugin list -m agu-local`. Look for `agu-basketball@agu-local`, `installed, enabled` and version `0.3.0`.
2. Open a new Codex session. Confirm that `review_summary` and `box_score` are available.
3. Ask “Use review_summary and box_score to explain the pending event in demo. Leave the ledger unchanged.” Expect `frames=20`, `events=1` and `reviewed=0`. In `box_score`, `pending` marks the unresolved shot. See [more prompts](../README.en.md#try-these-prompts-in-codex).

<a name="media"></a>

## Switch to your own footage

Read the [media checklist](../THIRD_PARTY_NOTICES.md) first. Your client may send filenames, evidence, notes or drafts to a model. If permission covers local processing only, keep the material away from clients that may upload it.

1. [Unregister](#upgrade) the demo plugin if you installed it. Skip this step if you used only `demo` or `--prepare-only`.
2. Create `game media` beside the project and add only authorized videos. Choose a separate `game state` directory for the ledger, indexes, evidence and reports. Replace both sample paths as needed. The media directory must exist. The installer can create the state directory. Neither directory may contain the other.
3. Run one command below and open a new Codex session. Keep the project, interpreter and footage in place. Repeating an identical install reuses its registered marketplace.

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py install --media "../game media" --state "../game state"
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py install --media "../game media" --state "../game state"
```

Ask “List the videos at the top level of my authorized directory.” The `list_media` tool lists MOV, MP4, MKV and WebM files directly in the selected folder. Specify subfolders separately. Use a fresh ID for a new game. The `demo` game has fixed synthetic rules. If a recording changes, keep the original evidence and start a new game ID.

### Privacy and storage

`--media` and `--state` override `BASKETBALL_MEDIA_ROOT` and `BASKETBALL_WORKFLOW_ROOT`. State defaults to `analysis_outputs/workflow` under the working directory. Tools ignore project `.env` files. For older nested paths, stop active processes, back up the state directory and move it outside the media tree.

Keep local marketplace manifests private. They contain absolute paths. New ledgers, indexes, export files and marketplace JSON are owner-only on POSIX. Existing permissions stay unchanged. Check directory access on Windows. In `box_score`, labels like `P001` stand in for account IDs only within that revision. Reports can contain free text, timestamps and track labels. Keep them private.

<a name="help"></a>

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Missing `requirements.txt` or `pyproject.toml` | Check for a nested directory after extraction. Choose the install steps that match the files you have. |
| Missing Skill, import or encoder | Extract the entire package including `.agents`. Check that you are using this project’s Python 3.12, reinstall the matching dependencies and rerun `doctor`. |
| Demo destination already exists | Keep it and choose a new name. To view the earlier report, reopen the original `path`. |
| CLI found but plugin commands unavailable | Check `codex plugin --help`. Standalone stdio is another option. |
| Registration interrupted or tools missing | Verify the marketplace source and plugin status in the current profile. Retry with the original options and open a fresh session. |
| Settings or version changed | Back up the ledger and verify marketplace ownership before switching as described below. |
| OCR unavailable | The base installation leaves unread scores unknown. For optional OCR in a full source checkout, run `uv sync --locked --no-dev --inexact --extra codex --extra ocr`. |

<a name="upgrade"></a>

## Upgrade or uninstall

Close active reviews and back up the entire state directory. Use `codex plugin marketplace list` to verify that `agu-local` belongs to this installation. Leave unrecognized marketplaces alone. Remove registration with the current installation’s interpreter.

**macOS / Linux**

```sh
.venv/bin/python scripts/run_workflow.py uninstall
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe scripts/run_workflow.py uninstall
```

Uninstall preserves footage, the ledger, reports and local marketplace files. Keep the previous installation for rollback. Install the new version with the same media and state paths. Reopen a session and compare the game ID, revision and latest checkpoint.

Upgrading from 0.2 requires no ledger migration. Only for a verified legacy 0.2 or unmarked AGU marketplace, use these two commands in place of the uninstall command above.

```sh
codex plugin remove agu-basketball@agu-local
codex plugin marketplace remove agu-local
```

## stdio

Standalone MCP clients do not require Codex CLI. Configure a local stdio server with these fields. Keep it off the network.

| Field | Value |
| --- | --- |
| command | Absolute path to this project’s `.venv/bin/python` or `.venv\Scripts\python.exe` |
| args | Three separate arguments in order, `-B`, absolute path to `scripts/run_workflow.py`, `local` |
| env | Set `BASKETBALL_MEDIA_ROOT` and `BASKETBALL_WORKFLOW_ROOT` to the absolute media and state paths respectively |

Check [all 28 tools](workflow-tools.md) with `tools/list`. With the demo directories configured, call `review_summary` with `{"game":"demo"}`.

### Optional handoff

`install --with-handoff` adds a third Skill and a separate operator server. It requires a separately deployed authorized gateway and runtime values for `BASKETBALL_HANDOFF_URL`, `BASKETBALL_HANDOFF_ENVIRONMENT` and `BASKETBALL_HANDOFF_TOKEN`. Use a separate operator environment. Private drafts include real account IDs for credited players. Check [handoff fields and permissions](workflow-tools.md#optional-handoff). Authorize draft sync, publication and rollback separately.
