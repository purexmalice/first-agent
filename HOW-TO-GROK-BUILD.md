# Make your first agent with Grok Build

**This one runs in a terminal.** A terminal is the text window that comes with your computer, where you type commands instead of clicking. If you've never used one, use Codex (`HOW-TO-CODEX.md`) or Claude Code (`HOW-TO-CLAUDE-CODE.md`) instead. They're apps you download and click.

Get it from the official page: https://docs.grok.com/build/overview
The command in Step 1 is the same one that page gives.

Grok Build is xAI's terminal agent. It's in early beta and it's open to SuperGrok and X Premium Plus subscribers.

## Step 1: Install

Terminal, Mac or Linux:

```
curl -fsSL https://x.ai/cli/unified/install.sh | bash
```

Windows PowerShell:

```
irm https://x.ai/cli/unified/install.ps1 | iex
```

Open a new terminal window, then check it worked:

```
grok --version
```

Python: the kit's helper scripts need it. Your agent runs them, not you. If Python's missing, the agent says so in plain words and walks you through installing it.

## Step 2: Sign in with your Grok plan

Run `grok`. It opens your browser. Sign in with the account that has SuperGrok or X Premium Plus. No browser on that machine? Run `grok login --device-auth`.

## Step 3: Open your agent's folder

```
cd path/to/your/agent-folder
grok
```

Grok Build reads `AGENTS.md` (and `CLAUDE.md`) in the folder. It only does that for folders you trust. Trusting lets it read and edit files in this one folder, so say yes only if you put this folder somewhere you're fine with that.

Want to check? Run `grok inspect` in the folder. It lists what Grok found.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files, approve. When it's done, open `USER.md` and see your own words in it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close it. Run `grok` again in the same folder and ask: "What do you know about me?"

## If something's off

- "Not signed in": run `grok login`.
- Your plan doesn't show Grok Build yet: it's a beta, and access can change. Check https://docs.grok.com/build/overview.
