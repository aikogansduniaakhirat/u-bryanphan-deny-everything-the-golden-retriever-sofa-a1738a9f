"""Golden Retriever Sofa Cushion bounty - entry program.

The picture is drawn once, at build time, by art/render_image.py (which needs
Pillow on a development machine) and committed as art/entry.png. What runs in
the grader is this file only: standard library, no network, no Pillow, nothing
read from outside the repository.

It re-checks the intake gate on the exact bytes it is about to hand over - one
whole PNG, at most 1 MiB, 1024 by 1024 - and refuses rather than write a file
that would be scored as missing or malformed.
"""

import hashlib
import os
import struct
import sys

SIDE = 1024
MAX_BYTES = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art", "entry.png")
ENTRY_NAME = "entry.png"


def read_ihdr(data):
    """Return (width, height) from a PNG's IHDR chunk, or None if malformed."""
    if len(data) < 24 or not data.startswith(PNG_MAGIC):
        return None
    if data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def check(data):
    """The gate, applied to the bytes going out. Raises SystemExit on a violation."""
    size = read_ihdr(data)
    if size is None:
        sys.exit("gate: art/entry.png does not begin with a whole PNG header")
    if not data.rstrip(b"\x00").endswith(b"IEND\xaeB`\x82"):
        sys.exit("gate: art/entry.png has no IEND chunk, so it is a truncated file")
    width, height = size
    if width != SIDE or height != SIDE:
        sys.exit(f"gate: {width}x{height}, the intake wants {SIDE}x{SIDE}")
    if len(data) > MAX_BYTES:
        sys.exit(f"gate: {len(data)} bytes, the intake cap is {MAX_BYTES}")
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    with open(SOURCE, "rb") as fh:
        data = fh.read()

    width, height = check(data)

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ENTRY_NAME)
    with open(target, "wb") as fh:
        fh.write(data)
        fh.flush()
        # The grader reads the file after this process exits: push the bytes to
        # the filesystem instead of trusting that they left the buffer.
        os.fsync(fh.fileno())

    # Read the copy back and compare digests, not just lengths: a truncated or
    # re-encoded file would still have a plausible size.
    with open(target, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        sys.exit(f"gate: {target} does not hold the committed picture")

    print(f"wrote {target} {width}x{height} {len(written)} bytes "
          f"sha256={hashlib.sha256(written).hexdigest()}")


if __name__ == "__main__":
    main()
