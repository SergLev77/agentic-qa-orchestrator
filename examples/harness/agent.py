#!/usr/bin/env python3
"""
Minimal, dependency-free agent harness for the Agentic QA Orchestrator.

Runs the SAME Markdown layer (AGENTS.md + agent/*.md + skills/**) on any
OpenAI-compatible LLM (DeepSeek, local proxies, Claude/GPT via compatible API)
without OpenCode. Tool names mirror OpenCode (`bash`, `read`, `write`, `edit`,
`webfetch`, `skill`, `task`) so the existing prompts work unchanged.

Quick start:
  export LLM_API_KEY=...            # DeepSeek or any OpenAI-compatible key
  export LLM_BASE_URL=https://api.deepseek.com
  export LLM_MODEL=deepseek-flash
  python agent.py --task "Build a coverage matrix for task TASK-1" --agent main

Only stdlib is used. Nothing is sent anywhere except your configured LLM endpoint.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MAX_TOOL_OUTPUT = 8000
SHELL_TIMEOUT = 180


def load_dotenv():
    """Load KEY=VALUE from repo .env or examples/harness/.env without overriding real env."""
    for p in (os.path.join(ROOT, ".env"), os.path.join(ROOT, "examples", "harness", ".env")):
        if not os.path.isfile(p):
            continue
        for line in open(p, encoding="utf-8", errors="replace"):
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


load_dotenv()


# ---------- markdown loading ----------
def parse_frontmatter(text):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end]
    body = text[end + 4:].lstrip("\n")
    meta = {}
    for line in raw.splitlines():
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, body


def read_md(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return parse_frontmatter(f.read())


def load_agents():
    agents = {}
    d = os.path.join(ROOT, "agent")
    if os.path.isdir(d):
        for fn in sorted(os.listdir(d)):
            if fn.endswith(".md"):
                meta, body = read_md(os.path.join(d, fn))
                name = fn[:-3]
                agents[name] = {"desc": meta.get("description", ""), "body": body}
    return agents


def load_skills():
    skills = {}
    d = os.path.join(ROOT, "skills")
    if os.path.isdir(d):
        for name in sorted(os.listdir(d)):
            sp = os.path.join(d, name, "SKILL.md")
            if os.path.isfile(sp):
                meta, body = read_md(sp)
                skills[name] = {"desc": meta.get("description", ""), "body": body}
    return skills


AGENTS = load_agents()
SKILLS = load_skills()


def build_system(agent_name):
    parts = []
    agents_md = os.path.join(ROOT, "AGENTS.md")
    if os.path.isfile(agents_md):
        parts.append(open(agents_md, encoding="utf-8", errors="replace").read())
    if agent_name and agent_name in AGENTS:
        parts.append(f"\n# Subagent role: {agent_name}\n{AGENTS[agent_name]['body']}")
    if SKILLS:
        listing = "\n".join(f"- {n}: {s['desc'][:160]}" for n, s in SKILLS.items())
        parts.append(
            "\n# Available skills (load by tool 'skill')\n"
            "Load a skill with `skill(name=...)` by its trigger; do not load them all at once.\n" + listing
        )
    parts.append(
        "\n# Tools\n"
        "`bash`, `read`, `write`, `edit`, `webfetch`, `skill`, `task`. "
        "MCP tools (browse, remote-mcp) are unavailable here: use bash/webfetch and direct HTTP calls. "
        "Take secrets only from environment variables, never print them."
    )
    return "\n\n".join(parts)


# ---------- tools ----------
def _trunc(s):
    s = s if isinstance(s, str) else str(s)
    if len(s) > MAX_TOOL_OUTPUT:
        return s[:MAX_TOOL_OUTPUT] + f"\n...[truncated {len(s)-MAX_TOOL_OUTPUT} chars]"
    return s


def tool_bash(command, **_):
    try:
        r = subprocess.run(command, shell=True, cwd=ROOT, capture_output=True,
                           text=True, timeout=SHELL_TIMEOUT,
                           encoding="utf-8", errors="replace")
        return _trunc(f"exit={r.returncode}\nstdout:\n{r.stdout}\nstderr:\n{r.stderr}")
    except subprocess.TimeoutExpired:
        return f"timeout after {SHELL_TIMEOUT}s"


def _safe_path(p):
    ap = os.path.abspath(os.path.join(ROOT, p))
    if not ap.startswith(ROOT):
        raise ValueError(f"path escapes project root: {p}")
    return ap


def tool_read(path, **_):
    try:
        with open(_safe_path(path), encoding="utf-8", errors="replace") as f:
            return _trunc(f.read())
    except Exception as e:
        return f"read error: {e}"


def tool_write(path, content="", **_):
    try:
        ap = _safe_path(path)
        os.makedirs(os.path.dirname(ap), exist_ok=True)
        with open(ap, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        return f"written {len(content)} chars to {path}"
    except Exception as e:
        return f"write error: {e}"


def tool_edit(path, old="", new="", **_):
    try:
        ap = _safe_path(path)
        with open(ap, encoding="utf-8", errors="replace") as f:
            t = f.read()
        if old not in t:
            return "edit error: oldString not found"
        with open(ap, "w", encoding="utf-8", newline="\n") as f:
            f.write(t.replace(old, new, 1))
        return "edited 1 occurrence"
    except Exception as e:
        return f"edit error: {e}"


def tool_webfetch(url, method="GET", headers=None, body="", **_):
    try:
        data = body.encode("utf-8") if body else None
        req = urllib.request.Request(url, data=data, method=method)
        for k, v in (headers or {}).items():
            req.add_header(k, v)
        with urllib.request.urlopen(req, timeout=60) as resp:
            return _trunc(f"status={resp.status}\n" + resp.read().decode("utf-8", "replace"))
    except urllib.error.HTTPError as e:
        return _trunc(f"HTTP {e.code}\n" + e.read().decode("utf-8", "replace"))
    except Exception as e:
        return f"webfetch error: {e}"


def tool_skill(name, **_):
    s = SKILLS.get(name)
    return _trunc(s["body"]) if s else f"unknown skill: {name}. Available: {', '.join(SKILLS)}"


def tool_task(agent="", prompt="", **_):
    return run_loop(agent or "main", prompt, max_steps=20)


TOOL_IMPLS = {
    "bash": tool_bash, "read": tool_read, "write": tool_write,
    "edit": tool_edit, "webfetch": tool_webfetch, "skill": tool_skill, "task": tool_task,
}

TOOL_SCHEMAS = [
    {"type": "function", "function": {"name": "bash", "description": "Run a shell command in the project root.", "parameters": {"type": "object", "properties": {"command": {"type": "string"}}, "required": ["command"]}}},
    {"type": "function", "function": {"name": "read", "description": "Read a file (path relative to project root).", "parameters": {"type": "object", "properties": {"path": {"type": "string"}}, "required": ["path"]}}},
    {"type": "function", "function": {"name": "write", "description": "Write a file (path relative to project root).", "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "content": {"type": "string"}}, "required": ["path", "content"]}}},
    {"type": "function", "function": {"name": "edit", "description": "Replace first occurrence of old with new in a file.", "parameters": {"type": "object", "properties": {"path": {"type": "string"}, "old": {"type": "string"}, "new": {"type": "string"}}, "required": ["path", "old", "new"]}}},
    {"type": "function", "function": {"name": "webfetch", "description": "HTTP request; returns status and body.", "parameters": {"type": "object", "properties": {"url": {"type": "string"}, "method": {"type": "string"}, "headers": {"type": "object"}, "body": {"type": "string"}}, "required": ["url"]}}},
    {"type": "function", "function": {"name": "skill", "description": "Load a skill's instructions by name.", "parameters": {"type": "object", "properties": {"name": {"type": "string"}}, "required": ["name"]}}},
    {"type": "function", "function": {"name": "task", "description": "Delegate to a zone subagent (name from agent/) and return its final text.", "parameters": {"type": "object", "properties": {"agent": {"type": "string"}, "prompt": {"type": "string"}}, "required": ["agent", "prompt"]}}},
]


# ---------- llm ----------
def llm_config():
    return {
        "base": os.environ.get("LLM_BASE_URL", "https://api.deepseek.com").rstrip("/"),
        "key": os.environ.get("LLM_API_KEY", ""),
        "model": os.environ.get("LLM_MODEL", "deepseek-flash"),
        "thinking": os.environ.get("LLM_THINKING", "disabled"),
    }


def chat(messages, tools):
    cfg = llm_config()
    if not cfg["key"]:
        raise SystemExit("LLM_API_KEY is not set. Export it or use --dry-run.")
    payload = {"model": cfg["model"], "messages": messages, "temperature": 0.2}
    # DeepSeek: thinking is on by default; keep it explicit and cheap for tool loops.
    if cfg["thinking"] in ("enabled", "disabled"):
        payload["thinking"] = {"type": cfg["thinking"]}
    if tools:
        payload["tools"] = tools
        payload["tool_choice"] = "auto"
    req = urllib.request.Request(
        cfg["base"] + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {cfg['key']}"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_loop(agent_name, task, max_steps=30):
    messages = [
        {"role": "system", "content": build_system(agent_name)},
        {"role": "user", "content": task},
    ]
    for _ in range(max_steps):
        data = chat(messages, TOOL_SCHEMAS)
        msg = data["choices"][0]["message"]
        calls = msg.get("tool_calls") or []
        # Never echo reasoning_content back (DeepSeek thinking mode).
        clean = {"role": "assistant", "content": msg.get("content") or ""}
        if calls:
            clean["tool_calls"] = calls
        messages.append(clean)
        if not calls:
            return msg.get("content", "")
        for c in calls:
            fn = c["function"]["name"]
            try:
                args = json.loads(c["function"].get("arguments") or "{}")
            except json.JSONDecodeError:
                args = {}
            impl = TOOL_IMPLS.get(fn)
            result = impl(**args) if impl else f"unknown tool: {fn}"
            messages.append({"role": "tool", "tool_call_id": c["id"], "content": result})
    return "[max_steps reached]"


def main():
    ap = argparse.ArgumentParser(description="Portable agent harness (OpenAI-compatible).")
    ap.add_argument("--task", default="", help="Task for the agent.")
    ap.add_argument("--agent", default="main", help="Agent name from agent/ (default main).")
    ap.add_argument("--max-steps", type=int, default=30)
    ap.add_argument("--dry-run", action="store_true", help="Print assembled system prompt and exit.")
    args = ap.parse_args()

    if args.dry_run:
        print("=== SYSTEM PROMPT (agent:", args.agent, ") ===")
        print(build_system(args.agent))
        print("\n=== TOOLS ===")
        print(", ".join(t["function"]["name"] for t in TOOL_SCHEMAS))
        print("\n=== LLM ===", llm_config())
        return
    if not args.task:
        ap.error("--task is required (or use --dry-run)")
    print(run_loop(args.agent, args.task, args.max_steps))


if __name__ == "__main__":
    main()
