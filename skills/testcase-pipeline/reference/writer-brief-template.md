# Writer brief - <KEY>

> Filled by the **main agent** (Planner) after coverage. The Test-Writer only reads it.
> This is a compressed contract, not a copy of the spec and not raw cases. 1-2 pages.

## 0. Task
- **KEY:** TASK-XXXXX
- **Task/spec:** <link / short essence>
- **MR/branch/SHA:** <link> · `<branch>` @ `<sha>`
- **Stand:** <test-stand>
- **Section:** `<feature folder in the test-case system>`
- **Test plan:** <link/none>

## 1. Scope
- **In:** ...
- **Out:** ...
- **Stand constraints:** ...

## 2. Coverage contract (mandatory)
| COV | P | Layer | AC/Behavior | Expected result | Existing/New | ready-on-stand |
|---|---|---|---|---|---|---|
| COV-001 | P0 |  |  |  | new | Y |
| COV-002 | P1 |  |  |  | existing <id> | Y |
| COV-003 | P2 |  |  |  | new | N: need ... |

Rules:
- P0/P1 must have a case or an `accepted risk` (state it here).
- `ready=N` - either accepted, or the case is marked blocked; do not pass it off as covered.
- For each COV give the ER source: AC/spec, known-good or a confirmed stand fact. Do not recompute the ER with code/that same SQL.

## 3. Impact from code (`code`)
- Changed layers: API / DB / jobs / queue / UI / config.
- Key files/branches:
- Contracts/migrations/flags:
- Consumers/regression:

## 4. Style brief (derived from Style Blueprint)
- Infinitive: Find / Execute / Open / Wait for / Update.
- Do not use "Check that..."; action -> Expected.
- Expected is a result, often lowercase, without a period.
- UI labels: `<strong>"..."</strong>`; values/IDs: `<strong>Field</strong>`.
- CAPS only SQL/abbreviations; no emotion.
- Paragraphs `<p>`; "For example: ..." as a separate paragraph.
- Multi-`Key = value` - `<ul><li><p>`; a single fact - `<p>`.
- SQL: `<pre><code>`, CAPS keywords, `;`, `N'...'`, placeholders.
- `<Object_N>`, `<Related_entity_N>`; `{ObjectCode}`, `{EntityId}`.
- Timing: "In less than 1 second...", "Wait more than 1.5 seconds".
- Negative: "Data did not change: ...", "(value did not change)".
- Full canon: `reference/testcase-rules.md` §Style Blueprint. Do not copy old cases.

## 5. Domain and data
- Tables/fields/statuses:
- Invariants:
- Playbook: `playbooks/<...>.md`
- Test data on the stand:
- `realdata-params.json` (if any):
- Blocked/unavailable:

## 6. Validation (commands)
- `sql-validate -Query "<sql>" -Stand <stand> -Area <area>`
- `testcase-run-readonly` - SELECT only and only if there are params.
- `testcase-verify` - if there is normalized JSON.
- `testcase-lint` - form/style, if applicable.
- Iteration limit: 5; the same error twice - stop.

## 7. Output contract
- `<KEY>-testcase-pipeline/<KEY>-test-cases.json` (UTF-8, array of cases).
- `<KEY>-testcase-pipeline/<KEY>-validation-report.md` (COV->case mapping, checks, unresolved).
- Do **not write** to the test-case system; the main agent writes after review.
- Final answer: N cases, COV X/Y, COMPILE_OK X/Y, unresolved, paths.

## 8. Open questions / Planner decisions
- ...
- Accepted risk: ...
- What cannot be checked on the stand: ...
