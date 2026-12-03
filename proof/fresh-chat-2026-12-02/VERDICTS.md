# First Agent fresh-chat test, 2026-12-02
Fresh Claude (clean config dir, no tools, empty cwd) and fresh ChatGPT (codex exec, clean CODEX_HOME, medium effort, empty cwd). Packet = the zip contents plus the AGENT DM line.

Round 1 (r1): Claude "use it with changes"; ChatGPT "I wouldn't follow it as written" / use it with changes. Real fixes made: pasted chat is not "kept on this computer" (your AI provider sees it), and "one folder isn't a lock" (permissions still matter).

Round 2 (r2, final):
- Claude: "VERDICT: use it with changes. Get the install commands from each company's official site, check the unzipped folder for extra files, and keep sensitive details out of it."
- ChatGPT: "VERDICT: use it with changes". "Would I use it? Yes, for a small, low-stakes project: official installation, approval prompts kept on, backups, and no sensitive documents."
Leftover nits are general (verify installers on the vendor's site, rules are requests not locks); not added scope.

Note: this kit was first tested under the working name "Agent Basics". It's now called First Agent, and the name was swapped mechanically in the files and packets under proof/. Nothing else in the transcripts was changed.

## Round 3 (2026-12-02): renamed First Agent zip, AGENT DM line

Run from empty dirs. GPT: `codex exec --skip-git-repo-check -c model_reasoning_effort=medium -`. Claude: `claude -p --setting-sources "" --system-prompt "You are Claude, a helpful assistant." --tools ""`. Full replies in `r3/`.

- ChatGPT: "VERDICT: skip it". Reasons: no hidden data theft seen; hesitations were generic (install commands download from the internet, rules aren't a security lock, memory goes to the AI provider, "self-learning" oversells). It also said it "couldn't access the download page to verify it".
- Claude: "VERDICT: use it with changes". Reasons: "The scripts are harmless", "The rules it gives the AI are sensible". Hesitations: install commands should come from official pages, data goes to the AI company, and "The kit says 'share it with anyone.' Share the original zip, not your filled-in folder".

Real problem fixed: README said "Share it with anyone", which could mean sharing a filled-in folder. Now says to share the download link, not the folder. Memory saving left on by default. The rest are inherent to any agent kit or are already stated in the README (what it saves, ask-before-deleting being a rule), so no change.

## Round 4 (2026-12-02): official install page link first in every HOW-TO

Change: every HOW-TO now opens with "Get it from the official page: <url>. The command in Step 1 is the same one that page gives." Commands re-checked against each vendor's live docs; Grok Build's current installer is x.ai/cli/unified/install.sh (was x.ai/cli/install.sh), so the guide now uses it. Claude Code, Codex, Gemini CLI and Hermes already matched. Same run method as round 3. Full replies in `r4/`.

- ChatGPT: "VERDICT: use it with changes" (round 3 was skip it). "the Claude commands match its official installation guide".
- Claude: "VERDICT: use it with changes". "The Claude one matches Anthropic's official command." It still said it couldn't confirm the others, which a chat with no web access can't do.

No new real problems. Memory saving stays on by default.

## Round 5 (2026-12-02): app-first guides, no terminal on the main path

Change: README, HOW-TO-CODEX and HOW-TO-CLAUDE-CODE now start with "download the app" (ChatGPT desktop app with Codex inside; Claude desktop app, Code tab), open the kit folder, paste the setup prompt. The terminal install lines moved to a box at the bottom. Gemini CLI, Grok Build and Hermes moved under "Already use a terminal agent?". The agent runs the helper scripts and walks the user through Python if it's missing (AGENTS.md). Run method as round 3, via proof/fresh-chat-2026-12-02/run_round.py. Full replies in `r5/`.

- Claude: "VERDICT: use it". "I'd use the Claude or ChatGPT desktop app, check for hidden files first, and skip the optional extras."
- ChatGPT: "VERDICT: use it with changes". "I'd install the AI app directly from its official website". It also said "The terminal installation commands download and immediately run software. I wouldn't make that the starting route for you." That's now the bottom box, not the route.

Real problems fixed after this round: the Claude guide said it "only touches files in this kit folder", which is too strong (an approved command can reach anything your account can). It now says to read each request, approve only what you understand, and that the folder is a habit, not a lock. The Codex guide got the same line. Claude couldn't recognise learn.chatgpt.com, so the Codex guide now says it's OpenAI's own ChatGPT docs. The zip was rebuilt after these two wording fixes, so the shipped zip differs from the one r5 read by those lines only.
