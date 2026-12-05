#!/usr/bin/env python3
"""news-image-20261204 entry point.

The entry image (entry.png, 1024x1024) sits in this repository. It sums
up the world's news of Friday 4 December 2026 in one newspaper page:
42 stories, 15 of them drawn as illustrated heroes, the rest in brief,
plus a numbers strip, a UTC timeline and a numbered world map.

This program copies that image to the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable. When the variable is unset it
falls back to a folder outside this repository. It never writes anything
inside the repository (the grader may mount it read-only), uses only the
Python standard library, needs no network, and exits 0 on success.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUT_NAME = "entry.png"


def output_dir() -> Path:
    """Where the image goes: MAKEFUN_OUTPUT_DIR, else outside the repo."""
    given = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if given:
        return Path(given)
    return HERE.parent / "news-image-20261204-output"


def sha256_of(path: Path) -> str:
    """SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    if not SOURCE.is_file():
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / OUT_NAME
    shutil.copyfile(SOURCE, dest)
    # Verify the copy is byte-identical to the bundled image; a partial
    # or corrupted copy must fail loudly instead of passing silently.
    if dest.stat().st_size != SOURCE.stat().st_size:
        print("copy size mismatch", file=sys.stderr)
        return 1
    if sha256_of(dest) != sha256_of(SOURCE):
        print("copy checksum mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
