# Portability: running on any agentic LLM

The template's core is plain Markdown. Only the "platform adapter" layer is vendor-dependent.
Below: how to move the system to another platform and what to change.

## Layers

| Layer | Files | Platform dependency |
|---|---|---|
| Rules | `AGENTS.md` | none (system prompt / always-on) |
| Subagent roles | `agent/*.md` | almost none (body = role prompt; frontmatter is service) |
| Skills | `skills/**/SKILL.md` | none (Markdown, loaded by trigger) |
| OpenCode adapter | `opencode.jsonc`, `plugin/`, frontmatter fields | yes (OpenCode-specific) |
| Reference harness | `examples/harness/agent.py` | none (OpenAI-compatible LLM) |

Rule: **port the rules/roles/skills layer as is**, and write the platform config for your system.

## Tool contract

Prompts and skills call tools by name. To port without rewriting, define the same names on the new
platform (or map them to yours):

| Name in prompts | Meaning | Example on a new platform |
|---|---|---|
| `bash` | shell in the project root | `subprocess` / built-in shell tool |
| `read` | read a file | filesystem read |
| `write` | write a file | filesystem write |
| `edit` | replace a fragment | str-replace tool |
| `webfetch` | HTTP request | http client with headers from env |
| `skill` | load a skill by name | read `skills/<name>/SKILL.md` |
| `task` | delegate to a subagent | nested agent with role from `agent/<name>.md` |

OpenCode MCP tools (`browse`, `remote-mcp_*`) are platform-specific. In another environment they are
replaced by `bash` (CLI such as `glab`, `gh`, `curl`, `sqlcmd`) and `webfetch` (direct HTTP to APIs).

## Mini harness (ready to run)

`examples/harness/agent.py` is a pure-Python reference (no dependencies) that:
- loads `AGENTS.md` + `agent/<name>.md` + the skill list,
- gives the model `bash/read/write/edit/webfetch/skill/task`,
- works with any OpenAI-compatible endpoint (DeepSeek by default).

Run:
```bash
export LLM_API_KEY=...
export LLM_BASE_URL=https://api.deepseek.com
export LLM_MODEL=deepseek-flash      # or deepseek-v4-pro
python examples/harness/agent.py --dry-run
python examples/harness/agent.py --task "..." --agent main
```
Details: `examples/harness/README.md`.

## Ready paths without your own code
- **OpenCode + DeepSeek**: in OpenCode `/connect` -> `deepseek` -> paste the key -> pick a model. The provider
  is configured natively; `opencode.jsonc` sets roles, permissions and MCP.
- **DeepSeek Harness (`dsh`)**: the official harness (deepseek-harness.github.io). Key in Settings -> Models,
  this repo as the workspace; the agent reads/edits files, runs commands, delegates. The Markdown layer
  (rules/roles/skills) is ported as is.

Current DeepSeek models (2026): `deepseek-flash`, `deepseek-v4-pro`. `deepseek-chat`/`deepseek-reasoner`
are absent from current docs. Thinking is on by default; in your own runner disable it
(`thinking: {"type": "disabled"}`) for cheap tool loops and never return `reasoning_content`
to the message history.

## Agent frontmatter

The fields `mode: subagent`, `steps`, `permission`, `options` are service fields for OpenCode.
On another platform:
- `description` — keep it (the role description/triggers);
- `mode: subagent` — maps to your system's "role/worker";
- `steps` — loop step limit (if the platform supports it);
- `permission` — tool permissions (or ignore if permissions are set differently);
- `model` — replace with your provider's model name (e.g. `deepseek-flash`).

The harness uses the file body as the system prompt and takes `model` from env, so the same
set of roles runs on DeepSeek without edits.

## Secrets

Only environment variables or a local `.env` (not committed). In prompt text, only variable
names, without values. See `docs/security.md`.

## Porting checklist
- [ ] Placeholders from the root `README.md` filled in.
- [ ] Project working folder created (`core/`, `knowledge/`, `features/`, `scripts/`, `tools/`).
- [ ] Provider and model set (env or platform config).
- [ ] Tools named as in the contract (or mapped).
- [ ] `--dry-run` (prompt assembles) and one trial `--task` run.
- [ ] Secrets in env, `.env` in `.gitignore`.
