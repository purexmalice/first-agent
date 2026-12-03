# First Agent

**What this is:** a set of plain text files that give your AI a memory and a way of working. You read them, edit them and keep them. Nothing runs on its own. Your agent tells you each time it saves something, and you can open any file to read, edit or delete a line. Whatever your AI reads still goes to your AI provider, same as any chat.

An agent isn't a chat window. It's an AI that lives in a folder on your computer. It can read your files, write new ones, do real tasks, and remember you tomorrow.

This kit is that folder. You'll have your own agent running in about 10 minutes, on the AI plan you already pay for.

## The 6 steps

1. **Pick your agent.** Use the one that matches your plan:

| You have | Use | Guide |
|---|---|---|
| A ChatGPT plan | Codex | `HOW-TO-CODEX.md` |
| A Claude plan | Claude Code | `HOW-TO-CLAUDE-CODE.md` |
| A Gemini API key (paid keys are the safe bet) | Gemini CLI | `HOW-TO-GEMINI-CLI.md` |
| SuperGrok or X Premium Plus | Grok Build (beta) | `HOW-TO-GROK-BUILD.md` |
| None of those, or you want free and open | Hermes Agent | `HOW-TO-HERMES.md` |

2. **Install it.** Your guide has the one command to paste.
3. **Use it in one project folder, not your whole computer.** Unzip the kit, put the folder somewhere you'll find it (Documents is fine), and open your agent inside that folder only. Don't point your agent at your whole computer or your home folder. It only needs this one folder. A folder isn't a lock, though. What your agent can reach depends on its permissions, so leave its approval prompts on and keep sensitive files out of reach.
4. **Paste the setup prompt.** Open `SETUP-PROMPT.md`, copy the prompt, paste it. Your agent asks you up to 10 short questions, then fills in `SOUL.md`, `USER.md` and `MEMORY.md` for you.
5. **Give it a first real task.** Your guide has a small one. It takes a minute and shows you the agent is working on your files, not just talking.
6. **See it remember you.** Close it. Tomorrow, open it in the same folder and ask: "What do you know about me?" It answers from its files.

## Windows: install Python once

The kit's small helper scripts (the safe saver, the size checker, the note search) need Python 3.9 or newer. On a Mac, the first time something needs Python, a pop-up may offer to install the Command Line Tools. Click Install and wait for it to finish. It can take a few minutes. Then carry on.

On Windows, open PowerShell and run:

```
winget install Python.Python.3.12
```

Open a new PowerShell window and check it:

```
py --version
```

No winget? Install Python from python.org and tick "Add python.exe to PATH". Wherever this kit says `python3`, Windows uses `py`.

## Never used a terminal?

Agents like these run in a terminal, the text window that comes with your computer.
- Mac: press Command and Space, type Terminal, press Enter.
- Windows: open the Start menu, type PowerShell, press Enter.

Paste a command, press Enter. To move into your agent's folder, type `cd`, a space, then drag the folder into the window and press Enter.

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
- `scripts/`: a size checker, a safe writer that refuses text over the limit, and a note search. Plain Python, nothing else to install.
- `claude/`: an optional Claude Code add-on for the learning step.
- `SOURCES.md`: where each install command came from.

## Tips

- Edit any file yourself. It's plain text.
- If the agent gets something wrong, tell it. It saves the fix.
- Never paste passwords, API keys or card numbers into chat or into these files.
- Back up the whole folder. Your agent's memory is in it.
- Switch agents any time. Open the same folder in a different one and it knows you.

It's free. Share the download link with anyone who wants their first agent. Once you've filled this folder in, it holds your own notes, so share the link, not the folder.

## Who made this

Electric Head (electrichead.ai). First Agent is a free kit.
