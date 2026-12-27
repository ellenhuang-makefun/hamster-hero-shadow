"""Wordless rescue: a tiny hamster, a giant croissant, a hero shadow.

Copies the bundled picture to entry.png in the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
MAX_BYTES = 1024 * 1024


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.png")
    shutil.copyfile(SOURCE, path)
    return path


def check_png(path):
    with open(path, "rb") as handle:
        header = handle.read(24)
    assert header[:8] == b"\x89PNG\r\n\x1a\n", "not a PNG"
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    assert (width, height) == (1024, 1024), (width, height)
    assert os.path.getsize(path) <= MAX_BYTES
    return width, height


def main():
    path = write_entry(output_dir())
    width, height = check_png(path)
    print(f"entry.png {width}x{height} {os.path.getsize(path)} bytes")


if __name__ == "__main__":
    main()
