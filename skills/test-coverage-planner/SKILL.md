---
name: test-coverage-planner
description: >-
  Use when planning WHAT to cover before writing test cases in any test-case system : build a
  risk-based coverage matrix from Jira/specs, GitLab MR/code impact, existing
  test cases, data states and stand testability. Triggers: покрытие,
  что тестировать, тест-план, coverage, матрица покрытия, риски, регресс,
  не упустить, все сценарии, YR-.
---

# Test coverage planner: what to cover before writing cases

Goal: not "write more tests", but build a **coverage model**: which behaviors/risks/states must be covered, by what exactly, what already exists and what cannot be verified on <Stand> (the stand is assigned by the user at the start of the session, there is no default).
Exhaustive testing is impossible (principle 2). "All possible places" = **all identified risk-bearing behaviors** + explicitly recorded residual gaps.

## When to use
- Before `testcase-pipeline` (phase 0.5) for a new feature/bug/improvement.
- When you need to answer "what else is not covered", "are the tests enough", "what are the risks".
- When there is an MR/branch: `code` first, then this skill.
- For regression/audit of an existing test-case system section.

Do not use: a single edit of one case; a question only about formatting (→ `knowledge\test-management\testcase-rules.md`).

## Inputs (do not invent)
1. **Jira/specs**: acceptance criteria, business rules, constraints, roles, errors.
2. **Code/MR**: subagent `code` → changed files/branches/contracts/migrations/flags/consumers.
3. **Domain/DB**: `knowledge` → fields, statuses, tables, invariants, where to verify.
4. **Existing tests**: test-case system section (fetch), test plan, so as not to duplicate.
5. **Stand <Stand>** (assigned by the user): which flags/migrations/data/external stubs are actually available.
6. **Past lessons**: `knowledge\domain\known-errors-registry.md`, `knowledge\domain\tasks-index.md`, context of similar tasks.

## Additional heuristics
Before the matrix open `~\Documents\qa-project\knowledge\test-management\testcase-design-heuristics.md`:
surface inventory, API matrix, UI state matrix, independent expected value, observable boundary.
Apply as a supplement to the 7 dimensions; if a heuristic is not applicable, record why.

## Coverage model (7 dimensions)

| Dimension | Minimum for the feature | Techniques |
|---|---|---|
| **AC / requirements** | every AC: positive + negative + boundary/exception | equivalence, BVA, decision table |
| **Changed code** | every changed branch/handler/consumer/error path | code-path mapping, error guessing |
| **Data states** | lifecycle: draft/active/archived/hidden/deleted, null/empty/default, duplicates, rights, owner | state transition, CRUD, pairwise |
| **Interfaces** | UI, API, bus/Kafka, jobs, DB/SP, external, config/flags, localization | contract, integration, use-case |
| **Negative/failures** | invalid inputs, timeouts, retry, dead letter, partial failure, reprocessing | decision table, fault injection |
| **Non-functional** | timing/debounce, idempotency, concurrency, backward compatibility, rights, logs | risk-based, concurrency |
| **Regression** | consumers/callers, shared components, critical paths, old data | impact analysis, smoke/critical path |

Additionally: localization (languages/culture), migrations/backfill, feature flag on/off, roles/access, limits (technological boundaries).

## Protocol
### 1. Fix the scope
- What is included: feature/bug/module/service; what is explicitly out of scope.
- Stand: <Stand> (assigned by the user, no default); which services/DBs/flags are available.
- Sources: Jira, specs, MR, test-case system section.

### 2. Gather impact from the code
Call `code` for the MR/feature. Needed:
- changed files/functions/branches;
- new/changed API contracts, fields, error codes;
- migrations/SP/columns/indexes/backfill;
- jobs/bus/Kafka consumers/producers, retry/idempotency;
- config/feature flags/defaults;
- UI points, localization;
- tests in the diff and gaps.
If there is no MR, impact by specs + code search via `code`.

### 3. Gather domain and data
Via `knowledge`:
- tables/fields/statuses/invariants;
- where to verify SQL/logs;
- which data is needed and how to obtain it on <Stand>;
- past bugs/gotchas.

### 4. Build the behavior model
For each behavior: actor → input → rule → state → output → side effect → error.
Example: "archived contact" → phone with extension → saving → `StatusId=<ArchivedStatus>`, `<IsHidden>=1` → the job must not change `Description` → no errors.

### 5. Generate candidates
Walk through the 7 dimensions. For each row specify:
- `ID`, layer (`UI/API/DB/job/bus/config`), behavior/AC;
- technique and data/state;
- expected result (observable, not "works");
- existing case or "new";
- priority `P0/P1/P2/P3`;
- Stand-ready `Y/N` + reason/how to enable.

### 6. Check testability on <Stand>
- Is the required flag/config enabled? Is the migration applied? Is the data there?
- Is the external system available or is a stub needed? Is there access to logs/DB?
- If not possible, `N` + what is needed (data, flag, stand, access) and who blocks it.
- Do not mark "covered" if verification is impossible.

### 7. Deduplicate
- Compare with the existing test-case system section: title, AC, tags, steps.
- If a case covers the behavior, `update`, do not create a duplicate.
- If an old case is outdated/wrong, handle it in `testcase-audit`, do not mask it with a new one.

### 8. Prioritize
- **P0**: critical path/AC, without it the feature does not work; release blocker.
- **P1**: changed behavior, high risk, main negatives.
- **P2**: boundaries, states, regression, rare errors.
- **P3**: low risk/non-functional without an explicit requirement.
Rule: do not leave P0/P1 without a case or an explicit accepted risk.

### 9. Coverage gate (before writing tests)
- [ ] Surface inventory built: UI/API/jobs/bus/DB/config/localization/rights.
- [ ] API/UI state matrix applied where there is an API or UI.
- [ ] Every AC has row(s) in the matrix.
- [ ] Every changed file/branch/contract is reflected in at least one row.
- [ ] P0/P1 rows have an existing or new case.
- [ ] Negatives and boundaries exist for every input field/rule.
- [ ] Data states and rights are covered.
- [ ] Integrations/jobs/flags/localization are accounted for.
- [ ] Every row has `Stand-ready=Y/N` with a reason.
- [ ] No duplicates with existing cases (or it is an `update`).
- [ ] Residual gaps are listed explicitly.

## Matrix (main artifact)
File: `<KEY>-testcase-pipeline\<KEY>-coverage.md` (or `.csv`).
Columns:
`ID | Layer | AC/Behavior | Technique | Data/State | Expected result | Existing case | New case | Priority | Stand-ready | Comment`

Example row:
`COV-012 | DB/job | Archived phone: extension is not changed | state transition | StatusId=<ArchivedStatus>, <IsHidden>=1, Description='contact-center 9:00-18:00' | Description and StatusId unchanged; job without errors | 63361 | update | P1 | Y | check NLog ContactDescriptionDash`

## Metrics (do not confuse with line coverage)
Compute from the matrix:
- **AC coverage** = AC with ≥1 case / total AC.
- **Changed-code mapping** = changed files/branches with ≥1 row / total.
- **Data-state coverage** = significant states with a case / total.
- **Interface coverage** = UI/API/DB/job/bus/config with a case / total.
- **Negative coverage** = rules with a negative / total.
- **Regression coverage** = consumers/critical paths with a case / total.
- **Blocked** = `Stand-ready=N` (separately, not in the coverage %).
Do not claim 100% and do not call it code coverage: this is **risk model** coverage.

## Integration with pipeline
- Phase 0.5: this skill → `<KEY>-coverage.md`.
- Phase 1: every case references `COV-*`; no cases outside the matrix.
- Phase 2: traceability validation (case ↔ row ↔ AC/code).
- Phase 4: review: P0/P1 coverage, residual gaps, blocked.
- `testcase-audit`: check existing cases against the matrix (outdated/duplicates).

## Anti-patterns
- "Cover all combinations": combinatorial explosion; use pairwise/decision table.
- Writing cases without a matrix and without AC.
- Duplicating existing cases.
- Treating "no bugs" = "covered".
- Checking unchanged code without risk/regression.
- Setting `Stand-ready=Y` without checking the flag/data/migration.
- Hiding residual gaps: they must be in the matrix.
