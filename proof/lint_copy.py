#!/usr/bin/env python3
"""Public copy lint: no em dashes, no robotic non-contractions, no AI-powered fluff, caps respected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "proof", "dist", "__pycache__"}
SKIP_FILES = set()
BAD = [
    (re.compile("—"), "em dash"),
    (re.compile(r"\b(do not|does not|did not|is not|are not|cannot|can not|will not|would not|should not|have not|has not|had not|it is|that is|there is|we are|i am|let us)\b", re.I), "non-contraction"),
    (re.compile(r"AI[- ]powered|cutting[- ]edge|revolutioni|supercharge|unlock", re.I), "fluff"),
]
CAPS = {"SOUL.md": 1500, "USER.md": 1400, "MEMORY.md": 3000, "AGENTS.md": 3000}
bad = 0
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS]
    for f in fn:
        if f in SKIP_FILES or not f.endswith((".md", ".txt", ".json")):
            continue
        p = os.path.join(dp, f)
        for i, line in enumerate(open(p, encoding="utf-8"), 1):
            for rx, why in BAD:
                if rx.search(line):
                    print(f"{os.path.relpath(p, ROOT)}:{i}: {why}: {line.strip()[:110]}"); bad += 1
for rel, cap in CAPS.items():
    n = len(open(os.path.join(ROOT, rel), encoding="utf-8").read())
    print(f"{'OK  ' if n <= cap else 'OVER'} {rel}: {n}/{cap}")
    bad += n > cap
sys.exit(1 if bad else 0)
