# Workflow - tasks, temp files, closing

> How to open a task, where to keep artifacts, and how to close it. Keep it short.

## Task root
- Every task with a key (`TASK-*`, or `MR-<iid>`) lives in `features/<KEY>/`.
- Main context file: `features/<KEY>/<KEY>-context.md` (metadata, essence, tests, SQL, log sources, decisions).
- Evidence: `features/<KEY>/evidence/` (SQL output, logs, screenshots).
- Test artifacts: `features/<KEY>/<KEY>-testcase-pipeline/` (coverage, writer brief, cases JSON, reports).

## Rules
- State lives in files, not in chat.
- One stand per session, assigned by the user; record it in the context file.
- Test data is created on the stand the user named, with a recognizable name and a rollback.

## Closing a task
- Update `<KEY>-context.md` (final result, decisions).
- Add a one-line row to `knowledge/domain/tasks-index.md`.
- If a durable fact was learned, promote it to the canonical knowledge file.
