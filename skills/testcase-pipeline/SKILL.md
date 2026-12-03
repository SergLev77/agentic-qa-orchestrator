---
name: testcase-pipeline
description: >-
  Automatic pipeline for creating/editing test cases in any test-case system
  : context → coverage → writing by test-writer →
  validation → refactoring → review. Use when asked "write tests", "create
  test cases", "run the test chain", "update tests TASK-*", "make tests
  from the spec", "check test cases". Trigger keywords: тест-кейсы, цепочка,
  пайплайн, pipeline, TASK-, ТЗ, ревью тестов, валидация тестов.
---

## Which skill when (choose without guessing)

Three skills are easy to confuse. The selection rule is by the verb:

| Request | Skill |
|---|---|
| "write/create/update test cases", "run the pipeline", "make tests from the spec" | **testcase-pipeline** (this one) |
| "which endpoint / entity type / how to attach an attachment / API gotchas" | `testcase-authoring` (API reference, does not write cases) |
| "check/repair existing cases", "find outdated SQL", "audit a section" | `testcase-audit` |

Do not load all three at once: choose one by the table. If the task is mixed (write cases and check API fields), start with this skill and open `testcase-authoring` narrowly for the specific API question.

# Pipeline: a chain of 5 phases (mandatory order)

Launch: "write/create/update tests for <TASK-XXXX>", "run the test chain", "make tests from the spec".
The skill runs the work SEQUENTIALLY through the phases. Each phase produces an artifact in `features/<KEY>/<KEY>-testcase-pipeline/` (the folder is created in phase 0). You cannot move to the next phase until the artifact is obtained and the previous phase's gate is passed.

## Rule #0: read the sources of truth first
Before any work:
1. `reference/testcase-rules.md`: test-case formatting (source of truth). Read IN FULL.
2. `reference/template.md`: the PRE/steps/SQL/HTML skeleton.
3. `reference/writer-brief-template.md`: a concise brief for `test-writer` (scope, COV, style, domain, validation).
4. The `test-coverage-planner` skill: for phase 0.5: dimensions, matrix, deduplication.
5. Test-design rules from the team knowledge base (equivalence, boundaries, states, inversion, etc.).
If the rule files contradict this skill, the files take priority.

## Phases

| Phase | File | Input | Output (artifact) | Gate |
|---|---|---|---|---|
| 0 Context | `phases/00-context.md` | TASK-<n>, spec | `<KEY>-context.md`, section map, risk list | context gathered, risks listed |
| 0.5 Coverage | `phases/00-5-coverage.md` | context, MR/code, domain | `<KEY>-coverage.md` (matrix) | all ACs/changed code reflected; P0/P1 covered or accepted risk |
| 1 Writing | `phases/01-write.md` | coverage + writer brief | `<KEY>-test-cases.json` + validation report (via `test-writer`) | JSON valid, each case covers `COV-*`, P0/P1 not missed |
| 2 Validation | `phases/02-validate.md` | JSON + coverage | `<KEY>-validation-report.md` | 0 blockers, traceability case ↔ COV ↔ AC |
| 3 Refactoring | `phases/03-refactor.md` | report | updated cases + entry in context | encoding checked |
| 4 Review | `phases/04-review.md` | cases + coverage | `<KEY>-review-report.md` | verdict "ready/needs work", P0/P1 covered |

## How to execute (auto chain)
1. Determine `<KEY>` (e.g. TASK-13954) from the request; if not set, ask.
2. Read `phases/00-context.md` ... `phases/04-review.md`; for phase 0.5, the `test-coverage-planner` skill.
3. Execute strictly in order. At each gate, report briefly and continue WITHOUT a separate user request.
4. Phase 1: the main agent assembles `features/<KEY>/<KEY>-writer-brief.md` and delegates writing to the **`test-writer`** subagent; it does not write cases itself (fallback ≤3 cases).
5. Phase 3 (refactoring) → immediately phase 4 (review) automatically.
6. Update `<KEY>-context.md` along the way (results, DB/log specifics, coverage/blocked).

## Antipatterns (forbidden)
- Publishing tests to the test-case system before phase 2 is complete.
- Skipping validation "to go faster".
- Writing cases without a coverage matrix and without linking to AC/`COV-*`.
- Writing more than 3 cases in the main agent instead of `test-writer` (context mouth).
- Passing `test-writer` raw cases, the full spec or logs instead of a brief.
- Editing a test via delete+create (breaks identity/history/links in plans).
- A variable `{...}` in SQL without a separate step that obtains it.
- Hardcoding real object identifiers instead of placeholders.
- Non-Latin text in the `.ps1` body (keep `.ps1` ASCII-only, text in UTF-8 `.json`).

Base directory: the skill lives in this folder; phase paths are relative to it (`phases/`, `reference/`).
