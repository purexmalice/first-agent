#!/usr/bin/env python3
"""Safe writer. Writes a file only if the new text is within its cap. No dependencies.

  1. Write the full new text to memory/.draft with your file tool.
  2. python3 scripts/save.py MEMORY.md --from memory/.draft     (Windows: py scripts\\save.py MEMORY.md --from memory\\.draft)

Over the cap: prints REFUSED, exits 1, and the file and the draft are left exactly as they were.
Under the cap: replaces the file in one step, deletes the draft and prints the new size.
Also works: --file PATH (same, keeps the file) or the new text on stdin (Mac and Linux: a heredoc).
Use it for SOUL.md, USER.md, MEMORY.md and AGENTS.md. It works for any file inside this folder.
A --from draft is only deleted if it's memory/.draft in this folder.
"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import budget  # noqa: E402


def main(argv):
    if not argv or argv[0].startswith("--"):
        print(__doc__)
        return 2
    name = argv[0]
    path = os.path.realpath(os.path.join(budget.ROOT, name))
    if os.path.commonpath([path, os.path.realpath(budget.ROOT)]) != os.path.realpath(budget.ROOT):
        print(f"REFUSED {name}: outside this folder")
        return 1
    draft = None
    for flag in ("--from", "--file"):
        if flag in argv:
            i = argv.index(flag)
            if i + 1 >= len(argv):
                print(f"{flag} needs a file path")
                return 2
            src = argv[i + 1]
            try:
                with open(src, encoding="utf-8-sig") as f:
                    text = f.read()
            except OSError as e:
                print(f"REFUSED {name}: can't read {src} ({e.strerror})")
                return 1
            if flag == "--from":
                draft = src
            break
    else:
        try:
            sys.stdin.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
        text = sys.stdin.read()
    ok, msg = budget.verdict(name, text)
    print(msg)
    if not ok:
        return 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.replace(tmp, path)
    own_draft = os.path.realpath(os.path.join(budget.ROOT, "memory", ".draft"))
    if draft and os.path.realpath(draft) == own_draft and own_draft != path:
        try:
            os.remove(draft)
        except OSError:
            pass
    print(f"Saved {name}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
