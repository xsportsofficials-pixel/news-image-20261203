#!/usr/bin/env python3
"""Entry point: write the front-page image to the output directory.

Checks the pre-drawn entry.png against the competition limits (a whole
PNG, at most 1 MiB, at most 1024x1024) and copies it byte-for-byte, so
both runs of the program produce identical bytes.  Standard library only.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024


def check_png(path):
    """Return (width, height) of a PNG, raising ValueError if it breaks a limit."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB limit" % len(data))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError("entry.png is %dx%d, over 1024x1024" % (width, height))
    return width, height


def main():
    width, height = check_png(SRC)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("wrote %s (%dx%d)" % (dest, width, height))


if __name__ == "__main__":
    main()
