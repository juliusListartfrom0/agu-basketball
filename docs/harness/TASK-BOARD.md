# AGU Basketball v0.3.0

## Scope

Ship the local video review and statistical audit Skills, 28 stdio tools,
and an optional, separately configured handoff client. The handoff tests use
synthetic records and in-memory document storage. This project has no
production gateway, model server or dataset. Keep the existing SQLite ledger,
MCP SDK and Python source archive format.

## Acceptance

Use Python 3.12, uv 0.10.12 and Node.js 22 or newer. Install a Codex CLI
with plugin support to include the isolated registration lifecycle test.
Run these commands from a clean Git checkout.

```sh
uv sync --locked --extra codex
.venv/bin/python scripts/check_public_tree.py --history
.venv/bin/python -m ruff check app scripts tests
.venv/bin/python -m pytest -q -rs
node --test tests/handoff/test.js
.venv/bin/python scripts/build_workflow_release.py dist/candidate
```

The tests cover the ledger, missing evidence, revisions, standalone tools,
recovery, packaging, private exports, and optional handoff contracts. Review
every skip. A synthetic run cannot establish independent game accuracy.
The CI workflow builds and tests the package. No publication step is defined.

## Final candidate review

The automated checks cover an alias shared by multiple tracks, private file
modes, invalid verification input, incomplete Skill copies, documentation
links, JSON examples, and removed historical assets. Use the synthetic demo
and an isolated Codex profile. Check that the original ledger is preserved on
uninstall. Test portable installation on Ubuntu and Windows. The macOS runner
remains excluded. This review does not authorize publishing.

## First-run documentation

Keep the Chinese and English quick starts aligned. Check the full source
and portable ZIP from separate clean directories. Verify the demo before
registering in an isolated Codex profile. Confirm that the new documents,
local links and section anchors survive packaging. The published v0.3.0
archive remains unchanged. No service or inference changes are involved.

## Review before sharing

- Review every change to PUBLIC_FILES.txt. Check staged bytes and all Git
  revisions in a full clone. The history check covers locally reachable
  commits and detects removed files, disallowed contact addresses and common
  private configuration patterns. Inspect author names and free text manually.
  A passing scan cannot establish consent or guarantee absence of private data.
- Keep only source, documentation, dependency metadata and synthetic tests.
  Create all example footage in temporary storage at run time.
- Exclude local paths, account identifiers, credentials, notebooks, weights,
  media, logs and real reports. Inspect free text manually.
- Check third-party notices and dependency hashes. Build twice into empty
  directories and compare both ZIPs and their internal SHA256SUMS.
- Exercise the extracted ZIP in a separate environment with only its pinned
  dependencies. Use a fresh profile for client tests. Record each OS result
  separately. Keep real credentials and cloud writes out of these checks.
