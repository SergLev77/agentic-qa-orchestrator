# Portable harness - running without OpenCode

This folder lets you run **the same Markdown layer** (`AGENTS.md`, `agent/*.md`, `skills/**`)
on any OpenAI-compatible LLM: DeepSeek, a local proxy, GPT/Claude through a compatible API.
Nothing is tied to OpenCode.

## Requirements
- Python 3.8+ (standard library only, nothing to install).
- A key and endpoint of an OpenAI-compatible provider.

## Current DeepSeek models (2026)
`deepseek-flash` (default) or `deepseek-v4-pro`. The old `deepseek-chat`/`deepseek-reasoner`
are absent from current docs: do not use them. Base URL `https://api.deepseek.com`,
endpoint `/chat/completions`, tool-calling in OpenAI format. Thinking is on by default,
so the harness sets `LLM_THINKING=disabled` by default (faster and cheaper for tool loops);
`reasoning_content` is never returned to the history.

## Quick start (DeepSeek)
```bash
export LLM_API_KEY=sk-...                      # DeepSeek key
export LLM_BASE_URL=https://api.deepseek.com   # already the default
export LLM_MODEL=deepseek-flash                # or deepseek-v4-pro
export LLM_THINKING=disabled                   # or enabled

python examples/harness/agent.py --dry-run     # check prompt assembly without calling the LLM
python examples/harness/agent.py --task "Build a coverage matrix for task TASK-1" --agent main
```

Windows PowerShell:
```powershell
$env:LLM_API_KEY="sk-..."
$env:LLM_BASE_URL="https://api.deepseek.com"
$env:LLM_MODEL="deepseek-flash"
python examples\harness\agent.py --task "..." --agent main
```

You can put the values in `.env` next to `agent.py` or in the repository root: the harness picks
them up from the file (real environment variables take priority).

## How it works
- System prompt = `AGENTS.md` + the body of the selected role `agent/<name>.md` + the skill list.
- The model calls **the same tool names** as in OpenCode:
  `bash`, `read`, `write`, `edit`, `webfetch`, `skill`, `task`.
  So the existing prompts and skills work without rewriting.
- `skill(name=...)` loads `skills/<name>/SKILL.md` (progressive disclosure as in OpenCode).
- `task(agent=..., prompt=...)` runs a nested loop with the role of a zone subagent.
- `bash` runs in the repository root; `read/write/edit` paths are limited to the root.

## What is missing and how to replace it
- OpenCode MCP servers (`browse`, `remote-mcp`) do not come up here.
  Instead: `bash` (CLI: `glab`, `gh`, `sqlcmd`, `curl`) and `webfetch` (HTTP + headers from env).
- Integrations (tracker, wiki, VCS, test-case system) are up to you: call their APIs
  via `webfetch`/`bash`, and keep tokens in environment variables.

## Environment variables
| Variable | Meaning |
|---|---|
| `LLM_API_KEY` | provider key (DeepSeek etc.) |
| `LLM_BASE_URL` | base URL of the OpenAI-compatible API (default `https://api.deepseek.com`) |
| `LLM_MODEL` | model name: `deepseek-flash` (default) or `deepseek-v4-pro` |
| `LLM_THINKING` | `disabled` (default) or `enabled` |

Copy `.env.example` for reference. The `.env` file is not committed.

## Other ways to run this same Markdown layer
- **DeepSeek Harness (`dsh`, official)**: put the API key in Settings -> Models, pick this
  repository as the workspace and run tasks. The agent reads/edits files, runs commands and
  delegates. The Markdown rules/roles/skills stay the same.
- **OpenCode + DeepSeek**: in OpenCode run `/connect`, enter `deepseek`, paste the key and pick
  the DeepSeek model. `opencode.jsonc` from this repo sets roles/permissions/MCP; the provider need not
  be set manually if you connected via `/connect`.

> This is a minimal reference, not a production runner: no retries and no model routing.
> For production, wrap it in your own service/CLI, keeping the tool contract.
