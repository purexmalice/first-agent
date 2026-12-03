# First Agent

**What this is:** a set of plain text files that give your AI a memory and a way of working. You read them, edit them and keep them. Nothing runs on its own. Your agent tells you each time it saves something, and you can open any file to read, edit or delete a line. Whatever your AI reads still goes to your AI provider, same as any chat.

An agent isn't a chat window. It's an AI that lives in a folder on your computer. It can read your files, write new ones, do real tasks, and remember you tomorrow.

This kit is that folder. It runs on the AI plan you already pay for.

## The 5 steps

You never type a command. You download an app, open a folder and paste a prompt. Your agent does the rest.

1. **Download the app.** Use the one that matches your plan:

| You have | Download | Guide |
|---|---|---|
| A ChatGPT plan (Free works, paid is smoother) | The ChatGPT desktop app, with Codex inside | `HOW-TO-CODEX.md` |
| A paid Claude plan (Pro, Max, Ultra, Team or Enterprise) | The Claude desktop app, with the Code tab | `HOW-TO-CLAUDE-CODE.md` |

Each guide links the official download page. Install it like any other app, then sign in.

2. **Open the kit folder in it.** Unzip the kit and put the folder somewhere you'll find it (Documents is fine). In the app, choose to open a folder and pick the kit folder. Only that one folder, never your whole computer or your home folder. A folder isn't a lock, though. What your agent can reach depends on its permissions, so leave its approval prompts on and keep sensitive files out of reach.
3. **Paste the setup prompt.** Open `SETUP-PROMPT.md`, copy the prompt, paste it. Your agent asks you up to 10 short questions, then fills in `SOUL.md`, `USER.md` and `MEMORY.md` for you.
4. **Give it a first real task.** Your guide has a small one. It takes a minute and shows you the agent is working on your files, not just talking.
5. **See it remember you.** Close it. Tomorrow, open the same folder and ask: "What do you know about me?" It answers from its files.

You'll have your own agent running in about 10 minutes.

## Your agent runs the scripts

The kit has a few small helper scripts (the safe saver, the size checker, the note search). Your agent runs them. You don't. If one needs Python and your computer doesn't have it, your agent says so in plain words and walks you through it.

## Already use a terminal agent?

These three run in a terminal, the text window that comes with your computer, where you type commands instead of clicking. They have no download-and-click app, so they're not the easy route. If you've never used a terminal, skip this section and use one of the two apps above.

| You have | Use | Guide |
|---|---|---|
| A Gemini API key (paid keys are the safe bet) | Gemini CLI | `HOW-TO-GEMINI-CLI.md` |
| SuperGrok or X Premium Plus | Grok Build (beta) | `HOW-TO-GROK-BUILD.md` |
| None of those, or you want free and open | Hermes Agent | `HOW-TO-HERMES.md` |

## What makes it a good agent

- **Memory.** Four small files load every session: `SOUL.md` (who your agent is), `USER.md` (who you are), `MEMORY.md` (what's worth remembering) and `skills/INDEX.md`. Each has a size limit, so it stays fast. Daily notes sit in `memory/` and get searched only when you ask.
- **Skills.** When you teach it a procedure, it saves the steps as a skill. Next time you don't explain it again.
- **Self-learning.** At the end of every task it asks itself: did I learn a fact, a preference, a correction or a procedure? If yes, it saves it and tells you in one line. Your corrections count most.
- **Tidying.** Skills you haven't used for 30 days move to an archive. Once a month it condenses its memory.

## What's in the folder

- `AGENTS.md`: the rules. One file, every agent. `CLAUDE.md` and `.gemini/settings.json` point the tools that need a nudge to it.
- `SOUL.md`, `USER.md`, `MEMORY.md`: the agent's memory of itself, you and your work.
- `memory/`: daily notes.
- `skills/`: `INDEX.md` plus the skills. Comes with `skill-trim`.
- `scripts/`: a size checker, a safe writer that refuses text over the limit, and a note search. Your agent runs them. Plain Python, nothing else to install.
- `claude/`: an optional Claude Code add-on for the learning step.
- `SOURCES.md`: where each download page and command came from.

## Tips

- Edit any file yourself. It's plain text.
- If the agent gets something wrong, tell it. It saves the fix.
- Never paste passwords, API keys or card numbers into chat or into these files.
- Back up the whole folder. Your agent's memory is in it.
- Switch agents any time. Open the same folder in a different one and it knows you.

It's free. Share the download link with anyone who wants their first agent. Once you've filled this folder in, it holds your own notes, so share the link, not the folder.

## Who made this

Electric Head (electrichead.ai). First Agent is a free kit.
