#!/usr/bin/env python3
"""Optional Claude Code Stop hook: reminds the agent to run its learning step.

When the agent finishes a reply without a "Saved:" or "Nothing to save." line,
this blocks the stop once and tells it to do the learning step from AGENTS.md.
It never loops: if the hook already fired this turn, it lets the agent stop.
Plain Python 3, no dependencies. If anything is odd, it stays out of the way.
"""
import json
import sys

REMINDER = (
    "Learning step (AGENTS.md): did you learn a fact, a preference, a correction or a repeatable "
    "procedure in this task? If yes, check the size caps, save it (USER.md, MEMORY.md or a skill), "
    "and end with one line: 'Saved: <what, where>'. If not, end with: 'Nothing to save.'"
)


def last_assistant_text(path):
    last = ""
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                msg = row.get("message") if isinstance(row, dict) else None
                if row.get("type") == "assistant" and isinstance(msg, dict):
                    parts = msg.get("content")
                    if isinstance(parts, list):
                        text = " ".join(p.get("text", "") for p in parts if isinstance(p, dict) and p.get("type") == "text")
                        if text.strip():
                            last = text
    except OSError:
        pass
    return last


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return 0
    if data.get("stop_hook_active"):
        return 0
    text = data.get("last_assistant_message") or last_assistant_text(data.get("transcript_path", ""))
    if "Saved:" in text or "Nothing to save" in text:
        return 0
    print(REMINDER, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
