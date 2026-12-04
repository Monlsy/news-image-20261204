#!/usr/bin/env python3
"""news-image-20261204 entrypoint.

Copies the bundled front-page image to /output/entry.png and verifies it:
same bytes as the repository's entry.png, at most 1 MiB, 1024x1024.
Standard library only, no network, deterministic.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "ec0c6174afc2c51f26d65df5eb237cf56dc03c70d68bc75f1689070fa7575bc8"
EXPECTED_BYTES = 247631
MAX_BYTES = 1048576


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as f:
        data = f.read()
    if len(data) != EXPECTED_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, expected {EXPECTED_BYTES}")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("entry.png sha256 mismatch")
    width, height = png_size(SRC)
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png is {width}x{height}, expected 1024x1024")
    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    with open(dst, "rb") as f:
        written = f.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError("written entry.png sha256 mismatch")
    print(f"verified: {len(data)} bytes sha256={EXPECTED_SHA256[:12]}... 1024x1024 -> {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
