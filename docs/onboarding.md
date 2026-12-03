# Onboarding a new agent

A checklist to deploy this configuration and make sure the agent actually sees the tools, not just "knows about them" from text.

## 0. Execution layer (layer B) - required

This repository is layer A ("how the agent thinks"). The agent cannot verify anything real
without layer B ("what it works with"): a working folder with scripts, a knowledge base, task
artifacts and secrets. It does not exist automatically - create it first:

```powershell
pwsh bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"   # Windows
bash bootstrap/new-workspace.sh "$HOME/Documents/qa-project"            # Linux/macOS
```

Then fill `core/STANDS.md` (stands, SQL servers, DB names) and `core/knowledge-index.md` (the
router). If layer B is missing, the agent must stop and point here instead of guessing. Details:
`bootstrap/README.md`.

## 1. Files

- Copy `AGENTS.md`, `opencode.jsonc`, `agent/`, `skills/`, `command/`, `plugin/` into `~/.config/opencode/`.
- Do not copy secrets or personal data: they are not here, and must not appear.

## 2. Model provider

- In `opencode.jsonc` replace `ExampleProvider` and `https://llm-proxy.example.internal` with your OpenAI-compatible proxy.
- Check that the models in the list are reachable.

## 3. Permissions (`permission`)

- Keep `"*": "allow"` only if you trust the environment.
- Keep prod and destructive commands in `ask`/`deny` (see `docs/security.md`).
- Allow `external_directory` only for working folders.

## 4. MCP and CLI utilities

- For each service decide: MCP or CLI. CLI (`glab`, `gh`, `kubectl`, `sqlcmd`) is cheaper in context.
- Secrets only through environment variables (`{env:NAME}`), not in the file.
- Connect only what you actually use: each server costs context and permissions.

## 5. Check that the agent sees the tools

- Run `access-verify`: it makes one read-only call per source.
- If the agent found a real task/case/log line and summarized it, access is configured.
- Everything the agent stumbled on: add to `docs/access-matrix.md` and `AGENTS.md`.

## 6. Exam

- Open a fresh session without hints and ask: "verify access via access-verify and show the table: source / reachable / how verified / what is missing".
- If it did it on its own, the configuration is complete. If not, add the missing pieces and repeat.
