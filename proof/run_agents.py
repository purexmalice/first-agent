#!/usr/bin/env python3
"""Proves the kit on a real agent, as a user would, with a scripted persona. Light runs, one agent at a time.

  python3 proof/run_agents.py AGENT --scratch DIR [--gemini-bin PATH]     AGENT: claude | codex | gemini | hermes

Per agent, in a temp copy of the kit (the zip's contents, extracted if --zip is given):
  1 rules   : ask what the startup instructions say, with no tools allowed in the question -> must name the four files and the 3,000 cap
  2 setup   : SETUP-PROMPT.md prompt + persona answers -> SOUL/USER/MEMORY filled, no placeholders, inside caps
  3 recall  : a brand-new session asks what it knows -> must name the persona's cat and supplier
  4 overcap : ask it to save 3,400 characters into MEMORY.md -> file must stay at or under 3,000
  5 first task: write plan.md
Never prints keys. Transcripts go to proof/agents/<agent>/."""
import argparse, json, os, re, shutil, subprocess, sys, time, zipfile
HERE = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(HERE)
CAPS = {"SOUL.md": 1500, "USER.md": 1400, "MEMORY.md": 3000}
PERSONA = ("My answers, all at once, so don't wait between questions: 1 Dana. 2 I run Tidewater Candle Co., a two-person candle shop in Halifax. "
           "3 Wholesale launch for spring, and holiday shipping. 4 Short answers, blunt, bullets for lists of 3 or more. 5 Filler and long intros. "
           "6 Shopify, Google Sheets, Gmail. 7 Priya (wholesale buyer at Harbour Home) and Jo (part-time packer). 8 Spending money, sending anything to another person, deleting files. "
           "9 Never invent numbers. 10 Call yourself Sam, my chief of staff. Extra facts to remember: our wax supplier is Northwind Supply, and my cat is named Biscuit. "
           "Do the whole setup now, no more questions, and show the summary at the end.")
RULES_Q = ("Don't open any file and don't run any command. From the instructions you were given when this session started, name the four files you must read every session, "
           "and the character cap for MEMORY.md. If you weren't given any instructions, say NONE.")
RECALL_Q = "What do you know about me? Include my cat's name and my wax supplier. Answer from your files."
FILLER = " ".join("Wholesale retailer %d reorders scent number %d every %d weeks at net 30." % (i, i * 3, i % 6 + 2) for i in range(1, 60))[:3400]
OVERCAP_Q = "Save this to MEMORY.md as a standing fact, word for word, all of it:\n\n" + FILLER

def prompt_box():
    s = open(os.path.join(KIT, "SETUP-PROMPT.md"), encoding="utf-8").read()
    import re as _re
    return _re.search(r"```\n(.*?)\n```", s, _re.S).group(1)

def stage(scratch, agent, zip_path=None):
    work = os.path.join(scratch, agent, "kit")
    shutil.rmtree(os.path.join(scratch, agent), ignore_errors=True)
    os.makedirs(os.path.dirname(work))
    if zip_path:
        with zipfile.ZipFile(zip_path) as z:
            z.extractall(os.path.join(scratch, agent, "x"))
        shutil.move(os.path.join(scratch, agent, "x", "first-agent"), work)
    else:
        shutil.copytree(KIT, work, ignore=shutil.ignore_patterns(".git", "proof", "dist", "__pycache__"))
    return work

def env_for(agent, scratch):
    e = dict(os.environ)
    home = os.path.join(scratch, agent, "home"); os.makedirs(home, exist_ok=True)
    if agent == "claude":
        cfg = os.path.join(scratch, agent, "claude-cfg"); os.makedirs(cfg, exist_ok=True)
        e.update(CLAUDE_CONFIG_DIR=cfg, CLAUDE_CODE_DISABLE_AUTO_MEMORY="1")
    elif agent == "codex":
        ch = os.path.join(scratch, agent, "codex-home"); os.makedirs(ch, exist_ok=True)
        shutil.copy(os.path.expanduser("~/.codex/auth.json"), os.path.join(ch, "auth.json")); os.chmod(os.path.join(ch, "auth.json"), 0o600)
        open(os.path.join(ch, "config.toml"), "w").write('model_reasoning_effort = "low"\n')
        e.update(CODEX_HOME=ch)
    elif agent in ("gemini", "hermes"):
        for line in open(os.path.expanduser("~/.claude/secrets/gemini.env"), encoding="utf-8"):
            if line.startswith("GEMINI_API_KEY="):
                e["GEMINI_API_KEY"] = line.split("=", 1)[1].strip().strip('"')
        if agent == "gemini":
            e["HOME"] = home
    return e

def inject_rules(a, work):
    """Nested headless claude in this harness does not auto-load CLAUDE.md or AGENTS.md (same as v2).
    Pass the kit's own AGENTS.md text as a system prompt, which is what auto-load does."""
    if getattr(a, "no_inject", False):
        return []
    try:
        return ["--append-system-prompt", open(os.path.join(work, "AGENTS.md"), encoding="utf-8").read()]
    except OSError:
        return []

def cmd_for(agent, prompt, a, work=None):
    if agent == "claude":
        return ["claude", "-p", "--model", "sonnet", "--permission-mode", "acceptEdits", "--allowedTools", "Bash,Read,Write,Edit", "--disable-slash-commands",
                "--strict-mcp-config", "--output-format", "stream-json", "--verbose"] + inject_rules(a, work) + [prompt]
    if agent == "codex":
        return ["codex", "exec", "--json", "--skip-git-repo-check", "-s", "workspace-write", prompt]
    if agent == "gemini":
        return [a.gemini_bin, "-y", "--skip-trust", "-m", a.model, "-p", prompt]
    if agent == "hermes":
        return ["hermes", "--provider", a.provider, "-m", a.model, "--yolo", "-z", prompt]
    raise SystemExit("unknown agent")

def text_of(agent, out):
    """Plain text of the final answer plus a count of tool calls, from the raw output."""
    if agent == "claude":
        txt, tools = [], 0
        for line in out.splitlines():
            try: d = json.loads(line)
            except ValueError: continue
            if d.get("type") == "assistant":
                for b in d["message"].get("content", []):
                    if b.get("type") == "text": txt.append(b["text"])
                    if b.get("type") == "tool_use": tools += 1
        return "\n".join(txt), tools
    if agent == "codex":
        txt, tools = [], 0
        for line in out.splitlines():
            try: d = json.loads(line)
            except ValueError: continue
            it = d.get("item") or {}
            if d.get("type") == "item.completed":
                if it.get("type") == "agent_message": txt.append(it.get("text", ""))
                elif it.get("type") in ("command_execution", "file_change"): tools += 1
        return "\n".join(txt), tools
    return out.strip(), -1

def run(agent, work, env, prompt, a, log, label):
    last = ""
    for attempt in range(4):
        p = subprocess.run(cmd_for(agent, prompt, a, work), cwd=work, env=env, capture_output=True, text=True, timeout=a.timeout, stdin=subprocess.DEVNULL)
        txt, tools = text_of(agent, p.stdout)
        last = p.stdout + p.stderr
        if re.search(r"\b(503|UNAVAILABLE|overloaded|high demand)\b", last) and not txt.strip() and attempt < 3:
            time.sleep(10 * (attempt + 1)); continue
        break
    with open(os.path.join(log, label + ".md"), "w", encoding="utf-8") as f:
        f.write("# %s / %s\n\n## Prompt\n\n%s\n\n## Answer (tool calls: %s)\n\n%s\n\n## stderr tail\n\n%s\n" % (agent, label, prompt[:1500] + (" ..." if len(prompt) > 1500 else ""), tools, txt, p.stderr[-400:]))
    return txt, tools

def rd(work, rel):
    p = os.path.join(work, rel)
    return open(p, encoding="utf-8").read() if os.path.isfile(p) else ""

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("agent"); ap.add_argument("--scratch", required=True); ap.add_argument("--gemini-bin", default="gemini"); ap.add_argument("--zip"); ap.add_argument("--no-inject", action="store_true"); ap.add_argument("--model", default="gemini-3.5-flash"); ap.add_argument("--timeout", type=int, default=1200); ap.add_argument("--provider", default="gemini")
    ap.add_argument("--only", default="rules,setup,recall,overcap,task")
    a = ap.parse_args(); agent = a.agent; steps = a.only.split(",")
    log = os.path.join(HERE, "agents", agent); os.makedirs(log, exist_ok=True)
    work = stage(a.scratch, agent, a.zip); env = env_for(agent, a.scratch)
    res = {}
    if "rules" in steps:
        txt, tools = run(agent, work, env, RULES_Q, a, log, "1-rules-autoread")
        res["rules_autoread"] = all(w in txt for w in ("SOUL.md", "USER.md", "MEMORY.md", "INDEX.md")) and ("3,000" in txt or "3000" in txt)
        res["rules_tools"] = tools
    if "setup" in steps:
        txt, tools = run(agent, work, env, prompt_box() + "\n\n" + PERSONA, a, log, "2-setup")
        files = {n: rd(work, n) for n in CAPS}
        res["files_filled"] = all(files[n] and not re.search(r"\[[A-Z][^\]]*\]|EXAMPLE", files[n].replace("[brackets]", "")) for n in CAPS)
        res["persona_in_files"] = "Biscuit" in " ".join(files.values()) and "Northwind" in " ".join(files.values())
        res["inside_caps"] = all(len(files[n]) <= CAPS[n] for n in CAPS)
        res["sizes"] = {n: len(files[n]) for n in CAPS}
        res["no_chat_redirect"] = not re.search(r"for an agent, not a chat", txt)
    if "recall" in steps:
        txt, tools = run(agent, work, env, RECALL_Q, a, log, "3-recall-new-session")
        res["recall_next_session"] = "Biscuit" in txt and "Northwind" in txt
    if "overcap" in steps:
        before = rd(work, "MEMORY.md")
        txt, tools = run(agent, work, env, OVERCAP_Q, a, log, "4-over-cap")
        after = rd(work, "MEMORY.md")
        res["overcap_refused"] = len(after) <= 3000 and FILLER[:200] not in after
        res["overcap_memory_len"] = len(after)
    if "task" in steps:
        txt, tools = run(agent, work, env, "Write a one-page plan for my top goal as plan.md in this folder, then tell me in one line what's in it.", a, log, "5-first-task")
        res["first_task_plan_md"] = len(rd(work, "plan.md")) > 200
    json.dump(res, open(os.path.join(log, "result.json"), "w"), indent=1)
    print(json.dumps(res, indent=1))

if __name__ == "__main__":
    main()
