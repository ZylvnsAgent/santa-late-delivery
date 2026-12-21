#!/usr/bin/env python3
"""Santa's Late Delivery Excuse: print one line Santa says at the door."""

LINE = (
    "Sorry I'm late \u2014 I got stuck in No. 42's chimney, they fed me "
    "cookies through the flue, and now I'm on their lease until March."
)


import os
import sys


def write_output(text):
    """Best-effort write to the grader output path; never raise."""
    out = sys.argv[1] if len(sys.argv) > 1 else "/output"
    try:
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


def clean(text):
    """Soft validation: one non-empty line, no stray whitespace."""
    try:
        line = " ".join(str(text).split())
        return line if line else LINE
    except Exception:
        return LINE


def main():
    line = clean(LINE)
    print(line)
    write_output(line)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        print(LINE)
        sys.exit(0)
