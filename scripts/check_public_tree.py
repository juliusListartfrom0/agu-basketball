"""Check staged source and optionally all locally reachable revisions for private material."""

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL_ONLY = frozenset(
    ".mp4 .mov .mkv .avi .webm .m4v .png .jpg .jpeg .gif .heic .webp .wav .mp3 .m4a .ipynb "
    ".heif .avif .tiff .tif .bmp .raw .dng .flac .aac .ogg .opus .mpeg .wmv .m2ts .mpg .3gp .aiff "
    ".log .key .pem .jsonl .pt .pth .onnx .safetensors .sqlite .sqlite3 .db .zip .tar .gz".split()
)
EMBEDDED = re.compile(
    rb"""(?i)data:(?:image|video|audio)/[^,\s"']{1,128};base64,|["'](?:image|video|audio)/[\w.+-]+["']\s*:\s*(?:\[\s*)?["'][A-Za-z0-9+/]{4,}"""
)
HOST_PATH = re.compile(rb"""(?i)(?:/(?:Users|Volumes|home)/|[a-z]:[\\/]+users[\\/]+)[^/\\"'<>\r\n]+[\\/]""")
OPERATOR_CONFIG = re.compile(
    rb"""(?im)(?:^\s*(?:export\s+)?|["'])BASKETBALL_(?:MEDIA_ROOT|WORKFLOW_ROOT|HANDOFF_\w+)"""
    rb"""(?:\s*=\s*\S|["']?\s*:\s*["'][^"'\r\n]+["'])"""
)
EMAIL = re.compile(rb"(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}\b")


def check_source(name: str, data: bytes) -> None:
    path = Path(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name:
        raise ValueError("invalid public file path")
    if len(data) > 2_000_000:
        raise ValueError("unexpectedly large source")
    data.decode("utf-8")
    if re.search(rb"[A-Za-z0-9+/]{512,}", data):
        raise ValueError("embedded payload")
    if re.search(rb"(?m)^-----BEGIN [A-Z ]*PRIVATE KEY-----", data):
        raise ValueError("private material")
    for email in EMAIL.findall(data):
        address = email.lower()
        if address != b"noreply@github.com" and not address.endswith(
            (b"@example.invalid", b"@users.noreply.github.com")
        ):
            raise ValueError("contact address")
    if OPERATOR_CONFIG.search(data):
        raise ValueError("local configuration")
    if (
        path.suffix.lower() in LOCAL_ONLY
        or path.name.lower().startswith(".env")
        or path.name.lower() in {"mcp.json", ".agu-managed.json", "highlight_test_players.json"}
        or re.search(r"(?i)\.(?:sqlite3?|db)-(?:wal|shm|journal)$", name)
    ):
        raise ValueError("local asset or configuration")
    if b"\0" in data or EMBEDDED.search(data) or data.startswith(b"version https://git-lfs.github.com/spec/v1"):
        raise ValueError("binary, embedded media or large-file pointer")
    if HOST_PATH.search(data):
        raise ValueError("local host path")


def check_index(root: Path) -> None:
    """Inspect indexed files and refuse any difference from the working copy."""
    entries = subprocess.check_output(["git", "ls-files", "--stage", "-z"], cwd=root)
    lines = (root / "PUBLIC_FILES.txt").read_text(encoding="utf-8").splitlines()
    if not lines or sorted(set(lines)) != lines:
        raise ValueError("invalid public file list")
    indexed = set()
    for row in entries.split(b"\0")[:-1]:
        metadata, raw_name = row.split(b"\t", 1)
        mode, oid, stage = metadata.split()
        name = raw_name.decode()
        if mode not in {b"100644", b"100755"} or stage != b"0" or name not in lines:
            raise ValueError("unapproved file or Git mode")
        indexed.add(name)
        path = root / name
        if path.is_symlink() or not path.is_file() or path.resolve() != path:
            raise ValueError("expected a regular file")
        data = subprocess.check_output(["git", "cat-file", "blob", oid.decode()], cwd=root)
        check_source(name, data)
        if data != path.read_bytes():
            raise ValueError("working copy differs from index")
    if indexed != set(lines):
        raise ValueError("tracked file list differs from approved source inventory")
    print(f"Public tree check passed for {len(indexed)} tracked files.")


def check_history(root: Path) -> None:
    """Inspect each distinct file version, including removed files and commit metadata."""

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=root)

    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise ValueError("history review needs a full clone")
    revisions = git("rev-list", "--all").decode().splitlines()
    seen = set()
    for revision in revisions:
        try:
            check_source("commit.txt", git("show", "-s", "--format=%an <%ae>%n%cn <%ce>%n%B", revision))
            for entry in git("ls-tree", "-rlz", revision).split(b"\0")[:-1]:
                metadata, raw_name = entry.split(b"\t", 1)
                mode, kind, oid, size = metadata.split()
                if mode not in {b"100644", b"100755"} or kind != b"blob" or int(size) > 2_000_000:
                    raise ValueError("unexpected historical object")
                if (oid, raw_name) not in seen:
                    check_source(raw_name.decode(), git("cat-file", "blob", oid.decode()))
                    seen.add((oid, raw_name))
        except ValueError:
            raise ValueError(f"review historical data in commit {revision[:12]}") from None
    print(f"Checked {len(revisions)} commits and {len(seen)} distinct file versions.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", action="store_true", help="also inspect all locally reachable commits")
    args = parser.parse_args()
    try:
        check_index(ROOT)
        if args.history:
            check_history(ROOT)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        reason = str(exc) if type(exc) is ValueError else type(exc).__name__
        raise SystemExit(f"Review the public source inventory ({reason})") from None
