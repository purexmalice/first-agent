# Make your first agent with Grok Build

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

Windows only: the kit's helper scripts need Python 3.9 or newer. In PowerShell, run:

```
winget install Python.Python.3.12
```

Open a new PowerShell window and check it:

```
py --version
```

No winget? Install Python from python.org and tick "Add python.exe to PATH". Where this kit says `python3`, type `py`. On a Mac, the first time it needs Python, a pop-up may offer to install the Command Line Tools. Click Install and wait for it to finish.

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
