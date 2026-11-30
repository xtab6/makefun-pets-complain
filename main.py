#!/usr/bin/env python3
"""Pets Complain entry: one line, nothing more, as a dog complaining about
the human it lives with. Writes the line to entry.txt."""

import os
import shutil

LINE = "She brings a different man home every month and I'm the one who has to sniff them all \u2014 I am not a background check, Sarah."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the output folder's contents, never the folder itself:
    # files and links are unlinked, subdirectories are removed whole.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    data = LINE.encode("utf-8")
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("entry line must be 1 to 140 characters")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "wb") as f:
        f.write(data)
    with open(target, "rb") as f:
        if f.read() != data:
            raise SystemExit("round-trip verification failed")


if __name__ == "__main__":
    main()
