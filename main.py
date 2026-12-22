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


def audit_variants():
    """Check every draft against the gate and the one-joke rules."""
    problems = []
    for name, text in sorted(VARIANTS.items()):
        if not 1 <= len(text) <= 140:
            problems.append(name + ": outside the 1-140 character gate")
        if text != text.strip() or "  " in text:
            problems.append(name + ": stray whitespace would waste bytes")
        endings = [mark for mark in ".!?" if mark in text[:-1]]
        if endings:
            problems.append(name + ": more than one sentence")
        if not text.endswith("."):
            problems.append(name + ": final twist needs its full stop")
        words = text.replace(".", " ").split()
        if len(words) < 6:
            problems.append(name + ": too thin to carry a scene")
        print(name, len(text), "chars,", len(words), "words,",
              "last word:", words[-1])
    if VARIANTS["winner"] != LINE:
        problems.append("winner drifted from the shipped line")
    for problem in problems:
        print("FAIL", problem)
    print("audit:", "clean" if not problems else "problems found")
    return 1 if problems else 0


def main(argv):
    if "--audit" in argv:
        return audit_variants()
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
