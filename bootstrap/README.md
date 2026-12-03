# Bootstrap: create the execution layer (layer B)

The repository is **layer A** - "how the agent thinks": rules, roles, skills, commands.
To actually work, the agent needs **layer B** - "what it works with": a working folder with
scripts, a knowledge base, task artifacts and secrets. The prompt layer points to it by path
(`~/Documents/qa-project/` by default) and will not verify anything real without it.

This folder gives you the working-folder skeleton and a script that creates it.

## What layer B is

```
<workspace>/
  core/         # always-on router: knowledge-index.md, STANDS.md, SYSTEM-BRIEF.md, WORKFLOW.md
  knowledge/    # domain, DB schema, integrations, qa standards (grows over time)
  features/     # per-task artifacts: <KEY>/<KEY>-context.md, coverage, cases, evidence
  scripts/      # executable scripts the agent calls by name (sql-validate, es-query, k8s-query, ...)
  tools/        # helper utilities (knowledge-lint, verdict, ...)
  .secrets/     # tokens and passwords (never committed)
  .env          # local env vars (never committed)
```

## Create it

PowerShell (Windows):

```powershell
pwsh bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"
# no PowerShell 7? use Windows PowerShell:
powershell -ExecutionPolicy Bypass -File bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"
```

Bash (Linux/macOS):

```bash
bash bootstrap/new-workspace.sh "$HOME/Documents/qa-project"
```

Both scripts:
- create the folder tree;
- copy starter templates (they never overwrite existing files);
- write a `.gitignore` that excludes `.secrets/` and `.env`;
- print the next steps.

## After creation (mandatory)

1. Fill `core/STANDS.md` (stands, SQL servers, DB names) and `core/knowledge-index.md` (the router).
2. Put the real scripts into `scripts/` under the names the prompts use. If your names differ,
   either rename or update the paths in `AGENTS.md` and the skills.
3. Put tokens into env / `.secrets/` / `.env`, never into tracked files.
4. Run the `agent-onboarding` skill, then `access-verify` - it makes one read-only call per
   source and shows "source / reachable / how verified / what is missing".
5. Confirm the first real fact: SQL returns a row, a log is found, a test case is fetched.

Without step 4-5 the agent will honestly answer "not configured" instead of guessing.

## Templates

`templates/` holds the starter files copied by the scripts:
- `core/knowledge-index.md`, `core/STANDS.md`, `core/SYSTEM-BRIEF.md`, `core/WORKFLOW.md`
- `knowledge/README.md`, `knowledge/domain/tasks-index.md`
- `features/README.md`, `scripts/README.md`, `tools/README.md`
- `.gitignore`, `env.example`

Treat them as a starting point: replace placeholders with your real data.
