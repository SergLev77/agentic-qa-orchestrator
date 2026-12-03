# Knowledge index - "question -> where to look" router

> Always-on entry point into the team knowledge base. Keep it short: it routes, it does not store details.
> Add a row for every new topic. Read this first for any "where / how / what does it mean" question.

| Question / topic | File | Section |
|---|---|---|
| Stands, SQL servers, hosts | `core/STANDS.md` | 1.1 SQL servers, 4 logs |
| System overview, invariants, tools | `core/SYSTEM-BRIEF.md` | - |
| How to open/close a task, temp files | `core/WORKFLOW.md` | - |
| Config edits, publishing, secrets | `core/QUALITY-GATES.md` | - |
| DB schema (core service) | `knowledge/domain/db-schema-CORE.md` | - |
| DB schema (queue service) | `knowledge/domain/db-schema-QUEUE.md` | - |
| Card field -> meaning -> table.column | `knowledge/domain/card-fields-map.md` | - |
| Ready SQL snippets | `knowledge/domain/sql-cheatsheet.md` | - |
| Known errors and localization | `knowledge/domain/known-errors-registry.md` | - |
| Autoprocess queue / bus | `knowledge/integrations/queue-autoprocess.md` | - |
| Task registry (what was done before) | `knowledge/domain/tasks-index.md` | - |
| Frequent questions with answers | `knowledge/domain/faq.md` | - |
| Domain playbooks | `playbooks/README.md` | - |
| Evidence / provenance standard | `knowledge/qa/evidence-standard.md` | - |
| API and store | `knowledge/integrations/api-and-store.md` | - |

Rules:
- If a topic is not here, add a row instead of guessing.
- Do not paste large dumps here; keep detail in the target file.
