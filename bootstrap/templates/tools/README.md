# Tools (layer B)

Helper utilities used by the orchestrator and the knowledge workflow.

## Typical set (adapt to your project)
| Tool | Purpose |
|---|---|
| `knowledge-lint.py` | validate knowledge proposal patches |
| `knowledge-apply.py` | apply approved knowledge patches |
| `verdict.py` | write a check verdict manifest (PASS/FAIL with raw output) |
| `save-mr-context.py` | save an MR analysis into a task context |

Rules: stdlib-first, no secrets in output, scripts are safe to run read-only by default.
