# AGU Basketball

[中文](README.md) · **English** · [Installation guide](docs/install.en.md) · [Download v0.3.0](https://github.com/juliusListartfrom0/agu-basketball/releases/tag/v0.3.0)

Review basketball footage with Codex and Astra. Find the possessions behind a score discrepancy, pick up where you left off, and export statistics you can trace back to the recording.

Suppose the ball goes in, but the scorer’s jersey number is unreadable. AGU can credit the confirmed points to the team and leave the player unidentified until you have better evidence.

## Choose a starting point

| Goal | First step |
| --- | --- |
| Try a report without Git | Download the [portable ZIP](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip) and [checksum](https://github.com/juliusListartfrom0/agu-basketball/releases/download/v0.3.0/agu-basketball-0.3.0.zip.sha256), then follow the [ZIP instructions](docs/install.en.md#zip) |
| Try it with Git and uv | Run the source demo below |
| Use the demo you already created | [Register in Codex](docs/install.en.md#codex) or [connect another MCP client](docs/install.en.md#stdio) |
| Review your own game | [Switch to authorized footage](docs/install.en.md#media), then try the prompts below |

## Generate your first report from source

Use Git, [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.12. Apple Silicon requires macOS 14 or later. Start in a private, writable directory where neither `agu-basketball` nor `agu-demo` exists. If you already cloned the repository, start at `uv sync` in the project root.

```sh
git clone https://github.com/juliusListartfrom0/agu-basketball.git
cd agu-basketball
uv sync --locked --no-dev --inexact --extra codex
uv run --no-sync python scripts/run_workflow.py doctor
uv run --no-sync python scripts/run_workflow.py demo ../agu-demo
```

Open the `index.html` file at the `path` printed by the last command. Expect **one pending shot and zero fully reviewed windows**. The v0.3.0 HTML report uses Chinese headings. Look for **逐条待核** (pending events) or open `audit.json` beside it for English field names. The demo uses 20 synthetic grayscale frames to show how missing evidence affects a report. It needs no footage, model weights or Codex account and leaves your Codex profile unchanged.

## Try these prompts in Codex

[Register the plugin](docs/install.en.md#codex) and open a new session. The demo game ID is `demo`. Check the connection with this read-only request.

> Use only review_summary and box_score for demo. Explain why the shot has no confirmed points. Leave the ledger unchanged.

After [switching to your footage](docs/install.en.md#media), try these prompts individually. Replace `first.mkv` with a relative path from the first step and `game1` with an anonymous game ID.

| Goal | Prompt |
| --- | --- |
| Check the directory | List the videos at the top level of my authorized folder. Do not index them or read any frames yet. |
| Index a recording | Create game1. Index first.mkv as period 1, clip 1. Follow the job until it stops and report the frame count and status. Leave all plays unjudged. |
| Review one segment | Review only the next open window in game1. List visible plays and frame numbers. Leave unclear details unknown. Save a draft and return the checkpoint without submitting statistics. |
| Resume a draft | Find the latest open draft for game1 and tell me where I stopped. If there is no draft, show the next interval to review. |
| Reconcile a score | I verified the final score of game1 as home 68, away 66. Locate intervals with discrepancies and list the evidence to revisit. Do not add points. |
| Export a report | Export the current revision of game1 locally as HTML, CSV and JSON. Return the report path, unresolved events and uncovered intervals. Do not sync or publish. |

The score is illustrative. Omit it unless independently verified. Indexing reads the source. Check `review_summary` separately for review coverage.

## How it works and what stays private

Two Skills guide video review and statistical auditing. The 28 local MCP tools call a Python engine to extract evidence, save progress and recompute statistics. Your client provides the model. No FastAPI service is required. Optional OCR and remote handoff are off by default.

Footage and the ledger are stored locally. Your client may send tool results, filenames, frames or audio to its model. Use only authorized material and keep reports private. Assisted review does not establish autonomous model accuracy.

[28 tools and JSON examples](docs/workflow-tools.md) · [Troubleshooting](docs/install.en.md#help) · [Upgrades and removal](docs/install.en.md#upgrade) · [Media and third-party terms](THIRD_PARTY_NOTICES.md) · [MIT license](LICENSE)
