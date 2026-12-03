---
name: testcase-audit
description: >-
  Audit and repair existing test cases in any test-case system: export a section,
  normalize, find outdated
  SQL, check compilation in read-only mode, auto-fix the schema, prepare and
  apply patches with a backup. Use when asked "check the test cases", "find
  outdated SQL", "test audit", "schema drifted", "dry-run tests",
  "fix the tests". Trigger keywords: audit, test audit, outdated SQL,
  schema drift, dry-run, COMPILE_FAIL, fetch, verify, fix-sql.
---

## Which skill when (choose without guessing)

| Request | Skill |
|---|---|
| "write/create test cases" | `testcase-pipeline` |
| endpoint/API gotchas, system constants | `testcase-authoring` |
| "check/fix existing cases", outdated SQL, section audit | **this one** |

# Audit - auditing and repairing test cases

Goal: find **invalid SQL / outdated schema** in existing cases, show a report and (only with explicit permission) fix the cases via the API with a backup.

## When
- "Check the tests / find outdated SQL / why do the cases fail on compilation".
- After a DB schema change (schema drift) or before running a batch.
- Not for writing new tests - for that use `testcase-pipeline` + `reference/template.md`.

## Tools (names are conventional, replace with yours)
| Tool | What it does |
|---|---|
| `testcase-fetch` | list of the section's cases -> `.json` |
| `testcase-normalize` | normalization: steps, SQL from code blocks, placeholders |
| `testcase-verify` | SQL dry-run in read-only mode (`SET NOEXEC`), report |
| `testcase-fix-sql` | auto-fix of outdated columns in SQL |
| `testcase-run-readonly` | run SELECT on real data (read-only) |
| `testcase-prepare-patches` | backup + patch JSON |
| `testcase-apply-patches` | update in the test-case system (canary -> all), check |

Schema drift and typical errors: `reference/schema-drift.md`, the team knowledge base.

## Workflow (mandatory order)
1. **Fetch** the section: get the list of cases.
2. **Full fetch** of the cases (the section list is summary only; a full case is read separately by id).
3. **Normalize**: bring steps, SQL, placeholders to a single form.
4. **Verify (read-only)**: SQL compilation dry-run. Look at `Findings`: how many SELECTs fail to compile, which columns are invalid.
5. **Fix (locally)**: auto-fix outdated columns.
6. **Prepare patches**: backup + patch JSON in a separate folder.
7. **Apply (only with permission!)**: canary one case, verify by reading (old patterns = 0, number of steps/attachments, encoding), then all.
8. **Re-fetch + verify** the updated cases: target 0 compilation errors.
9. Report in a file, give the path to the user.

## Guardrails
- **Read-only by default.** `verify` only compiles (`SET NOEXEC`), runs nothing.
- **Writing to the test-case system only with explicit permission.** Always backup, canary, check after update.
- **Do not write run results** to the test-case system without a separate request.
- Batch by section; do not pull the whole project in one request (huge response).
- Prod DB - SELECT only; test data - only on the test stand.
- `.ps1` - ASCII-only; non-Latin text in UTF-8 JSON; do not print tokens.

## Anti-patterns
- Editing a test via delete+create (breaks identity/history).
- Mass update without canary/backup.
- "Fixing" SQL without checking the schema via `schema-find`.
- Treating a successful query execution as a successful assert (it is only execution).
- Writing results to the test-case system when only an audit was requested.
