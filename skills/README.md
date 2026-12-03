# skills/

A skill is a saved procedure, so you don't explain the same thing twice.

## How the agent uses them
1. It reads `INDEX.md` every session. One line per skill.
2. It opens a skill's `SKILL.md` only when that line matches the task.
3. After using one, it updates `last_used` in the skill's header.

## Add one
Ask: "Save what we just did as a skill." Or by hand:
1. Make `skills/<short-name>/SKILL.md` that starts with this header:
```
---
name: short-name
description: what it does and when to use it
created: 2026-01-12
last_used: 2026-01-12
---
```
2. Write the steps in plain words, under the header. Short and specific beats long and vague.
3. Add one line to `INDEX.md`: `- short-name: when to use it`

## Retire one
A skill unused for 30 days moves to `skills/_archive/`. Nothing is deleted, so you can move it back. `skill-trim` does this (and add `pinned: true` to a skill's header to keep it forever).

Included: `skill-trim`. It reviews a chat you paste in, so it never needs to read your computer's chat history.
