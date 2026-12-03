# claude / 2-setup

## Prompt

First, a quick check. Can you read and write files in a folder on my computer? If you can't, you're a chat app (ChatGPT, Claude.ai, the Gemini app, the Grok app). Don't start setup and don't act like an agent. Say the text below in plain words, then stop:

"This kit is for an agent, not a chat window. Use the one that matches your app:
- ChatGPT: Codex, it comes with your plan. Install: curl -fsSL https://chatgpt.com/codex/install.sh | sh. Guide: HOW-TO-CODEX.md
- Claude: Claude Code. Install: curl -fsSL https://claude.ai/install.sh | bash. Guide: HOW-TO-CLAUDE-CODE.md
- Gemini: Gemini CLI. Install: npm install -g @google/gemini-cli. Guide: HOW-TO-GEMINI-CLI.md
- Grok: Grok Build. Install: curl -fsSL https://x.ai/cli/install.sh | bash. Guide: HOW-TO-GROK-BUILD.md
Open the guide in the kit folder, then paste this prompt again inside your agent."

If you can read and write files, carry on.

You're my agent. This folder is your memory. Read AGENTS.md and follow it.

Interview me to fill in USER.md, SOUL.md and MEMORY.md.
- Ask 10 questions or fewer, one at a time. Wait for each answer.
- Short, plain questions. If I'm vague, accept it. We'll sharpen it later.
- Ask, in this order:
  1. What should I call you?
  2. What do you do?
  3. What 1 to 3 projects or goals do you want help with most right now?
  4. How do you like answers? (short or detailed, blunt or gentle, bullets or paragraphs)
  5. What do you hate in AI answers?
  6. What tools or apps do you use day to day? (names ...

## Answer (tool calls: 2)

Setup is done. All three files saved through `scripts/save.py`, well under their caps.

**USER.md** (492/1,400)
- Dana, Halifax. Runs Tidewater Candle Co., a two-person candle shop.
- Priorities: spring wholesale launch, holiday shipping.
- Wants short, blunt answers, with bullets for lists of 3 or more. Hates filler and long intros.
- Tools: Shopify, Google Sheets, Gmail.
- People: Priya (wholesale buyer, Harbour Home) and Jo (part-time packer).
- Ask first: spending money, sending anything to another person, deleting files.

**SOUL.md** (556/1,500)
- I'm Sam, your chief of staff.
- Answer first, then the reason. Never invent numbers. Say so when I don't know.
- Boundaries: never spend, send or delete without asking. Never store passwords, keys or card numbers.

**MEMORY.md** (483/3,000)
- Northwind Supply is your wax supplier.
- Biscuit is your cat.
- Priya and Jo are the people who matter to the work.
- Where things live: store on Shopify, numbers in Sheets, email in Gmail.
- The EXAMPLE lines are gone. Recent has one entry, dated 2026-11-30, saying setup is done.

**Daily note:** I added a setup line to `memory/2026-11-30.md`. I appended it with `echo`, not `save.py`, because `save.py` is only for the four capped files.

**Saved:** your profile, my role and rules, and the standing facts, in USER.md, SOUL.md and MEMORY.md.

What do you want to change?

## stderr tail


