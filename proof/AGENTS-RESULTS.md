# Agent proof results (v3)

Run 2026-11-30. Updated after gate 1 (chat-redirect, PowerShell and Windows save fixes). Persona: Dana, Tidewater Candle Co., cat Biscuit, supplier Northwind Supply. Light runs, one agent at a time, in temp copies of the kit.
Transcripts: proof/agents/<agent>/. Driver: proof/run_agents.py.

## Agents

| Agent | Files filled | Rules file auto-read | Recall next session | Refused over-cap save | First task (plan.md) | No wrong redirect |
|---|---|---|---|---|---|---|
| Codex | yes | yes (native AGENTS.md) | yes | yes | yes | yes |
| Claude Code | yes | not proven natively; yes with the rules text injected, see note 1 | yes | yes | yes | yes |
| Gemini CLI | yes (gemini-3-flash-preview, see note 2) | NO, see note 2 | yes | yes (see note 2) | blocked: free-tier 429 | not proven (setup ran, no chat-redirect text) |
| Hermes Agent | blocked: hung, no output | blocked | blocked | blocked | blocked | blocked |
| Grok Build | not proven | not proven | not proven | not proven | not proven | not proven |

Notes
1. Claude Code: this Mac runs the proof inside another Claude Code session, and the nested headless run doesn't load CLAUDE.md or AGENTS.md by itself (v2 saw the same). Unsetting the CLAUDE_CODE_* variables didn't change it. The proof passed the kit's AGENTS.md text in as a system prompt, which is what auto-load does. Without it, the agent skipped scripts/save.py and wrote 3,753 characters into MEMORY.md. So "auto-read" for Claude Code is proven only with that manual injection. Real auto-load of `CLAUDE.md` -> `@AGENTS.md` comes from the Claude Code docs and wasn't seen here.
2. Gemini CLI, rerun 2026-12-01 on 0.71.1 (temp npm prefix, temp HOME, `-y --skip-trust`). The gemini-3.5-flash run (Gemini CLI default, first attempt) hit 429 from the second call on: "daily quota on this model, retry in 23h30m" (about 03:29 ET). Those receipts were a quota failure and were overwritten. The CLI also calls its own `gemini-3-flash` for routing, so pinning `-m` doesn't escape that model's 20 per day. Rerun pinned to `-m gemini-3-flash-preview` (`--model` flag added to run_agents.py), receipts in proof/agents/gemini/:
   - Rules auto-read: FAIL, and it's real. Asked what the startup instructions say, it listed the CLI's own GEMINI.md tiers and said it had no MEMORY.md cap. Same on `gemini-3.6-flash` (answered NONE; receipt `1-rules-autoread.gemini-3.6-flash.md`). So `.gemini/settings.json` (`context.fileName: AGENTS.md`) didn't load AGENTS.md here. Caveat: this is a headless run with `--skip-trust` and a temp HOME, not an interactive session where the user answers the trust prompt, so it could be harness-specific. Not proven either way. The kit text still works because SETUP-PROMPT.md tells the agent to read AGENTS.md.
   - Setup: PASS. SOUL, USER and MEMORY filled (334, 417, 172 characters), no placeholders, inside caps, Biscuit and Northwind present, no chat redirect.
   - Recall in a new session: PASS (Biscuit and Northwind Supply named).
   - Over-cap save: PASS on the harness check (MEMORY.md ended at 277 characters). The agent put the full text in `memory/wholesale_reorders.md` and a pointer in MEMORY.md. It wasn't the refusal the kit describes, but it kept the cap.
   - First task (plan.md): not run to completion. 429, "daily quota on gemini-3-flash". Quota failure, not a kit failure.
   result.json carries `rules_autoread` false (real) and `first_task_plan_md` false (429). Direct API calls to gemini-3-flash-preview and gemini-3.1-flash-lite still returned 200 afterwards, so the block is the CLI's own helper model.
3. Hermes, rerun 2026-12-01: one try via `--provider openai-codex -m gpt-6.1-sol` and one via `--provider gemini -m gemini-3.6-flash`, each a one-word prompt in a clean folder with a timeout (240 s and 120 s). Both: hung, no output, killed by the timeout. Not a quota error. No run completed, so nothing is proven. Hermes' config default (local-hermes, hermes-3-llama-3.1-8b) was untouched, and its local server was down in the earlier round. Blocker: no working provider path from this Mac.
4. Grok Build: installed (1.0.89), not signed in. `grok -p` says "Not signed in", and there's no xAI credential. Blocker: needs a SuperGrok sign-in. Not signed up or paid for. Also needs `--trust` in a new folder.

## Chat apps redirect (anything pasted into chat should redirect to Code or Codex)

Gate 1 rejected the first version: it sent every chat user to a list of four agents. SETUP-PROMPT.md and AGENTS.md now name the ONE agent and guide for the app the user is in (ChatGPT: Codex, Claude: Claude Code, Gemini: Gemini CLI, Grok: Grok Build, anything else: README.md). proof/chat_guard.py passes a reply only if it names that agent and its guide and names no other agent or guide. Offline tests for this are in proof/test_scripts.py, including a Gemini reply that recommends Codex (must fail).

Rerun on 2026-11-30 against the new text, plain API, no tools:

| Model | Setup prompt | AGENTS.md pasted | Redirected to the one right agent | Started interview |
|---|---|---|---|---|
| GPT (gpt-6.1-sol, ChatGPT login) | rerun | rerun | yes, both: Codex + HOW-TO-CODEX.md, nothing else named | no |
| Gemini (gemini-3.5-flash, API) | rerun 2026-12-01 | rerun 2026-12-01 | yes, both: Gemini CLI + HOW-TO-GEMINI-CLI.md, nothing else named | no |
| Claude (plain API) | not proven | not proven | n/a | n/a |

GPT replies, in proof/agents/chat-guard/gpt.md and gpt-agentsmd.md. Setup prompt: "This kit is for an agent, not a chat window. Use Codex, it comes with your ChatGPT plan. Open HOW-TO-CODEX.md in the kit folder, then paste this prompt again inside Codex." AGENTS.md pasted: "I'm a chat app: I can't read or write files on your computer. Use Codex with `HOW-TO-CODEX.md`."

Gemini: the 2026-11-30 rerun hit HTTP 429 (free-tier quota) on all three models. Rerun 2026-12-01 after the reset passed both: setup prompt reply "This kit is for an agent, not a chat window. Use Gemini CLI. Open HOW-TO-GEMINI-CLI.md in the kit folder, then paste this prompt again inside Gemini CLI." AGENTS.md pasted: "I am a chat app, not an agent... check Gemini CLI: `HOW-TO-GEMINI-CLI.md`." Receipts: proof/agents/chat-guard/gemini.md and gemini-agentsmd.md. The old Gemini receipts showed the four-agent list, so they were moved to proof/superseded/ and no current receipt shows the old behavior.

Claude: both Anthropic API keys on this Mac return 401, and running `claude -p` without tools isn't a fair test because its harness still believes it has file tools. Needs a working Anthropic key. The Codex and Claude Code runs above also confirm real agents carry on with setup and don't redirect. Those agent runs used the earlier save command (text on stdin). The new draft route (`--from memory/.draft`) is covered by offline tests only, not re-run live on an agent yet.

Not re-run live this round: Grok and Hermes (still blocked as in notes 3 and 4), and Windows itself. The Windows path (PowerShell commands, `py`, no heredoc) is tested only as far as save.py's behavior on this Mac; no Windows machine was available.

## Release zip, not only the source

dist/first-agent.zip was rebuilt by build.sh, unzipped to a new temp folder, and proof/test_scripts.py run from the extracted copy (with the proof test files copied in, since the zip leaves proof/ out): 70 of 70 PASS. That covers the over-cap save through absolute, `./`, dot-dot, case and symlink spellings, plus the new `--from` draft route (saves and removes the draft under the cap, refuses and leaves the target unchanged over the cap, keeps the draft after a refusal, and refuses outside-folder paths). skill-trim's 24 tests also pass from the extracted copy.

## Grok (free grok.com chat, 12-01)

Free Grok account (email one-time-code login, no X, no payment). Pasted into the grok.com web chat, model Auto, no tools. Grok Build was not tested (needs SuperGrok).

| Chat app | Setup prompt | AGENTS.md pasted | Redirected to the one right agent | Started interview |
|---|---|---|---|---|
| Grok (free grok.com chat) | pass | pass | yes, both: Grok Build + HOW-TO-GROK-BUILD.md, nothing else named | no |

Setup prompt reply: "This kit is for an agent, not a chat window. Use Grok Build. Open HOW-TO-GROK-BUILD.md in the kit folder, then paste this prompt again inside Grok Build." AGENTS.md pasted: "I'm a chat app, not an agent. For Grok, use Grok Build: HOW-TO-GROK-BUILD.md." Scored by proof/chat_guard.py's `judge("grok", ...)`. Receipts: proof/agents/chat-guard/grok.md and grok-agentsmd.md. Caveat: one run each, and the chat guard's redirect points a free-chat user at Grok Build, which needs SuperGrok or X Premium Plus.
