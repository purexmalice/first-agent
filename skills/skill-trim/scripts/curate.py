#!/usr/bin/env python3
"""Skill curator. Plain Python, no dependencies.

  python3 skills/skill-trim/scripts/curate.py            report only (default)
  python3 skills/skill-trim/scripts/curate.py --apply    move stale skills to skills/_archive/

A skill is stale when its `last_used` date (or `created`, if never used) is
more than 30 days old. Skills with `pinned: true` are never touched.
Nothing is ever deleted: archived skills keep their folder and can be moved back.
Also reports index drift: skills with no line in skills/INDEX.md, and index
lines that point at a skill that isn't there.
"""
import datetime as dt
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SKILLS = os.path.join(ROOT, "skills")
INDEX = os.path.join(SKILLS, "INDEX.md")
ARCHIVE = os.path.join(SKILLS, "_archive")
STALE_DAYS = 30


def header(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    m = re.match(r"---\n(.*?)\n---", text, re.S)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip()
    return out


def when(h, path):
    for key in ("last_used", "created"):
        try:
            return dt.date.fromisoformat(h.get(key, ""))
        except ValueError:
            pass
    return dt.date.fromtimestamp(os.path.getmtime(path))  # no dates at all: fall back to file time


def main(argv):
    apply = "--apply" in argv
    today = dt.date.today()
    names, stale = [], []
    for name in sorted(os.listdir(SKILLS)):
        md = os.path.join(SKILLS, name, "SKILL.md")
        if name.startswith("_") or not os.path.isfile(md):
            continue
        names.append(name)
        h = header(md)
        if h.get("pinned", "").lower() == "true":
            continue
        age = (today - when(h, md)).days
        if age > STALE_DAYS:
            stale.append((name, age))
    for name, age in stale:
        print(f"STALE   {name}: {age} days since last use")
    index_names = set()
    if os.path.isfile(INDEX):
        with open(INDEX, encoding="utf-8") as f:
            index_names = set(re.findall(r"^- ([\w.-]+):", f.read(), re.M))
    for n in sorted(set(names) - index_names):
        print(f"DRIFT   {n}: has a SKILL.md but no line in skills/INDEX.md")
    for n in sorted(index_names - set(names)):
        print(f"DRIFT   {n}: in skills/INDEX.md but no skill folder")
    if not stale:
        print("No stale skills.")
    if apply and stale:
        os.makedirs(ARCHIVE, exist_ok=True)
        with open(INDEX, encoding="utf-8") as f:
            lines = f.read().splitlines()
        for name, age in stale:
            shutil.move(os.path.join(SKILLS, name), os.path.join(ARCHIVE, name))
            lines = [l for l in lines if not l.startswith(f"- {name}:")]
            print(f"ARCHIVED {name} -> skills/_archive/{name}")
        with open(INDEX, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        os.makedirs(os.path.join(ROOT, "memory"), exist_ok=True)
        with open(os.path.join(ROOT, "memory", "trim-log.md"), "a", encoding="utf-8") as f:
            for name, age in stale:
                f.write(f"- {today}: archived skill {name} ({age} days unused). Move skills/_archive/{name} back to restore.\n")
    elif stale:
        print("Run again with --apply to archive these.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
