# Make your first agent with Codex (ChatGPT)

Get it from the official page: https://learn.chatgpt.com/docs/codex/cli
The command in Step 1 is the same one that page gives.

Codex is OpenAI's agent. It comes with your ChatGPT plan, so there's nothing extra to buy. You can use the Codex app or the terminal version. Both read the same folder.

## Step 1: Install

Terminal, Mac or Linux:

```
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Windows: the Codex app (below) is the easy route. You don't need the terminal version at all.

Already use npm? This works on Mac and Linux. On Windows, type `npm.cmd` instead of `npm`:

```
npm install -g @openai/codex
```

Check it worked:

```
codex --version
```

Prefer a normal app? Download the Codex app for Mac, Windows or Linux from the Codex page in the ChatGPT docs, open it and sign in. See `SOURCES.md`.

Windows only: the kit's helper scripts need Python 3.9 or newer. In PowerShell, run:

```
winget install Python.Python.3.12
```

Open a new PowerShell window and check it:

```
py --version
```

No winget? Install Python from python.org and tick "Add python.exe to PATH". Where this kit says `python3`, type `py`. On a Mac, the first time it needs Python, a pop-up may offer to install the Command Line Tools. Click Install and wait for it to finish.

## Step 2: Sign in with your ChatGPT plan

**In the Codex app:** open it and choose **Sign in with ChatGPT**. That's all of Step 2. The app doesn't install the terminal version, and you don't need it. Go to Step 3.

**In the terminal:** run `codex` once (on Windows, install it first with the npm line above). When it asks, choose **Sign in with ChatGPT** and finish in your browser. No API key needed.

## Step 3: Open your agent's folder

```
cd path/to/your/agent-folder
codex
```

Codex reads `AGENTS.md` in that folder on its own. You don't set anything up. In the app, add your agent's folder as a project, then use the app's chat box. You won't need a terminal.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files, approve. When it's done, open `USER.md` and see your own words in it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close Codex. Open it in the same folder and ask: "What do you know about me?"

## If something's off

- `codex: command not found`: open a new terminal window and try again.
- Codex ignores your rules: you're probably in the wrong folder. Run `pwd` and check you're inside the agent folder.
