# Phase 0.5 - Coverage

Goal: before writing cases, build a coverage matrix from AC + code impact + domain + existing tests + stand testability.
Skill: **`test-coverage-planner`** (read and follow). If there is an MR - `code` first.

## Steps
1. **Scope:** what is in/out, the stand, constraints.
2. **Impact from code:** `code` on the MR/feature -> changed files/branches, API contracts, migrations/SP, jobs/queues, config/flags, UI, tests.
3. **Domain/data:** `knowledge` -> tables/fields/statuses/invariants, where to check, how to obtain data.
4. **Existing tests:** the test-case system section; map behavior -> existing case; do not create duplicates.
5. **Matrix:** dimensions (AC, changed code, data states, interfaces, negative, non-functional, regression). For each row: `COV-ID`, layer, behavior, technique, data, expected, existing/new, priority, ready-on-stand, comment.
6. **Stand testability:** flag/migration/data/external stubs/access; `Y/N` + reason and what is needed.
7. **Gate:** all AC and changed files are reflected; P0/P1 covered by a case or accepted risk; negatives/boundaries/states/integrations present; no duplicates; blocked listed.

## Artifact
`features/<KEY>/<KEY>-testcase-pipeline/<KEY>-coverage.md` - matrix + summary by dimension + blocked.
Template: `test-coverage-planner/reference/coverage-matrix-template.md`.

## Gate
The matrix is filled, P0/P1 are not left without a case/accepted risk, blocked are explicitly listed. Otherwise - do not proceed to phase 1.
