"""Provenance helpers: tie every result file to one pool, one config and one code version."""

from __future__ import annotations

import hashlib
import subprocess
from pathlib import Path


def file_sha256(path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()


def check_repeat_set(found, n_repeats: int) -> None:
    """Raise unless the repeats are exactly 0..n_repeats-1, each once."""
    found = list(found)
    if sorted(found) != list(range(n_repeats)):
        raise ValueError(f"expected repeats 0..{n_repeats - 1} exactly once, found {sorted(found)}")


def code_version(repo_dir=None) -> dict:
    """Git commit and whether the working tree had uncommitted changes (None outside git)."""
    # default: the project folder (src/, scripts/, configs/), not just the package
    cwd = Path(repo_dir or Path(__file__).resolve().parents[2])
    try:
        sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=cwd, capture_output=True, text=True,
                             check=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain", "--", "."], cwd=cwd, capture_output=True,
                                    text=True, check=True).stdout.strip())
        return {"git_sha": sha, "uncommitted_changes": dirty}
    except (OSError, subprocess.CalledProcessError):
        return {"git_sha": None, "uncommitted_changes": None}
