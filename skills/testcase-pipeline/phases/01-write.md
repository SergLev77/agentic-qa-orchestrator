# Phase 1 - Writing test cases (main -> test-writer)

Goal: get a set of atomic test cases in JSON, ready for validation/review, **without polluting the main context** with a "wrote -> SQL failed -> fixed" loop.
The isolated subagent **`test-writer`** writes from the brief and coverage matrix. The main agent is the Planner and acceptor.

## Must read FIRST
- `reference/testcase-rules.md` - IN FULL (the source of truth for formatting).
- `reference/template.md` - the single test-case skeleton (PRE/steps/SQL/HTML structure).
- `reference/examples.md` - anonymized examples (different data, one template).
- Style Blueprint - `reference/testcase-rules.md`, the "Step style" section -> "Style Blueprint".
- `<KEY>-testcase-pipeline/<KEY>-coverage.md` - the coverage matrix (phase 0.5).
- The section map from the team knowledge base (if any) - the correct section/folder for the feature.
- `reference/writer-brief-template.md` - the brief template.

## Step 1. The main agent assembles the brief
Create `features/<KEY>/<KEY>-writer-brief.md` from the template:
- scope (in/out), section, test plan;
- coverage contract: a `COV-*` table with priorities, expected, existing/new, ready-on-stand;
- impact from `code`;
- style brief (10-15 rules, not the whole case catalog);
- domain/data/playbook 1-2;
- validation commands;
- output contract and open questions.
The brief is a compressed contract, not a copy of the spec.

## Step 2. Delegate to `test-writer`
Launch the `test-writer` subagent (the `task` tool) with the prompt:
> Read `features/<KEY>/<KEY>-writer-brief.md` and `<KEY>-testcase-pipeline/<KEY>-coverage.md`.
> Write cases only by `COV-*`, in the style of `reference/testcase-rules.md` -> Style Blueprint, per `reference/template.md`.
> Generate SQL and run the validator on the stand from the brief; read-only - only if there are params.
> Bring to COMPILE_OK and no orphan variables. Iteration limit 5.
> Save `<KEY>-test-cases.json` and `<KEY>-validation-report.md`; do not write to the test-case system.
> Return only the result: N cases, COV X/Y, COMPILE_OK X/Y, unresolved, paths.

Do not pass raw cases, the full spec and logs. Only paths + constraints.

## Step 3. Acceptance by the main agent
- Read the result, JSON and validation report (not the whole log - only unresolved).
- Check: every `COV-*` is closed or accepted/blocked; P0/P1 not skipped; no orphan cases.
- Check the style against `template.md`/Style Blueprint; no real identifiers.
- If there are blockers - return **one targeted fix request** to `test-writer` (do not rewrite everything yourself). Maximum 2 rounds.
- If the subagent is unavailable and cases <= 3 - you may write them yourself by the same rules; otherwise do not start without `test-writer`.

## Formatting rules (summary, priority is testcase-rules.md)
1. Title: `<AREA> <What?> when <condition on which object?>`. No internal codes like W1/TC001.
   If parameterized - mark "(parameterized test)".
2. State/priority/estimate per team policy; link to the task + a link attribute.
3. PRE: either "Open **any object** on the test environment" (no SQL needed),
   or "Find ... **an active object** that has ..." + an SQL block. ER: "**Found and opened** `<Object_1>`".
4. One step = one action; verb in the infinitive; do not glue actions together.
5. **Every variable `{...}` in SQL/steps is produced by a separate step BEFORE use.**
6. A DB check -> mandatory SQL in the step, placeholders, environment "on the test DB".
7. Objects are anonymized (`<Object_1>`, `{ObjectCode}`), do not expose real identifiers.
8. Shared steps - via a reference to a shared step, do NOT retype manually.
   Order in PRE: first a simple descriptive step, then the shared step.
9. Do not inflate coverage; one case - one risk.
10. Style: "In less than 1 second ...", "Wait more than 1.5 seconds after input",
    "switch to **any other** tab", "enter **any text. For example: "..."**".
11. HTML: paragraph/bold/list/code block; exact CSS classes depend on your system's editor.
    Inside SQL escape `& < >` as `&lt; &gt; &amp;`.

## Artifact
- `features/<KEY>/<KEY>-writer-brief.md` - input for the writer.
- `<KEY>-testcase-pipeline/<KEY>-test-cases.json` - array of cases in UTF-8, with your system's mandatory fields
  (entity type, project, section, title, state, priority, estimate, attributes, tags, links, steps).
- `<KEY>-testcase-pipeline/<KEY>-validation-report.md` - COV->case, checks, unresolved.
- Non-Latin text only in JSON/MD (UTF-8), NOT in `.ps1`.

## Gate
The case structure matches `reference/template.md`; each case closes a `COV-*` row and every P0/P1 has a case or accepted risk; each `{...}` is produced by a step; SQL is valid (COMPILE_OK) or unresolved is explicitly flagged; examples are not copied verbatim.
JSON is syntactically valid; non-Latin text is intact (check the file, not the console); tests are NOT yet sent to the test-case system.
