#!/usr/bin/env python3
"""Search the daily notes in memory/ without loading them. No dependencies.

Usage:  python3 scripts/search_notes.py "supplier quote"
Prints the best matching lines as  file:line: text  (best first, 10 max).
Then open only the file you need. Same idea with plain grep:
        grep -rin "supplier" memory/
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOTES = os.path.join(ROOT, "memory")


def main(argv):
    words = [w.lower() for w in re.findall(r"\w+", " ".join(argv)) if len(w) > 2]
    if not words:
        print("Usage: python3 scripts/search_notes.py \"words to find\"")
        return 2
    hits = []
    for dirpath, _, files in os.walk(NOTES):
        for fn in sorted(files):
            if not fn.endswith(".md") or fn == "README.md":
                continue
            path = os.path.join(dirpath, fn)
            with open(path, encoding="utf-8", errors="replace") as f:
                lines = f.read().splitlines()
            for i, line in enumerate(lines, 1):
                low = line.lower()
                score = sum(1 for w in words if w in low)
                if score:
                    rel = os.path.relpath(path, ROOT)
                    hits.append((-score, rel, i, line.strip()))
    hits.sort(key=lambda h: (h[0], h[1], h[2]))
    if not hits:
        print("No matches in memory/.")
        return 1
    for neg, rel, i, text in hits[:10]:
        print(f"{rel}:{i}: {text[:200]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
