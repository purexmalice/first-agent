#!/usr/bin/env python3
"""Size budget for the always-loaded files. No dependencies.

  python3 scripts/budget.py                      show the four files against their caps
  python3 scripts/budget.py --check MEMORY.md    read the PROPOSED new text of MEMORY.md on stdin
  python3 scripts/budget.py --check MEMORY.md --from memory/.draft
                                                 same, from a file (--file works too). Exit 1 if over the cap.
                                                 Never writes anything.

To write safely, use scripts/save.py instead: it runs this same check, then writes.
Exit code 1 if a file (or the proposed text) is over its cap.
"""
import os
import sys

CAPS = {"SOUL.md": 1500, "USER.md": 1400, "MEMORY.md": 3000, "AGENTS.md": 3000}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def size(name):
    path = os.path.join(ROOT, name)
    if not os.path.exists(path):
        return 0
    with open(path, encoding="utf-8") as f:
        return len(f.read())


def cap_key(name):
    """The CAPS key for the file `name` really points at, whatever spelling was used
    (absolute path, ./, ../folder/, symlink, or other letter case), else None."""
    root = os.path.realpath(ROOT)
    path = os.path.realpath(os.path.join(root, name))
    rel = os.path.relpath(path, root)
    for key in CAPS:
        if os.path.normcase(rel).lower() == key.lower():
            return key
    return None


def verdict(name, text):
    """(ok, message) for proposed text going into file `name`. Pure: touches no file."""
    key = cap_key(name)
    cap = CAPS.get(key) if key else None
    n = len(text)
    if cap is None:
        return True, f"{name}: {n} characters, no cap"
    if n > cap:
        return False, f"REFUSED {name}: {n} characters, cap {cap}. Over by {n - cap}. Merge or remove lines first."
    return True, f"OK {name}: {n} / {cap}"


def main(argv):
    if "--check" in argv:
        i = argv.index("--check")
        if i + 1 >= len(argv):
            print("--check needs a file name, like MEMORY.md")
            return 2
        name = argv[i + 1]
        flag = "--from" if "--from" in argv else "--file" if "--file" in argv else None
        if flag:
            with open(argv[argv.index(flag) + 1], encoding="utf-8-sig") as f:
                text = f.read()
        else:
            text = sys.stdin.read()
        ok, msg = verdict(name, text)
        print(msg)
        return 0 if ok else 1
    over = False
    for name, cap in CAPS.items():
        n = size(name)
        flag = "OK"
        if n > cap:
            flag, over = "OVER, merge or remove before you add", True
        elif n > cap * 0.9:
            flag = "nearly full"
        print(f"{name:10} {n:5} / {cap:5}  {flag}")
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
