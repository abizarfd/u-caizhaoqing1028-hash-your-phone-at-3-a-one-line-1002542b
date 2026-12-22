#!/usr/bin/env python3
"""Six Digits: a phone at 3% delivers its last line.

The entry is one sentence spoken by the dying phone. It is fixed text,
written deterministically to the output file the gate reads.
"""

import os
import sys

LINE = (
    "Tell the bank I received all six digits and I'm taking "
    "the last one to my grave."
)

# Losing drafts from the local A/B, kept for the audit revision.
VARIANTS = {
    "winner": LINE,
    "maps": (
        "In 200 meters turn left, then ask a man named Dave "
        "where you live."
    ),
    "lunch": (
        "You photographed your lunch from six angles and me "
        "charging from none."
    ),
}


def output_path():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def main(argv):
    if "--list" in argv:
        for name in sorted(VARIANTS):
            print(name, len(VARIANTS[name]))
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
