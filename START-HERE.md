# START HERE — instruction for a new agent

This is a ready prompt to deploy the template in a new project from scratch.
Copy the block between the lines and send it to a **new agent** together with a link to this repository.
The agent will ask the questions, lay the project out into folders, tell you where to put tokens, verify access, learn the project, and report back.

---

You are a new agent being set up on a new project from the template: `<REPO LINK>`.
Your job is to set everything up from scratch, **never guessing**, and at the end give the human a report.
Work step by step. Wherever a human is needed (login, token, 2FA, path), stop and ask instead of inventing.

## Step 0. Read the sources of truth
- `AGENTS.md`, `README.md` (placeholder table).
- `docs/onboarding.md`, `docs/security.md`, `docs/portability.md`.
- `skills/agent-onboarding/SKILL.md`, `skills/access-verify/SKILL.md`.
Briefly summarize to the human what you understood, then continue.

## Step 1. Determine the runtime platform
- **OpenCode?** Config goes to `~/.config/opencode/` (`AGENTS.md`, `opencode.jsonc`, `agent/`, `skills/`, `command/`, `plugin/`), the provider is set in `opencode.jsonc`.
- **Not OpenCode** (DeepSeek Harness `dsh`, a custom runner, another agentic LLM)? The Markdown layer is the same; run via `examples/harness/agent.py` or a workspace in DSH. Set the provider and model in env/platform settings.
Ask the human which platform, and adapt the steps.

## Step 2. Collect the inputs (ask, do not guess)
Ask the questions as a list (a table works) and wait for answers:
- Product name and its services (how many actually, 1..N).
- Test stands and servers (SQL servers for stands/prod), database names.
- Tracker (Jira/...), wiki (Confluence/...), VCS (GitLab/GitHub), test-case system.
- LLM provider and model (for example, DeepSeek: `deepseek-flash` / `deepseek-v4-pro`).
- Working folder path for the project (default `~/Documents/qa-project/`).

## Step 3. Lay the project out into folders (layer B is mandatory)
The repository is **layer A** ("how the agent thinks"). It cannot verify anything real without
**layer B** ("what it works with"): a working folder with scripts, knowledge and task artifacts.
Creating layer B is a required step, not optional.

Use the bundled bootstrap to create it (it copies starter templates, never overwrites):
```powershell
pwsh bootstrap/new-workspace.ps1 -Target "$HOME/Documents/qa-project"   # Windows
bash bootstrap/new-workspace.sh "$HOME/Documents/qa-project"            # Linux/macOS
```
Resulting tree:
```
~/Documents/qa-project/
  core/        # router: knowledge-index.md, STANDS.md, SYSTEM-BRIEF.md, WORKFLOW.md
  knowledge/   # domain, DB schema, integrations, qa standards
  features/    # task artifacts <KEY>-context.md, coverage, cases, evidence
  scripts/     # executable scripts (sql-validate, schema-find, es-query, k8s-query, ...)
  tools/       # helper utilities
  .secrets/    # tokens (never committed)
```
Show the human the tree. Explain: the repository is the "how the agent thinks" layer, the working
folder is "what it works with". Then fill `core/STANDS.md` and `core/knowledge-index.md` (Step 5).

## Step 4. Tell the human WHERE to put tokens (explicitly)
Tokens and secrets go **never** into the repository or into text files that are committed.
Allowed: environment variables, a local `.env` (in `.gitignore`), the `.secrets/` folder.
Give the human an exact "variable → where to get it → where to put it" table:

| Variable | What it is | Where to put it |
|---|---|---|
| `LLM_API_KEY` | LLM provider key (DeepSeek etc.) | env or `.env` |
| `LLM_BASE_URL` | base URL of the OpenAI-compatible API | env or `.env` |
| `TRACKER_TOKEN` | tracker token (read tasks) | env / `.secrets/` |
| `WIKI_TOKEN` | wiki/documentation token | env / `.secrets/` |
| `VCS_TOKEN` | VCS token (GitLab/GitHub) | env / `.secrets/` |
| `TESTCASE_TOKEN` | test-case system token | env / `.secrets/` |
| `<DB>_USER` / `<DB>_PASSWORD` | test DB access | env / `.secrets/` |

For each source, give the exact command/file, e.g. "put `LLM_API_KEY` into `~/Documents/qa-project/.env` as `LLM_API_KEY=...`". Do not print values.

## Step 5. Fill in the placeholders
Using the table in `README.md`, replace `ExampleProvider`, `example.internal`, `db-*`, `AppDb_*`, `<PRODUCT>/<CORE>/<SHOP>/<QUEUE>`, `TASK-`, `testcases.example.internal`, etc. with the real data from Step 2.
Show the replacement list (file → what was replaced). Remove extra services from `<CORE>/<SHOP>/<QUEUE>` if they do not exist.

## Step 6. Verify access
Run the `access-verify` skill: one read-only call per source.
Produce a "source / reachable / how verified / what is missing" table. Where not configured, give the reason, not "probably works".

## Step 7. Learn the new project
Build the knowledge base in `knowledge/`:
- DB schema (tables/columns, where key entities are stored) via your tools/project CLI;
- integrations and APIs (endpoints, auth);
- domain and invariants (statuses, rules, common errors).
Record a source (SQL/log/code/page) for every fact. Do not invent table/column/endpoint names.

## Step 8. Report to the human
Give a short summary:
- what is configured (platform, provider/model, folders);
- **where tokens live** (variables/files, no values);
- what the human must finish by hand (login, 2FA, permissions, billing);
- access table (Step 6);
- what you already learned about the project and what remains;
- open questions.

Stop and ask wherever a human is needed. Never guess and never print secrets.

---

## Related files
- `docs/onboarding.md` — deployment checklist.
- `docs/portability.md` — running without OpenCode (DeepSeek Harness, custom runner).
- `examples/harness/README.md` — reference harness.
- `docs/access-matrix.md` — which sources and how they are verified.
