"""Entry program for the Golden Retriever Sofa Cushion bounty.

The image is drawn at build time by art/render_image.py (Pillow, our machine)
and committed as art/entry.png. This entrypoint is stdlib-only: no network, no
Pillow, no reading anything outside the repository, which is what the rules ask
for ("everything your entry runs must be in its repository").

It re-checks the sealed scorer's gate on the bytes it is about to write - a
whole PNG or JPEG, at most 1 MiB, 1024 by 1024 - and exits non-zero rather than
write a file that would be scored 0.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 1048576
SIDE = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art", "entry.png")


def png_size(data):
    """(width, height) from IHDR, or None if this is not a well-formed PNG."""
    if not data.startswith(PNG_MAGIC):
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    with open(SOURCE, "rb") as fh:
        data = fh.read()

    size = png_size(data)
    if size is None:
        sys.exit("gate: art/entry.png is not a whole PNG")
    width, height = size
    if (width, height) != (SIDE, SIDE):
        sys.exit(f"gate: {width}x{height} is not {SIDE}x{SIDE}")
    if len(data) > MAX_BYTES:
        sys.exit(f"gate: {len(data)} bytes exceeds {MAX_BYTES}")

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as fh:
        fh.write(data)

    written = os.path.getsize(target)
    if written != len(data):
        sys.exit(f"short write: {written} of {len(data)} bytes")
    print(f"wrote {target} {width}x{height} {written} bytes "
          f"sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
