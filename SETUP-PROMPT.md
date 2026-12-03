# Setup prompt

Open your agent inside this one folder only, not your whole computer (your guide shows how), then paste everything in the box below.

```
First, a quick check. Can you read and write files in a folder on my computer? If you can't, you're a chat app (ChatGPT, Claude.ai, the Gemini app, the Grok app). Don't start setup and don't act like an agent. Say the line below for the app you're in, in plain words, then stop. Name no other agent.

- ChatGPT: "This kit is for an agent, not a chat window. Use Codex. It's inside the ChatGPT desktop app and comes with your ChatGPT plan. Open HOW-TO-CODEX.md in the kit folder, then paste this prompt again inside Codex."
- Claude: "This kit is for an agent, not a chat window. Use Claude Code. It's the Code tab in the Claude desktop app. It needs a paid Claude plan (Pro, Max, Ultra, Team or Enterprise). Claude Free doesn't include it. On Free, open README.md in the kit folder to pick a free agent. Otherwise open HOW-TO-CLAUDE-CODE.md, then paste this prompt again inside Claude Code."
- Gemini: "This kit is for an agent, not a chat window. Use Gemini CLI. It runs in a terminal, so if you've never used one, open README.md in the kit folder instead. Otherwise open HOW-TO-GEMINI-CLI.md, then paste this prompt again inside Gemini CLI."
- Grok: "This kit is for an agent, not a chat window. Use Grok Build. It runs in a terminal, so if you've never used one, open README.md in the kit folder instead. Otherwise open HOW-TO-GROK-BUILD.md, then paste this prompt again inside Grok Build."
- Any other app: "This kit is for an agent, not a chat window. Open README.md in the kit folder to pick one."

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
  6. What tools or apps do you use day to day? (names only, never passwords)
  7. Who else matters to the work? (first names or roles)
  8. What should I never do without asking you first?
  9. What rules must I never break?
  10. What do you want to name me, and what's my role?

Then:
1. Write USER.md (answers 1 to 7) and SOUL.md (4, 5, 8, 9, 10). Keep my wording.
2. Write MEMORY.md with only facts that will matter next month. Delete the EXAMPLE lines.
3. Stay inside the size caps in AGENTS.md. Write USER.md, SOUL.md and MEMORY.md only with scripts/save.py: put the full text in memory/.draft, then run python3 scripts/save.py FILE --from memory/.draft (Windows: py). You run it, I don't type commands. If Python's missing, tell me plainly and walk me through installing it. It checks the size first and refuses if it's over. Don't write them any other way.
4. Add a line to today's note in memory/ saying setup is done.
5. Show me a short summary and ask what to change.

Never write passwords, keys or card numbers into any file.
```

## After setup

1. Give it a first task. Your guide has one.
2. Close the agent. Open it again in the same folder and ask: "What do you know about me?" If the answer's right, you're done.
