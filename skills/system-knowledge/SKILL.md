---
name: system-knowledge
description: >-
  Use BEFORE answering any question about how <PRODUCT> / <CORE> / <QUEUE> / <SHOP> works:
  where data and card fields are stored in the DB, what a card field means, where to
  read logs (Elasticsearch/Kibana/NLog/files), how the autoprocess queue (bus), BUS/Kafka,
  Hooks, contacts, APIs or background jobs work. Forces reading knowledge-index.md
  and/or delegating to the read-only knowledge subagent instead of guessing.
  Trigger keywords: <PRODUCT>, <CORE>, Core, <QUEUE>, card, card field, where stored,
  DB schema, table, logs, Kibana, Elasticsearch, es-query, NLog, autoprocess, bus,
  <schema>.<queueTable>, gotcha, Hook, contacts, API, how it works, what it means.
---

# <PRODUCT> system knowledge - do not guess, take it from the knowledge base

## When
Any question about **system design, data storage, field meaning, logs, queues, API, jobs** - before answering.

## What to do (in order)
1. Open `~\Documents\qa-project\core\knowledge-index.md` - it is the "question -> file/section" router.
2. Open only the needed file and section (for large files - grep/Select-String by keyword).
3. For a complex/cross-file question **call the `knowledge` subagent** via Task:
   - in the prompt give the concrete question and context (stand, ObjectCode, field/table name, error keyword);
   - it returns a short answer with `file:line` / `table.column` references.
4. If the fact is not in the files - verify via DB/logs/code (SQL `sqlcmd`, `scripts\es-query.ps1`, GitLab id `<PROJECT_ID_CORE>` dev), then answer.
5. In the answer cite the source: `file:line`, `table.column`, ES field/container.

## Key files (brief)
- `core\knowledge-index.md` - the knowledge map (start here).
- `knowledge\domain\tasks-index.md` - registry of completed tasks: what was already analyzed, artifacts, where lessons were promoted. For "did we do this / what do we know about X / where are the artifacts for TASK-...".
- `knowledge\domain\system-architecture.md` - architecture/services/stands.
- `knowledge\domain\db-schema-<CORE>.md` (the "MAP: where card fields are stored" section from line 17), `knowledge\domain\db-schema-<QUEUE>.md`, `db-schema\*` (DDL).
- `knowledge\domain\card-fields-map.md` - card field -> meaning -> table.column.
- `knowledge\domain\sql-cheatsheet.md` - SQL snippets.
- `knowledge\domain\known-errors-registry.md` - errors/localization.
- `knowledge\integrations\queue-autoprocess.md`, `knowledge\integrations\external-b2b-card-requests.md` - bus/contracts.
- `knowledge\domain\<PRODUCT>-thickclient-contacts-gotchas.md`, `hook-*.md` - contacts/gotchas.
- `knowledge\integrations\api-and-store.md` + swaggers.
- `features\<KEY>\<KEY>-context.md` - task contexts.

## Forbidden
- Answering "from memory" or inventing tables/columns/endpoints/log fields.
- Reading 50-65 KB task contexts in full (grep only).
- Mutations on prod `db-prod-01` (SELECT only). Heavy/bulk queries against ES/DB.
- Printing secrets to chat.
- Treating a test stand as proof of prod behavior.

## Stand
Assigned by the user at the start of the session; **there is no default**, if not named - ask and wait. Example (stand-b, if selected): `<AppDb_Test>`, `<QUEUE_DB>`, `<SHOP>.stand-b`, `AppDb_NLogDatabase_<Stand>`; UI `https://product-stand-b-client.web-staging.example.internal/card/<ObjectCode>`.
