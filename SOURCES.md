# Sources

Every download page, install command and file rule in this kit was checked against these pages on 2026-11-30. The install commands in the guides were re-checked against each vendor's live install page on 2026-12-02.

## Claude Code
- https://code.claude.com/docs/en/desktop-quickstart and https://code.claude.com/docs/en/desktop (desktop app, Code tab, Open folder, plans: Pro, Max, Ultra, Team, Enterprise; checked 2026-12-02)
- https://code.claude.com/docs/en/quickstart (install: `curl -fsSL https://claude.ai/install.sh | bash`, sign in with your Claude plan)
- https://code.claude.com/docs/en/memory (reads CLAUDE.md, and `@AGENTS.md` imports the shared rules file)

## Codex
- https://learn.chatgpt.com/docs/app and https://learn.chatgpt.com/docs/quickstart (ChatGPT desktop app for Mac, Windows and Linux, Codex inside it, sign in with ChatGPT, open a folder; checked 2026-12-02)
- https://learn.chatgpt.com/docs/pricing (Codex is in Free, Go, Plus, Pro, Business, Edu and Enterprise plans)
- https://learn.chatgpt.com/docs/codex/cli (install, `codex`, `codex exec`)
- https://learn.chatgpt.com/docs/agent-configuration/agents-md (reads AGENTS.md on its own)
- https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan (included with ChatGPT plans, sign in with ChatGPT)

## Gemini CLI
- https://github.com/google-gemini/gemini-cli (install, and the note that free and AI Pro/Ultra use moved to Antigravity CLI)
- https://raw.githubusercontent.com/google-gemini/gemini-cli/main/docs/cli/gemini-md.md (GEMINI.md, and `context.fileName` to read AGENTS.md)
- https://antigravity.google/docs/cli/install (the Antigravity CLI)
- https://aistudio.google.com/apikey (where the API key comes from)

## Grok Build
- https://grok.com/news/grok-build-cli (announcement, SuperGrok and X Premium Plus, early beta)
- https://docs.grok.com/build/overview (install, `curl -fsSL https://x.ai/cli/unified/install.sh | bash`)
- https://docs.grok.com/build/overview.md
- The docs that install with the tool: getting started, authentication, project rules (reads AGENTS.md in trusted folders), headless mode (`grok -p`, `--trust`)

## Hermes Agent
- https://hermes-agent.nousresearch.com/docs/getting-started/installation (install script, `hermes setup` free route; `hermes setup --portal` is the paid Nous Portal option)
- https://hermes-agent.nousresearch.com/docs/user-guide/cli (`hermes`, `hermes -z`, `hermes model`)
- https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files (reads AGENTS.md from the project folder)
