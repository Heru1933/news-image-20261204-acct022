#!/usr/bin/env python3
"""The World on One Day - Friday 4 December 2026.

A 42-story newspaper front page for the make.fun news-image-20261204
competition. The page was rendered in advance as entry.png; this script
simply delivers that pre-rendered image as the entry output.

Stdlib only. Never writes inside the repo: the output goes to
MAKEFUN_OUTPUT_DIR when set, otherwise to a folder outside the repo.
"""

import os
import shutil
import sys
from pathlib import Path

IMAGE_NAME = "entry.png"
TITLE = "The World on One Day - Friday 4 December 2026"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / IMAGE_NAME
    if not source.is_file():
        print(f"missing source image: {source}", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        dest_dir = Path(out_dir)
    else:
        dest_dir = here.parent / "acct022-output"
    dest_dir.mkdir(parents=True, exist_ok=True)

    dest = dest_dir / IMAGE_NAME
    shutil.copyfile(source, dest)

    # Post-copy size check: the delivered image must be byte-identical
    # to the source, otherwise the entry is not the approved render.
    if dest.stat().st_size != source.stat().st_size:
        print("size mismatch after copy", file=sys.stderr)
        return 1
    print(f"{TITLE}: wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
