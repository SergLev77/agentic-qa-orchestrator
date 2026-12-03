# Scripts (layer B)

The executable "hands" the agent calls by name. The prompts refer to these names; keep the
names in sync with `AGENTS.md` and the skills (rename here and in the prompts, or vice versa).

## Typical set (adapt to your project)
| Script | Purpose |
|---|---|
| `schema-find.ps1` | find exact table/column name and type in the live DB |
| `sql-validate.ps1` | SQL compile check in read-only mode (`SET NOEXEC`) |
| `es-query.ps1` | query Elasticsearch logs |
| `kibana-query.ps1` | query Kibana (legacy fallback) |
| `k8s-query.ps1` | read-only Kubernetes diagnostics |
| `k8s-remediate.ps1` | approved k8s actions (restart, memory limit) |
| `testcase-fetch.ps1` | export a section of test cases |
| `testcase-verify.ps1` | dry-run / verify test-case SQL |
| `testcase-apply-patches.ps1` | apply test-case patches with backup |
| `sql-write-audit.ps1` | audit your own DB writes in a task |
| `subagent-stop.ps1` | stop running subagents |

## Rules
- Prod: read-only (SELECT). Destructive actions require explicit approval (L3).
- `.ps1` files ASCII-only; non-Latin data in UTF-8 JSON.
- Secrets only from environment variables; never print them.
