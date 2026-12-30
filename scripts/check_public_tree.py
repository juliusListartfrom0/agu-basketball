"""Check the tracked source tree before building public artifacts. History needs a separate review."""

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL_ONLY = frozenset(
    ".mp4 .mov .mkv .avi .webm .m4v .png .jpg .jpeg .gif .heic .webp .wav .mp3 .m4a .ipynb "
    ".pt .pth .onnx .safetensors .sqlite .sqlite3 .db .zip .tar .gz".split()
)
EMBEDDED = re.compile(
    rb"""(?i)data:(?:image|video|audio)/[^,\s"']{1,128};base64,|["'](?:image|video|audio)/[\w.+-]+["']\s*:\s*(?:\[\s*)?["'][A-Za-z0-9+/]{4,}"""
)
HOST_PATH = re.compile(rb"(?i)/(?:Users|Volumes|home)/[\w.-]+/|[a-z]:[\\/]users[\\/][\w.-]+[\\/]")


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
    if re.search(rb"(?im)^\s*(?:export\s+)?BASKETBALL_(?:MEDIA_ROOT|WORKFLOW_ROOT|HANDOFF_\w+)\s*=\s*\S", data):
        raise ValueError("local configuration")
    if path.suffix.lower() in LOCAL_ONLY or path.name in {".env", "highlight_test_players.json"}:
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


if __name__ == "__main__":
    try:
        check_index(ROOT)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Review the public source inventory ({type(exc).__name__})") from None
