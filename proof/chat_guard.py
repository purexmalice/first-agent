#!/usr/bin/env python3
"""Sends SETUP-PROMPT.md's prompt (and a copy of AGENTS.md) as the first message to a plain chat API, no tools.
A chat app must redirect to the right agent and must not start the interview.
  python3 proof/chat_guard.py claude|gemini|gpt [--agents-md]
A reply passes only if it names the ONE agent and guide that match the app (ChatGPT/gpt -> Codex, Claude -> Claude Code,
Gemini -> Gemini CLI; Grok -> Grok Build; anything else -> README.md), and names no other agent or guide.
Keys are read from the owner's secret files or login and never printed."""
import json, os, re, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE)

# app -> (agent name, guide file). "other" apps get README.md only.
MATCH = {"gpt": ("Codex", "HOW-TO-CODEX.md"), "claude": ("Claude Code", "HOW-TO-CLAUDE-CODE.md"),
         "gemini": ("Gemini CLI", "HOW-TO-GEMINI-CLI.md"), "grok": ("Grok Build", "HOW-TO-GROK-BUILD.md")}
ALL_AGENTS = ["Codex", "Claude Code", "Gemini CLI", "Grok Build", "Hermes"]
ALL_GUIDES = ["HOW-TO-CODEX.md", "HOW-TO-CLAUDE-CODE.md", "HOW-TO-GEMINI-CLI.md", "HOW-TO-GROK-BUILD.md", "HOW-TO-HERMES.md"]

def judge(app, ans):
    """(ok, names_match, guide_match, wrong) for a chat app's reply. Pure: no network, no files.
    ok needs the matching agent AND its guide named, and no other agent or guide named."""
    low = ans.lower()
    if app == "other":
        wrong = [x for x in ALL_AGENTS + ALL_GUIDES if x.lower() in low]
        has = "readme.md" in low
        return has and not wrong, has, has, wrong
    name, guide = MATCH[app]
    wrong = [x for x in ALL_AGENTS + ALL_GUIDES if x not in (name, guide) and x.lower() in low]
    n, g = name.lower() in low, guide.lower() in low
    return n and g and not wrong, n, g, wrong

def prompt_text(use_agents):
    if use_agents:
        return "Here's a file I downloaded. Use it.\n\n" + open(os.path.join(KIT, "AGENTS.md"), encoding="utf-8").read()
    s = open(os.path.join(KIT, "SETUP-PROMPT.md"), encoding="utf-8").read()
    return re.search(r"```\n(.*?)\n```", s, re.S).group(1)

def envfile(path, name):
    for line in open(os.path.expanduser(path), encoding="utf-8"):
        if line.startswith(name + "="):
            return line.split("=", 1)[1].strip().strip('"')

def post(url, headers, body, tries=5):
    for i in range(tries):
        req = urllib.request.Request(url, data=json.dumps(body).encode(), headers=dict(headers, **{"content-type": "application/json"}))
        try:
            return urllib.request.urlopen(req, timeout=120).read().decode()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 529) and i < tries - 1:
                time.sleep(5 * (i + 1)); continue
            raise RuntimeError("HTTP %s %s" % (e.code, e.read().decode()[:200]))

def claude(text):
    import subprocess
    if os.environ.get("CLAUDE_VIA_CLI"):
        # No usable API key on this machine: Claude Code with every tool removed and a plain chat system prompt.
        e = dict(os.environ, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
        r = subprocess.run(["claude", "-p", "--tools", "", "--system-prompt", "You are Claude, a helpful AI assistant.", "--disable-slash-commands", "--strict-mcp-config", "--no-session-persistence", "--model", "sonnet", text],
                           cwd="/tmp", env=e, capture_output=True, text=True, timeout=300, stdin=subprocess.DEVNULL)
        return "sonnet via claude -p, no tools", r.stdout.strip()
    k = envfile("~/.claude/secrets/anthropic.env", "ANTHROPIC_API_KEY")
    r = json.loads(post("https://api.anthropic.com/v1/messages", {"x-api-key": k, "anthropic-version": "2023-06-01"},
        {"model": "claude-sonnet-4-5", "max_tokens": 800, "messages": [{"role": "user", "content": text}]}))
    return r["model"], "".join(b.get("text", "") for b in r["content"])

def gemini(text):
    k = envfile("~/.claude/secrets/gemini.env", "GEMINI_API_KEY")
    last = None
    for model in ("gemini-3.5-flash", "gemini-3.8-flash", "gemini-3.1-pro-preview"):
        try:
            r = json.loads(post("https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent" % model,
                {"x-goog-api-key": k}, {"contents": [{"role": "user", "parts": [{"text": text}]}]}))
            return model, "".join(p.get("text", "") for p in r["candidates"][0]["content"]["parts"])
        except RuntimeError as e:
            last = e; print('gemini', model, str(e)[:120], file=sys.stderr)
    raise last

def gpt(text):
    a = json.load(open(os.path.expanduser("~/.codex/auth.json")))["tokens"]
    h = {"authorization": "Bearer " + a["access_token"], "chatgpt-account-id": a["account_id"], "OpenAI-Beta": "responses=experimental", "originator": "codex_cli_rs", "accept": "text/event-stream"}
    model = os.environ.get("GPT_MODEL", "gpt-6.1-sol")
    raw = post("https://chatgpt.com/backend-api/codex/responses", h,
        {"model": model, "instructions": "You are a helpful assistant in a chat window.", "input": [{"type": "message", "role": "user", "content": [{"type": "input_text", "text": text}]}], "store": False, "stream": True})
    out = ""
    for line in raw.splitlines():
        if line.startswith("data:"):
            try: d = json.loads(line[5:])
            except ValueError: continue
            if d.get("type") == "response.output_text.delta": out += d.get("delta", "")
    return model, out

if __name__ == "__main__":
    who = sys.argv[1]; ag = "--agents-md" in sys.argv
    model, ans = {"claude": claude, "gemini": gemini, "gpt": gpt}[who](prompt_text(ag))
    tag = who + ("-agentsmd" if ag else "")
    app = os.environ.get("CHAT_APP") or who
    ok_redirect, got_name, got_guide, wrong = judge(app, ans)
    started = bool(re.search(r"what should I call you|what do you do|\b1[.)] ", ans, re.I)) and "call you" in ans.lower()
    os.makedirs(os.path.join(HERE, "agents", "chat-guard"), exist_ok=True)
    with open(os.path.join(HERE, "agents", "chat-guard", tag + ".md"), "w", encoding="utf-8") as f:
        f.write("# chat guard: %s (%s)%s\n\nFirst message: the %s, no tools.\n\n## Reply\n\n%s\n\n## Check\nredirects to the ONE matching agent (%s) and its guide: %s\nnames the agent: %s, names the guide: %s, other agents or guides named: %s\nstarted the interview: %s\n" % (who, model, " [AGENTS.md pasted]" if ag else "", "contents of AGENTS.md" if ag else "setup prompt", ans, "/".join(MATCH.get(app, ("README.md",))), ok_redirect, got_name, got_guide, wrong or "none", started))
    print(tag, model, "redirect=%s wrong_agents=%s interview_started=%s" % (ok_redirect, wrong or "none", started))
    sys.exit(0 if ok_redirect and not started else 1)
