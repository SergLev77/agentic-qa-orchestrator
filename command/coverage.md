---
description: Build a coverage matrix for a feature/MR (what to test, risks, stand-ready)
agent: main
subtask: true
---

Build coverage for: $ARGUMENTS

Follow the `test-coverage-planner` skill:
1. Collect the scope, Jira/spec, and the test-case system section.
2. If there is an MR/link, call the `code` subagent for the code impact; domain/DB via `knowledge`.
3. Build the matrix across 7 dimensions: AC, changed code, data states, interfaces, negative, non-functional, regression.
4. Check testability on the assigned stand (flags/migrations/data/stubs/access), mark `stand-ready=Y/N` with a reason.
5. Cross-check against existing cases, mark `existing/update/new`, no duplicates.
6. Create `<KEY>-testcase-pipeline\<KEY>-coverage.md` from the `test-coverage-planner/reference/coverage-matrix-template.md` template.
7. Return: coverage summary by dimension, P0/P1, blocked, residual gaps, path to the matrix.
Do not write test cases and do not change the test-case system at this step.
