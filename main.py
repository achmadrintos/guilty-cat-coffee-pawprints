"""Guilty cat entry: place the illustration where the gate reads it.

The picture (entry.jpg, 1024x1024) shows an orange tabby beside a
knocked-over coffee mug, one coffee-dipped paw still raised, the other
shrugging, with a paw-print trail through the spill. The grader reads
/output/entry.png and accepts a whole PNG or JPEG of at most 1 MiB, so
this program validates the shipped JPEG and copies it there unchanged.
"""

import os
from pathlib import Path
from shutil import copyfile

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576


def jpeg_size(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the JPEG start-of-frame segment."""
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            raise ValueError("entry.jpg has a malformed JPEG segment")
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        i += 2 + int.from_bytes(data[i + 2 : i + 4], "big")
    raise ValueError("entry.jpg has no JPEG frame segment")


def emit() -> Path:
    """Check the picture fits the gate, then write it for judging."""
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes; gate is {MAX_BYTES}")
    width, height = jpeg_size(data)
    if width > 1024 or height > 1024:
        raise ValueError(f"entry.jpg is {width}x{height}; gate is 1024x1024")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    copyfile(SOURCE, target)
    return target


if __name__ == "__main__":
    emit()
