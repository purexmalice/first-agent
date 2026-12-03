---
name: skill-trim
description: Run after a session where the agent got corrected, when MEMORY.md is near its cap, or once a month. Finds what really caused each mistake and proposes numbered fixes that cut before they add. Also keeps skills/INDEX.md in sync, archives skills unused for 30 days, and condenses MEMORY.md. Nothing changes until the user approves by number.
created: 2026-01-12
last_used: 2026-01-12
pinned: true
---

# skill-trim

Rules pile up. Piles get ignored. When something goes wrong the easy move is to add a rule, and a month later the files are twice as long and the agent's worse. This skill goes the other way: find the real cause, fix it in the right spot, and leave the files shorter than you found them.

On Windows, type `py` where this file says `python3`.

## Two modes
- **Review (default).** Read, diagnose, propose. Change nothing. "Run skill-trim" only ever means review.
- **Apply.** Only after the user names numbers ("apply 1, 3 and 4"). Do exactly those.

## When to run
- After a session with corrections, or when the user says "it keeps doing that".
- When a file is over 90% of its cap (`python3 scripts/budget.py`).
- Once a month: the monthly pass (section 6).

## 1. Get the real evidence
Summaries drop exactly the stuff you need.
1. **The pasted chat first.** Ask the user to paste the chat to review, or just the part where things went wrong. If it's long, ask for the part from the first correction onward. Read it all before you judge anything.
2. **Can't paste it?** Use the notes in `memory/` and say at the top of your report that you only saw part of it.
3. Search `memory/` for corrections: `python3 scripts/search_notes.py "CORRECTION"`.

Don't ask for passwords, keys or card numbers. If the pasted chat has any, skip them and say so. Your AI provider already sees what you paste, so only paste what you're fine sharing with it.

## 2. List what went wrong
One line each: what the agent did, what the user wanted, which turn. Count: corrections, drafts thrown out, questions the agent didn't need to ask, the same failing step repeated, things forgotten after a compaction, work the user did that the agent could've done.

## 3. Find the cause, not the symptom
Read every file that could own the mistake, in full. Then pick one cause:

| Cause | Fix |
|---|---|
| A line was wrong or out of date | Rewrite or delete it |
| A line was vague, so the agent guessed | Make it specific |
| Two lines fought each other | Keep one |
| The right skill existed but never loaded | Fix its INDEX.md line and `description`. Don't copy its rules elsewhere |
| A script or source gave bad info | Fix that, not the instructions |
| The rule was clear and the agent ignored it | **No change.** Shorten the line or move it higher |
| A one-off taste call | **No change** |
| Nothing covers it and it'll come back | Add one line |

The agent's own explanation of its mistake is a guess. Check it against the pasted chat.

## 4. Fix it in the narrowest place
1. The source or script that was wrong. 2. The one skill that owns the task. 3. `USER.md` or `MEMORY.md`. 4. `AGENTS.md` or `SOUL.md`, last resort: they load every turn and are tight on budget.

## 5. Sweep for clutter
Merge duplicates. Keep the newer of two contradictions. Drop stale facts and finished projects. Rewrite orders-to-self as facts. Check each fix by replaying the original mistake against the changed file.

## 6. The monthly pass (curator)
1. **Skills.** `python3 skills/skill-trim/scripts/curate.py` lists skills unused for 30 days (by `last_used`, or `created` if never used) and any drift between `skills/` and `skills/INDEX.md`. On approval, `--apply` moves stale skills to `skills/_archive/` and removes their index lines. Never delete. `pinned: true` skills are skipped.
2. **Index.** Each skill has exactly one line in `skills/INDEX.md`, under 120 characters, saying when to use it. Two skills doing one job: merge them, archive the extra.
3. **MEMORY.md.** Condense it: merge duplicates, drop finished items, fold the Recent lines that still matter into Standing facts. Target under 80% of its cap (2,400 characters).
4. Say what moved and what shrank, in numbers.

## Output
A short numbered list, then totals.

```
Coverage: full pasted chat (412 turns) / partial (notes only)

1. REWRITE MEMORY.md: "<old>" -> "<new>"
   Cause: vague, the agent guessed the wrong price list (turn 61).
2. ARCHIVE skills/invoices (unused 41 days)
3. NO CHANGE  turn 102: clear rule, execution miss.

Lines: -9 +1. MEMORY.md: 2,840 -> 2,310 characters. Skills: 5 -> 4.
```

One ADD max. Removed lines should beat added ones. Nothing wrong? Say "Nothing to change."

## Apply
1. Make exactly the approved changes. Write SOUL, USER, MEMORY and AGENTS only with `python3 scripts/save.py FILE`, which refuses anything over its cap.
2. Copy every deleted or rewritten line, word for word, into `memory/trim-log.md` under today's date, so any change can be undone.
3. Add one line to today's note. Update `last_used` above.
4. Run `python3 scripts/budget.py` and read the changed files back.
