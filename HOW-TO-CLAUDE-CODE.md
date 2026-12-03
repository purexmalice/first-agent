# Make your first agent with Claude Code

Get it from the official page: https://code.claude.com/docs/en/quickstart
The command in Step 1 is the same one that page gives.

Claude Code is Anthropic's agent. It signs in with a paid Claude plan (Pro, Max, Team or Enterprise) or a Claude Console account.

On Claude Free? Claude Code isn't included. Open `README.md` and pick a free agent, like Hermes, instead.

## Step 1: Install

Terminal, Mac, Linux or WSL:

```
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell:

```
irm https://claude.ai/install.ps1 | iex
```

Open a new terminal window, then check it worked:

```
claude --version
```

Windows only: the kit's helper scripts need Python 3.9 or newer. In PowerShell, run:

```
winget install Python.Python.3.12
```

Open a new PowerShell window and check it:

```
py --version
```

No winget? Install Python from python.org and tick "Add python.exe to PATH". Where this kit says `python3`, type `py`. On a Mac, the first time it needs Python, a pop-up may offer to install the Command Line Tools. Click Install and wait for it to finish.

## Step 2: Open your agent's folder

```
cd path/to/your/agent-folder
claude
```

The first time, it asks you to sign in. Pick your Claude account and finish in your browser.

## Step 3: It reads your rules by itself

This folder has a `CLAUDE.md` with one line, `@AGENTS.md`. Claude Code reads `CLAUDE.md` at the start of every session, and that line pulls in the rules.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files, choose Yes. It only touches files in this kit folder, and you can read each change before you accept it. When it's done, open `USER.md` and see your own words in it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Type `/exit`. Open it again in the same folder and ask: "What do you know about me?"

## Optional: a nudge that never forgets

Claude Code can remind the agent to do its learning step after every reply. Copy the `hooks` block from `claude/settings-snippet.json` into `.claude/settings.json` in this folder. On Windows, change `python3` to `py` in its command. To turn it off, delete the block.

## Handy commands

- `python3 scripts/budget.py` shows how full each file is.
- `python3 scripts/search_notes.py "words"` searches your daily notes.
- On Windows, type `py` instead of `python3`.
- Say "run skill-trim" once a month to tidy memory.
