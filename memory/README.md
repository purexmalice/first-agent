# memory/

Daily notes. One file per day, named `YYYY-MM-DD.md`. It's a log, not a briefing.

## What goes in
One or two plain sentences per entry: decisions, corrections, deadlines, anything you'd want to know next week.

## What stays out
Passwords, keys, card numbers. Long transcripts and tool output. Guesses.

## How it's used
- The agent doesn't read these at the start of a session. That keeps every chat small.
- It reads them when you ask ("what did we decide about the quote?"), or before it says "I don't know".
- It searches first, then opens only the file that matches:
  `python3 scripts/search_notes.py "supplier quote"` (Windows: `py`)
  No Python? Mac or Linux: `grep -rin "supplier" memory/`. Windows PowerShell: `Select-String -Path memory\*.md -Pattern "supplier"`.
- The lasting stuff gets moved up into `MEMORY.md` (or a skill). Old notes stay here as history.

You can read, edit or delete any note. They're plain text. See `2026-01-12.md` for an example.
