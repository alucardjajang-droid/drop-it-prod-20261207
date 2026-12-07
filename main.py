#!/usr/bin/env python3
"""Copy the one-line excuse (text.txt) to the output directory."""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "text.txt")
    # Mirror the sealed gate: entry must be 1-280 chars of non-blank UTF-8 text.
    with open(src, "r", encoding="utf-8") as fp:
        text = fp.read()
    if not (1 <= len(text.strip()) <= 280):
        raise SystemExit("text.txt must hold 1-280 characters of non-blank text")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    if os.path.abspath(src) == os.path.abspath(dst):
        return 0
    shutil.copyfile(src, dst)
    # Confirm the copy landed intact by comparing sizes.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copied entry.txt size mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
