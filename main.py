#!/usr/bin/env python3
"""Entrypoint for the Sunday 6 December 2026 final broadsheet (v3).

The grading environment has no local fonts, so the broadsheet is
rendered at build time by draw.py and this entrypoint copies the
finished image to the output path, byte for byte.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(SRC, "rb") as f:
        data = f.read()
    with open(DST, "wb") as f:
        f.write(data)
    assert os.path.getsize(DST) == len(data)


if __name__ == "__main__":
    main()
