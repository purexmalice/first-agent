# Make your first agent with Gemini CLI

Get it from the official page: https://github.com/google-gemini/gemini-cli
The command in Step 1 is the same one that page gives.

Gemini CLI is Google's open source terminal agent.

**Read this first.** Since June 18, 2026, Google's own docs say free Gemini CLI use and Google AI Pro or Ultra plans moved to a different tool, Antigravity CLI (`agy`). Gemini CLI still works with a Gemini API key. A free key from Google AI Studio worked in our test, though Google's current docs lean toward paid keys for Gemini CLI, so expect it to change. Limits: Google's pricing page listed a free daily limit on the Flash model when we checked (about 250 requests a day), but limits change and vary by model and project, so check AI Studio for yours. A paid key raises the limits, though they still vary by model and tier (AI Studio shows yours). Google's pages don't spell out the free key since June 18. Our test on Gemini CLI 0.71.1 signed in with one and then hit the free daily limit. If you only have a Google AI Pro or Ultra plan, or want to sign in with your Google account, use Antigravity CLI instead. It reads `AGENTS.md` too, but this kit hasn't been tested on it.

## Step 1: Install

You need Node.js. Then:

```
npm install -g @google/gemini-cli
```

Or on a Mac with Homebrew: `brew install gemini-cli`.

On Windows, install Node.js from nodejs.org first. Then, in PowerShell, run this instead (it's `npm.cmd`, not `npm`):

```
npm.cmd install -g @google/gemini-cli
```

Why `.cmd`? PowerShell's default setting blocks the `npm` and `gemini` script shortcuts. The `.cmd` versions run fine. Command Prompt works too.

Check it worked (on Windows, type `gemini.cmd --version`):

```
gemini --version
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

## Step 2: Sign in with a Gemini API key

1. Make a key at https://aistudio.google.com/apikey (the free one is fine)
2. Set it in your terminal. Pick your system.

Mac or Linux (Terminal):

```
export GEMINI_API_KEY="paste-your-key-here"
```

Windows (PowerShell):

```
$env:GEMINI_API_KEY="paste-your-key-here"
```

This lasts until you close the window.

Never save the key inside this folder or paste it into a file the agent can read.

## Step 3: Open your agent's folder

```
cd path/to/your/agent-folder
gemini
```

Windows PowerShell: type `gemini.cmd` instead of `gemini`.

Gemini CLI normally reads a file called `GEMINI.md`. This kit includes `.gemini/settings.json`, which tells it to read `AGENTS.md` instead. If it asks whether you trust the folder, say yes only if this is the folder you just unzipped. Trusting it lets Gemini read and edit files there.

It then asks how you want to sign in. Pick **Use Gemini API Key**. It shows a box for the key. If your key isn't filled in, paste it, then confirm. Wait until you see the normal prompt where you can type. Don't paste anything else before that.

## Step 4: First run

Only once you're signed in and see the normal prompt, paste the prompt from `SETUP-PROMPT.md`. Answer its questions. When it asks to edit files, approve. When it's done, open `USER.md` and see your own words in it.

## Step 5: Make it do something real

Paste this:

```
Look at the files in this folder and tell me, in 5 lines, what you know about me and what you can do for me. Then write a one-page plan for my top goal as plan.md in this folder.
```

You'll see a new `plan.md` appear. That's an agent working on your files.

## Step 6: Tomorrow

Type `/quit`. Set your key again (same command as Step 2) if you opened a new terminal. Open `gemini` (Windows: `gemini.cmd`) in the same folder and ask: "What do you know about me?"

## If something's off

- It says it can't find `AGENTS.md`: you're in the wrong folder, or you skipped the trust prompt.
- A "503" or "overloaded" error: wait a minute and send it again. It's Google's side.
