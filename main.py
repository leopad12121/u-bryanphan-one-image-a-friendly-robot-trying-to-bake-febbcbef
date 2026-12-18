"""Deliver the robot-baker picture as entry.png.

The image itself is the entry: a flour-dusted kitchen
robot proudly hoisting a lopsided sourdough loaf. This
program copies the committed PNG into the output folder
unchanged, byte for byte, on every run.
"""

import os
import shutil

# Resolve the picture relative to this file, not the
# caller's working directory, so the copy always finds it.
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")  # square, under 1 MiB


def output_folder():
    """Directory the runner reserved for the entry."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.png")
    shutil.copyfile(SOURCE, destination)
    # Size check as a sanity guard: a truncated copy
    # would fail the image gate, so fail here instead.
    copied = os.path.getsize(destination)
    original = os.path.getsize(SOURCE)
    assert copied == original, "entry.png copy changed size"
    print(f"entry.png delivered, {copied} bytes")


if __name__ == "__main__":
    main()
