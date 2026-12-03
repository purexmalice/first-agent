# Make your first agent with Hermes Agent

Get it from the official page: https://hermes-agent.nousresearch.com/docs/getting-started/installation
The command in Step 1 is the same one that page gives.

Hermes Agent is an open source agent from Nous Research. It's free to install, and it has a free way to start. You can also choose a different AI model later. That makes it the pick if you don't have a ChatGPT, Claude or Grok plan.

## Step 1: Install

Terminal, Mac, Linux or WSL2:

```
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
```

Windows PowerShell:

```
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

Open a new terminal window, then check it worked:

```
hermes --version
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

## Step 2: Connect a model

```
hermes setup
```

It asks "How do you want to power Hermes?" Pick **Free, start now**. No account and no API key. It runs on a free model called `nous/welcome`. You can do this once per computer user, and only when you answer in a terminal. If you don't see that choice, it isn't available to you. Pick another option below.

Already pay for ChatGPT or SuperGrok? Run `hermes model` and pick OpenAI Codex or xAI Grok. You sign in with that plan, no extra key.

Want more models? Nous Portal is the paid option. It needs a subscription. Run `hermes setup --portal` to sign in. You can also run `hermes setup` and pick another provider with your own key.

## Step 3: Open your agent's folder

```
cd path/to/your/agent-folder
hermes
```

Hermes reads `AGENTS.md` in the folder you start it from. It doesn't read this kit's `SOUL.md` on its own, because Hermes keeps its own `SOUL.md` elsewhere. That's fine: `AGENTS.md` tells it to read this folder's files, and it does.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to run something, approve. When it's done, open `USER.md` and see your own words in it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close it. Run `hermes` again in the same folder and ask: "What do you know about me?"

## Good to know

- One question without the full screen: `hermes -z "your question"`.
- If your folder isn't a git folder, Hermes only looks in the folder you started in. Start it from inside the agent folder.
