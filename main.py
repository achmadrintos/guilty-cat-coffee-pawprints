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


def emit() -> Path:
    """Check the picture fits the gate, then write it for judging."""
    data = SOURCE.read_bytes()
    if not data.startswith(b"\xff\xd8") or not data.endswith(b"\xff\xd9"):
        raise ValueError("entry.jpg is not a whole JPEG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes; gate is {MAX_BYTES}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    copyfile(SOURCE, target)
    return target


if __name__ == "__main__":
    emit()
