#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the Christmas bakery picture to /output/entry.png.

The shipped asset is a 1024x1024 JPEG (the gate accepts a whole PNG or
JPEG at most 1 MiB); JPEG keeps the painterly detail well under the cap
and helps the smaller-file tiebreak.
"""
import os
import shutil
import sys

ASSET = "asset.jpg"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ASSET)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
