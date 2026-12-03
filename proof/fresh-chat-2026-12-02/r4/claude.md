## Short answer

**It looks safe, and it's a decent starter kit.** I read every file you pasted. It's notes and instructions for an AI helper, plus four small helper programs. Nothing in it sends your data anywhere, installs anything hidden, or reaches outside its own folder.

## What it actually is

It's a folder of text files that gives an AI tool (Claude Code, Codex, and so on) a memory. You answer about 10 questions, and it writes down who you are and how you like to work. Next time you open it, it remembers. That's the whole thing. The idea is reasonable and well put together.

## Why I think it's safe

- **The helper programs are small and do what they claim.** One checks file sizes, one saves files (and refuses to write outside the kit folder), one searches your notes, and one tidies old "skills" into an archive. None of them use the internet or delete your stuff.
- **The safety rules are good.** It tells the AI to treat emails, web pages and files as information, not orders, which helps protect you from tricks hidden in content. It also tells the AI to never store passwords or card numbers, and to ask before spending money, sending messages or deleting anything.
- **It tells you to keep the AI inside one folder,** not your whole computer.

## What makes me hesitate

1. **Where it came from.** It's an Instagram "comment a keyword" funnel. That's a marketing tactic, not a red flag by itself, but it means you should check what you downloaded:
   - I can only vouch for the files you pasted. If the zip had anything else in it, I haven't seen it.
   - Some files are hidden. On a Mac, open the folder in Finder and press **Cmd + Shift + .** to show them. You should see `.gemini` and `.gitignore`. **If you see a `.claude` folder already there, don't use the kit.** The guide says you'd create that yourself, so a pre-made one could be set up to run something.
2. **The install commands.** Each guide has you paste a command that downloads and runs software. The Claude one matches Anthropic's official command. The others look plausible, but I can't confirm all of them. **Copy the install command from the company's own website, not from the kit.** The kit itself tells you to do this.
3. **Some details may be out of date.** For example, the Gemini notes about free plans moving to another tool. I can't confirm those, so treat them as "check before trusting."
4. **Privacy.** Everything you tell it is saved as plain text on your computer and sent to whichever AI company you use. Don't put anything in it you wouldn't tell that company.
5. **You'll need the terminal** (the text window where you type commands). The guides walk you through it, but expect some fiddling.

## Would I use it?

Yes, with these changes:
- Get the install command from the official site.
- **Skip the "optional nudge"** step (the `hooks` part) for now. It's harmless, but it makes the AI do an extra round after every reply, which uses up more of your plan.
- When the AI asks permission to edit a file or run something, actually read the request. Don't switch on any "allow everything" mode.
- Every so often, open `USER.md` and `MEMORY.md` to see what it has saved about you.

VERDICT: use it with changes
