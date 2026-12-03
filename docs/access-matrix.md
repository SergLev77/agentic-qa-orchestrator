# Access matrix

A single map "source -> how connected -> read/write -> where the secret is -> how to verify". Fill it for your environment; below is a skeleton.

| Source | How connected | Default | Where the secret is | How to verify (read-only) |
|---|---|---|---|---|
| Task tracker (Jira/Linear/...) | MCP or CLI (`glab`/`gh` are not for tasks) | read | env / secret store | fetch one task by key `TASK-123` |
| Documentation (Confluence/Notion/...) | MCP | read | env | read one page by id |
| Test-case system | MCP or HTTP API | read (write only by rule) | env / local file outside repo | list projects or one case |
| Database (test stand) | SQL CLI (`sqlcmd`/`psql`) | read; write only with rollback | env / integrated auth | `SELECT 1` and one `TOP 1` row |
| Database (prod) | read only | read | separate account | `SELECT 1` (no changes) |
| Logs (Elasticsearch/Kibana/Loki/...) | CLI script or HTTP API | read | env | one latest document by filter |
| VCS (GitLab/GitHub) | CLI (`glab`/`gh`) | read; push only to the allowed repo | CLI store | `glab auth status` / `gh auth status` |
| Kubernetes | `kubectl` | read; `apply/delete/scale` forbidden without explicit "yes" | kubeconfig | `kubectl get pods` in the test context |
| Browser (UI run) | MCP (Playwright/Chrome DevTools) or extension | read + interaction | - | open one page |
| Messenger (Mattermost/Slack) | MCP or API | read; sending is L3 | env | read one channel |

Rules:

- Every source is **read-only** by default. Write is a separate decision and separate confirmation.
- Everyone has their own account. A shared service account is forbidden.
- Secrets are not in the repository or the config, only in env/secret store.
- For prod, a separate read-only account; destructive commands in `deny`.
