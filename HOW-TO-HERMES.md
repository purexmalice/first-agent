# Make your first agent with Hermes Agent

Hermes Agent is an open source agent from Nous Research. It's free to start, and you can choose a different AI model later. That makes it the pick if you don't have a ChatGPT, Claude or Grok plan.

This one has no download-and-click app that we've checked. If the official page asks you to type commands, stop and use Codex (`HOW-TO-CODEX.md`) or Claude Code (`HOW-TO-CLAUDE-CODE.md`) instead.

Official page: https://hermes-agent.nousresearch.com/

## Step 1: Download it

Go to the official page above and download the version for your computer. Its installation guide is https://hermes-agent.nousresearch.com/docs/getting-started/installation.

## Step 2: Connect a model

When it asks how you want to power Hermes, pick **Free, start now**. No account and no API key. If you don't see that choice, it isn't available to you, so pick another option. Already pay for ChatGPT or SuperGrok? Pick that and sign in with your plan. No extra key.

## Step 3: Open the kit folder

Unzip the kit and open that one folder in Hermes. It reads `AGENTS.md` in the folder you open. It keeps its own `SOUL.md` elsewhere, so it doesn't read this kit's `SOUL.md` on its own. That's fine: `AGENTS.md` tells it to read this folder's files, and it does.

## Step 4: First run

Say: **Set me up.** Your agent reads `AGENTS.md` and starts the interview itself. Answer its questions. When it asks to edit files or run something, read what it wants and approve only if you understand it. Keep the approval prompts on. When it's done, open `USER.md` and see your own words in it.

The kit has a few small helper scripts. Your agent runs them, not you. If one needs Python and your computer doesn't have it, the agent will tell you in plain words and walk you through it.

## Step 5: Make it do something real

Say this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close it. Open the same folder in it again and ask: "What do you know about me?"
