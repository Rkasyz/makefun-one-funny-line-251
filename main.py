#!/usr/bin/env python3
"""One Funny Line (make.fun, program/v1).

Writes a single original one-liner to /output/entry.txt.
Python 3 standard library only; no network, no input files.
"""

import os

LINE = (
    "The restaurant replaced its menus with QR codes, so when my phone "
    "died I ordered dinner by pointing at strangers' plates."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert text == text.strip() and "\n" not in text, "entry must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and verify: what the grader reads must be exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        assert f.read() == text, "written entry does not match the line"


if __name__ == "__main__":
    main()
