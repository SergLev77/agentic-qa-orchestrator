# Agentic QA Orchestrator

A working QA agent setup, built from scratch and anonymized into a reusable template: a thin
main agent plus zone subagents and trigger-loaded skills. Every internal name, server, URL,
task and path is replaced with a placeholder. No internal data is included.

## How it works

- **`main`** keeps no MCP schemas in context: narrow/heavy accesses go to zone subagents.
- Direct work (SQL, scripts, `git`, files) runs through `bash`.
- Shared state lives in files (`features/<KEY>/`), not in chat history.
- Knowledge is disclosed on demand: `AGENTS.md` -> `docs/` -> skill.

## Structure

```
START-HERE.md             # ready prompt: hand it to a new agent with the repo link
AGENTS.md                 # always-on rules: routing, prohibitions, agreements
opencode.jsonc            # example OpenCode config (provider, permissions, MCP)
agent/                    # 10 agents: main + zone subagents
skills/                   # 12 playbook skills
command/                  # slash commands
plugin/task-memory/       # optional per-task memory plugin
docs/                     # onboarding, access matrix, security, portability
examples/                 # example configs and portable harness
bootstrap/                # creates the execution layer (layer B) from templates
```

## Two layers: thinking and execution

This repository is **layer A** - how the agent thinks (rules, roles, skills, commands). It is
text only. To work with real data the agent needs **layer B** - a working folder with scripts, a
knowledge base, task artifacts and secrets:

```
<workspace>/                 # default ~/Documents/qa-project/
  core/                      # router: knowledge-index.md, STANDS.md, SYSTEM-BRIEF.md, WORKFLOW.md
  knowledge/                 # domain, DB schema, integrations, qa standards
  features/                  # task artifacts: <KEY>-context.md, coverage, cases, evidence
  scripts/                   # executable scripts (sql-validate, es-query, k8s-query, ...)
  tools/                     # helper utilities
  .secrets/                  # tokens (never committed)
```

**Layer B is required.** Without it the agent can reason but cannot verify facts and answers
"not configured". Create it with the bundled bootstrap (templates, never overwrites):

```powershell
pwsh bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"   # Windows
bash bootstrap/new-workspace.sh "$HOME/Documents/qa-project"            # Linux/macOS
```

Then fill `core/STANDS.md` and `core/knowledge-index.md`. Details: `bootstrap/README.md`.

## Quick start

0. **New agent?** Give it `START-HERE.md` with the repo link: it asks the questions, lays out the
   folders, tells you where tokens go, verifies access, and learns the project.
1. Copy the contents into `~/.config/opencode/` (or point this folder as the OpenCode config).
2. In `opencode.jsonc`, replace the placeholders: provider, `baseURL`, paths, MCP servers.
3. Create layer B (`bootstrap/`) and fill `core/STANDS.md`, `core/knowledge-index.md`.
4. Put secrets into environment variables or an uncommitted local file (see `docs/security.md`).
5. Run the `agent-onboarding` skill, then `access-verify` (one read-only call per source).

## What to replace (placeholders)

| Placeholder | Meaning |
|---|---|
| `ExampleProvider` / `https://llm-proxy.example.internal` | your OpenAI-compatible LLM proxy |
| `example.internal` | domain of your internal services |
| `db-test-01/02`, `db-prod-01` | SQL servers for stands and prod |
| `AppDb_*`, `stand-a..j` | database and stand names |
| `TASK-123` | task key in the tracker |
| `testcases.example.internal` | test-case system instance |
| `example/agent-config` | path to the contract config repo |
| `<PRODUCT>`, `<CORE>`, `<SHOP>`, `<QUEUE>` | product and service names; use yours, delete extras |

> `<PRODUCT>` and its derivatives are **placeholders, not real systems**. There is no binding to a
> number of services: use one, two, or your own split, and describe sources to the subagents.

## Harness support

One Markdown source, several routes. Pick your harness and follow its setup.

| Harness | Install | What you get | Limits |
|---|---|---|---|
| OpenCode | copy `AGENTS.md`, `opencode.jsonc`, `agent/`, `skills/`, `command/`, `plugin/` into `~/.config/opencode/` (or point this folder as the config) | native agents, skills, commands, plugin; MCP from `opencode.jsonc` | native format only |
| OpenAI-compatible LLM (DeepSeek, local proxy) | `python examples/harness/agent.py` | the same Markdown layer with a tool loop; tool names mirror OpenCode | no MCP servers; use `bash`/`webfetch` and direct HTTP |
| Codex CLI | `python examples/generators/codex/generate.py --out <dir>` | native `.codex/agents/*.toml`, `.agents/skills`, `AGENTS.md` | model IDs and MCP configured per your account |
| Cursor / GitHub Copilot | not automated yet; see `docs/portability.md` | agents/skills mapped by hand or via a thin adapter | no generator bundled yet |

## Portability: any agentic LLM

The core is vendor-neutral Markdown: `AGENTS.md` (always-on), `agent/*.md` (roles),
`skills/*/SKILL.md` (playbooks), `docs/`, `examples/`. It runs the same on OpenCode, DeepSeek/Claude/GPT
wrappers, Cursor-like IDEs, or a custom runner with tool calling. Only the thin platform adapter
(`opencode.jsonc`) changes; the prompts stay the same. Mapping and porting checklist: `docs/portability.md`.

### Ready harness (without OpenCode)

`examples/harness/agent.py` is a dependency-free Python runner that loads this same Markdown layer on
any OpenAI-compatible LLM (DeepSeek by default). Tool names mirror OpenCode, so prompts are unchanged.

```bash
export LLM_API_KEY=...            # provider key
export LLM_MODEL=deepseek-flash   # or deepseek-v4-pro
python examples/harness/agent.py --dry-run
python examples/harness/agent.py --task "..." --agent main
```

Details: `examples/harness/README.md`.

## License

MIT. See `LICENSE`.
