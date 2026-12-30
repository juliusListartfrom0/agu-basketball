"""Local-only checks for staged data and the reviewed file inventory."""

import subprocess

import pytest

from scripts.check_public_tree import check_index, check_source


@pytest.mark.parametrize(
    "contents",
    [b"A" * 1024, b"\xff", b"\x00", b"-----BEGIN " + b"PRIVATE KEY-----", b"/Volumes/" + b"sample/file"],
)
def test_text_files_cannot_hide_local_inputs(contents):
    with pytest.raises(ValueError):
        check_source("README.md", contents)


def test_inventory_checks_staged_data(tmp_path):
    def git(*args):
        subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)

    git("init", "-q")
    (tmp_path / "PUBLIC_FILES.txt").write_text("PUBLIC_FILES.txt\nREADME.md\n")
    note = tmp_path / "README.md"
    note.write_bytes(b"synthetic")
    git("add", "PUBLIC_FILES.txt", "README.md")
    check_index(tmp_path)
    note.write_bytes(b"\x00")
    git("add", "README.md")
    note.write_bytes(b"synthetic")
    with pytest.raises(ValueError, match="binary"):
        check_index(tmp_path)
    (tmp_path / "other.txt").write_bytes(b"unexpected")
    git("add", "other.txt", "README.md")
    with pytest.raises(ValueError, match="unapproved"):
        check_index(tmp_path)
