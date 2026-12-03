# Knowledge base (layer B)

Durable, sourced facts about the project. Grows over time. Never invent tables, columns,
endpoints or log fields: verify and cite (`file:line`, `table.column`, ES field, SQL result).

## Layout
- `domain/` - DB schema, card/entity field maps, SQL cheatsheet, known errors, task registry.
- `integrations/` - queues, buses, APIs, external contracts.
- `qa/` - evidence and provenance standard, QA process.

## Rules
- Every fact has a source and a date (stand, build/image, when it was checked).
- Keep large dumps out; use a file per topic and point to it.
- `tasks-index.md` is the registry of completed tasks and where their artifacts live.
