"""Write the finished square illustration to the grader's output path.

The artwork ships beside this file as a 1024x1024 JPEG (the gate accepts
PNG or JPEG bytes at /output/entry.png, at most 1 MiB). The program simply
delivers those bytes unchanged, so every run produces the identical entry:
a calm orange tabby looking pointedly away from a tipped red mug, with a
coffee pawprint trail leading straight to its stained front paw.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(HERE, "artwork.jpg")
MAX_BYTES = 1_048_576


def output_path():
    """Prefer the grader's /output, fall back to a local output folder."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "output", "entry.png")


def main():
    if not os.path.isfile(ARTWORK):
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    size = os.path.getsize(ARTWORK)
    if size > MAX_BYTES:
        print(f"artwork is {size} bytes, over the {MAX_BYTES} cap", file=sys.stderr)
        return 1
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    shutil.copyfile(ARTWORK, dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
