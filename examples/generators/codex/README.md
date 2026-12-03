# Codex CLI generator

Turns this repository's Markdown layer into a native **OpenAI Codex CLI** bundle.
One source of truth (agents, skills, AGENTS.md) -> Codex-native files, no hand-copying.

## What it generates

```
<bundle>/
  AGENTS.md                     # project guidance (copied from the repo root)
  .codex/
    config.toml                 # primary agent body -> developer_instructions; [agents]
    agents/
      <name>.toml               # one custom agent per agent/*.md (mode: subagent)
  .agents/
    skills/<name>/SKILL.md      # copied from skills/ (Codex auto-discovers them)
```

Mapping (matches the official Codex layout):

| Repository | Codex CLI |
|---|---|
| `AGENTS.md` | `AGENTS.md` at the project root |
| `agent/main.md` (mode: primary) | `.codex/config.toml` -> `developer_instructions` |
| other `agent/*.md` (mode: subagent) | `.codex/agents/<name>.toml` (`name`, `description`, `developer_instructions`) |
| `skills/<name>/SKILL.md` (+ references) | `.agents/skills/<name>/` |

## Usage

```bash
# Build a bundle in dist/codex
python examples/generators/codex/generate.py --out dist/codex

# Install directly into a project (writes AGENTS.md, .codex/, .agents/)
python examples/generators/codex/generate.py --repo . --out .

# Then in the target project:
codex
```

## Verify

```bash
python examples/generators/codex/test_generate.py
```

The test generates a bundle into a temp folder and validates it with the standard
`tomllib` parser: every agent TOML has `name`/`description`/`developer_instructions`,
`config.toml` has the primary instructions and `[agents]`, and the skill count matches.

## Notes and limits

- **Model IDs are not injected.** Generated agents inherit the parent model; add
  `model` / `model_reasoning_effort` per `.codex/agents/<name>.toml` for your account.
- **MCP** is configured on the parent session (`~/.codex/config.toml` or `.codex/config.toml`);
  custom agent files inherit it and cannot override it.
- **Sandbox and approvals** are inherited from the parent session; a subagent file cannot
  widen them.
- Generated files are build output. Edit the Markdown layer and regenerate instead.
- Re-running cleans `.codex/agents/*.toml` so renamed agents do not linger; skills that no
  longer exist in `skills/` are not deleted from the bundle (remove them by hand).
