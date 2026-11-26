#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the output directory.

The image is rendered locally before submission; this program deliberately
uses only the Python standard library and never draws or imports Pillow.
"""
import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024
ENTRY_NAME = "entry.png"


def main() -> int:
    source = Path(__file__).resolve().with_name(ENTRY_NAME)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination = output_dir / ENTRY_NAME

    if not source.is_file():
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    size = source.stat().st_size
    if size > MAX_BYTES:
        print(f"entry image exceeds 1 MiB: {size} bytes", file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)

    copied_size = destination.stat().st_size
    if copied_size != size:
        print(
            f"copied image size mismatch: {copied_size} != {size}",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
