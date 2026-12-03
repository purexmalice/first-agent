# Make your first agent with Gemini CLI

Gemini CLI is Google's open source agent.

This one has no download-and-click app that we've checked. If the official page asks you to type commands, stop and use Codex (`HOW-TO-CODEX.md`) or Claude Code (`HOW-TO-CLAUDE-CODE.md`) instead.

Official page: https://github.com/google-gemini/gemini-cli

**Read this first.** Since June 18, 2026, Google's own docs say free Gemini CLI use and Google AI Pro or Ultra plans moved to a different tool, Antigravity (https://antigravity.google/docs/cli/install). Gemini CLI still works with a Gemini API key. A free key from Google AI Studio worked in our test, but it hit the free daily limit, and Google's current docs lean toward paid keys, so expect it to change. Limits vary by model and project. AI Studio shows yours. If you only have a Google AI Pro or Ultra plan, use Antigravity instead. It reads `AGENTS.md` too, but this kit hasn't been tested on it.

## Step 1: Download it

Go to the official page above and follow its download link.

## Step 2: Sign in with a Gemini API key

Make a key at https://aistudio.google.com/apikey (the free one is fine). Give it to Gemini only where the official page says to. Never save the key inside this folder or paste it into a file the agent can read.

## Step 3: Open the kit folder

Unzip the kit and open that one folder in Gemini. If it asks whether you trust the folder, say yes only if it's the folder you just unzipped. Trusting it lets Gemini read and edit files there. This kit includes a settings file that tells Gemini to read `AGENTS.md`.

Pick **Use Gemini API Key** if it asks how you want to sign in. Wait until you see the normal prompt where you can type before you paste anything.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files or run something, read what it wants and approve only if you understand it. Keep the approval prompts on. When it's done, open `USER.md` and see your own words in it.

The kit has a few small helper scripts. Your agent runs them, not you. If one needs Python and your computer doesn't have it, the agent will tell you in plain words and walk you through it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close it. Open the same folder in it again and ask: "What do you know about me?"

## If something's off

- It says it can't find `AGENTS.md`: you opened the wrong folder, or you skipped the trust prompt.
- A "503" or "overloaded" error: wait a minute and send it again. It's Google's side.
