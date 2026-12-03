---
description: Close a task and accumulate experience - context + tasks-index + lesson promotion
agent: main
---

Close the current task and **accumulate experience** (do not report until every item is done).
Task key (if any): `$ARGUMENTS`.

1. Determine what this task is (Jira key / topic) from the session and the files that changed.
2. Ensure the context exists/updated:
   - `~\Documents\qa-project\features\<KEY>\<KEY>-context.md`
   - or `<KEY>-context.md` in the root for older tasks.
   In it: metadata, essence, what was checked, results, SQL, log sources, artifacts.
3. Add/update a row in `~\Documents\qa-project\tasks-index.md`:
   `| <KEY> | <summary> | <tags> | <stand> | <artifacts> | <where knowledge was promoted> |`
4. If the task has a **general** lesson (field/table, error/symptom, SQL pattern, bus/autoprocess, contacts, gotchas) - promote it to the canonical file:
   - `db-schema-<CORE>.md` / `db-schema-<QUEUE>.md` / `card-fields-map.md`
   - `known-errors-registry.md`
   - `sql-cheatsheet.md`
   - `queue-autoprocess.md`
   - `<PRODUCT>-thickclient-contacts-gotchas.md`
   - `hook-*.md`
   and note it in the "where promoted" column.
5. If the lesson is general and changes how the system works - update `knowledge-index.md` (the route).
6. Do not leave a general lesson only in the task context.

At the end print a short report: what was updated (file -> what), which lessons were promoted, what remains open. If the task is not finished yet - say so and do not touch the registry.
