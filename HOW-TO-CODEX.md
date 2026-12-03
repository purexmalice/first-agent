# Make your first agent with Codex (ChatGPT)

Codex is OpenAI's agent. It lives inside the ChatGPT desktop app and comes with your ChatGPT plan, so there's nothing extra to buy. You never type a command. Your agent runs the commands for you.

Official page: https://learn.chatgpt.com/docs/app (OpenAI's own ChatGPT docs)

## Step 1: Download the app

Go to the official page above. Download the ChatGPT desktop app for your computer (Mac, Windows or Linux) and install it like any other app.

## Step 2: Sign in

Open the app and sign in with your ChatGPT account. Any ChatGPT plan works. Free and Go have lower limits, so a paid plan is smoother.

## Step 3: Open the kit folder

Unzip the kit and put the folder somewhere you'll find it (Documents is fine). In the app, switch the picker at the top of the new chat page from ChatGPT to **Codex**. Then choose to open a folder and pick the kit folder. Pick the one folder only, not your whole computer.

The docs say "open a folder", and don't mention dragging one in. Use the folder picker. Codex reads `AGENTS.md` in that folder on its own.

## Step 4: First run

Paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files or run something, read what it wants and approve only if you understand it. Keep the approval prompts on. When it's done, open `USER.md` and see your own words in it.

The kit has a few small helper scripts. Your agent runs them, not you. If one needs Python and your computer doesn't have it, the agent will tell you in plain words and walk you through installing it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Close the app. Open it again, open the same folder in Codex, and ask: "What do you know about me?"

## If something's off

- Codex ignores your rules: you're probably in the wrong folder. Open the kit folder itself, the one that holds `AGENTS.md`.
- Don't see Codex in the picker: update the app, then check the official page above.

## If you're comfortable with the terminal

The terminal is the text window that comes with your computer, where you type commands instead of clicking. You don't need it for any of the steps above. If you'd rather use Codex there, the vendor's page is https://learn.chatgpt.com/docs/codex/cli and the install line is:

```
curl -fsSL https://chatgpt.com/codex/install.sh | sh
```

Then `cd` into the kit folder and run `codex`. Sign in with ChatGPT when it asks.
