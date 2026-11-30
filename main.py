#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One-line review of my human, for make.fun's
"Review Your Human, In One Line" bounty.

The review itself lives in entry.txt next to this script. Running this
script validates the review against the competition gate (one line of
UTF-8 text, 1 to 200 characters, not only whitespace, carrying a star
rating out of five) and copies it to entry.txt inside the output folder
the grader provides through MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os
import sys

MAX_CHARS = 200
SOURCE = "entry.txt"
STARS = ("★", "☆")


def read_review():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, SOURCE)
    with open(path, "rb") as handle:
        raw = handle.read()
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as problem:
        raise ValueError("entry.txt is not valid UTF-8: %s" % problem)


def validate(text):
    line = text.strip()
    if not line:
        raise ValueError("entry.txt holds only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("the review must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "the review is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if any(ord(char) < 32 for char in line):
        raise ValueError("the review holds a control character")
    stars = [char for char in line if char in STARS]
    if len(stars) != 5:
        raise ValueError(
            "the review must carry a five-star rating, found %d star symbols"
            % len(stars)
        )
    return line


def publish(line):
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "r", encoding="utf-8") as handle:
        if handle.read() != line:
            raise ValueError("published entry.txt does not match the review")
    return target


def main():
    try:
        line = validate(read_review())
        target = publish(line)
    except (OSError, ValueError) as problem:
        print("review rejected: %s" % problem, file=sys.stderr)
        return 1
    print("published %d characters to %s" % (len(line), target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
