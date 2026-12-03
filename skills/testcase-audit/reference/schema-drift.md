# Schema drift - reference

Schema drift: old test cases reference columns/tables that no longer exist. Below is the general approach; examples are anonymized (`<table>`, `<column>`).

## Symptom
SQL compilation fails with an error like `invalid column name '<column>'` or `invalid object name '<table>'`, although the case used to pass.

## How to fix
1. Find the current name: `schema-find <term> <stand>`.
2. Run the candidate: `sql-validate "<query>" <stand>` (read-only, `SET NOEXEC`).
3. Replace the column/table in the case with the current one.
4. If the semantics changed (e.g. Id became a business code), rename the placeholder in the test too: `{OldId}` -> `{NewCode}`.
5. Re-check the case by reading: old patterns 0, the number of steps and attachments unchanged.

## Typical kinds of drift

| Before | After | Comment |
|---|---|---|
| `<table>.<oldId>` | `<table>.<newCode>` | Id replaced by a business code |
| `<table>.Purpose` | `<table>.PurposeCode` | enum/string -> code |
| `<parent>.<childId>` | `<parent>.<childCode>` | reference by Id -> by code |
| `[old DB].<schema>.<table>` | `<schema>.<table>` | drop the DB prefix if there is a single schema |

Check correct JOINs against the actual schema via `schema-find`, not from memory.

## Important
- The placeholder must reflect the semantics: if the test uses a code, not an Id, name it `{...Code}`, not `{...Id}`.
- Distinguish the target and source values with a suffix: `{ObjectCode}` / `{ObjectCode_2}`.
- The full registry of typical errors and edit history is in the team knowledge base.
