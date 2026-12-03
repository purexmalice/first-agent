# Make your first agent with Claude Code

Claude Code is Anthropic's agent. It's the Code tab inside the Claude desktop app. You never type a command. Your agent runs the commands for you, and asks first.

Official page: https://code.claude.com/docs/en/desktop-quickstart

It needs a paid Claude plan: Pro, Max, Ultra, Team or Enterprise. Claude Free doesn't include it. On Free, open `README.md` and pick a free agent instead.

## Step 1: Download the app

Download the Claude desktop app from the official page above and install it like any other app:

- Mac: https://claude.ai/claude-code/desktop-download?platform=mac
- Windows: https://claude.ai/claude-code/desktop-download?platform=win-x64

Linux is in beta. The official page covers it.

## Step 2: Sign in

Open the app and sign in with your Claude account.

## Step 3: Open the kit folder

Unzip the kit and put the folder somewhere you'll find it (Documents is fine). In the app, open the **Code** tab. Pick **Local**, then choose **Open folder** and pick the kit folder. Pick the one folder only, not your whole computer.

The docs describe dragging files into the prompt, and don't say a folder can be dropped in. Use **Open folder**.

The kit has a `CLAUDE.md` with one line, `@AGENTS.md`. Claude Code reads it at the start of every session, and that line pulls in the rules.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files or run something, read what it wants and choose Yes only if you understand it. Keep the approval prompts on. An approved command can reach anything your account can, so the folder is a habit, not a lock. When it's done, open `USER.md` and see your own words in it.

The kit has a few small helper scripts. Your agent runs them, not you. If one needs Python and your computer doesn't have it, the agent will tell you in plain words and walk you through installing it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close the app. Open it again, open the same folder in the Code tab, and ask: "What do you know about me?"

## Optional: a nudge that never forgets

Claude Code can remind the agent to do its learning step after every reply. Ask your agent: "Add the hooks block from `claude/settings-snippet.json` to `.claude/settings.json`." It does the edit for you. To turn it off, ask it to remove the block.

## Handy things to ask

- Ask your agent to run the size checker (`scripts/budget.py`) to see how full each file is.
- Ask it to search your daily notes. It runs `scripts/search_notes.py` for you.
- Say "run skill-trim" once a month to tidy memory.

## If you're comfortable with the terminal

The terminal is the text window that comes with your computer, where you type commands instead of clicking. You don't need it for any of the steps above. If you'd rather use Claude Code there, the vendor's page is https://code.claude.com/docs/en/quickstart. On Mac, Linux or WSL the install line is:

```
curl -fsSL https://claude.ai/install.sh | bash
```

On Windows PowerShell it's:

```
irm https://claude.ai/install.ps1 | iex
```

Then `cd` into the kit folder and run `claude`. Sign in when it asks.
