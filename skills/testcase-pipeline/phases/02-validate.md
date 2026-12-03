# Phase 2 - Test-case validation (2 layers)

Goal: catch structural and semantic errors before publishing to the test-case system. Do NOT publish in this phase.

## Layer A - machine checks (on `<KEY>-test-cases.json`)
- [ ] Every case has your system's API mandatory fields (entity type, project, section,
      title, state, priority, estimate (>0), attributes, tags, links, steps).
- [ ] `name` matches the area format; no internal numbering W1/W2/TC001.
- [ ] No real object identifiers (only `<Object_N>` / `{ObjectCode}`).
- [ ] Every variable `{...}` in SQL/steps is produced by a separate step BEFORE use.
- [ ] SQL steps with a DB check contain placeholders and an anonymized environment ("on the test DB").
- [ ] HTML is correct; inside SQL `& < >` are escaped (`&lt; &gt; &amp;`).
- [ ] Shared steps are passed via a reference, not retyped manually.
- [ ] PRE order: a simple step before the shared step.
- [ ] **Traceability:** every case is mapped to a `COV-*` row; no cases outside the matrix; P0/P1 rows have a case or accepted risk; blocked rows are not invented.
- [ ] **`<KEY>-validation-report.md` checked:** SQL COMPILE_OK, unresolved empty or explicitly flagged, `COV-* -> case` mapping complete.

## Layer B - semantic check
> You are an experienced Senior QA Engineer, an expert in manual testing. Perform an expert review of the test cases.
> Check: structure (title/PRE/steps/ER/priority/state/link), atomicity,
> reproducibility and unambiguity, presence of positives/negatives/edge, error messages,
> compliance with `testcase-rules.md`. Format: OK What is good / Warning Remarks (numbered) / Questions / Verdict.
> Do not rewrite the cases fully - analysis only.

## Artifact
- `<KEY>-testcase-pipeline/<KEY>-validation-report.md`:
  a table "Case # | layer | level (blocker/warning) | what is violated | how to fix".

## Gate
0 blockers - proceed to phase 3 (only targeted warnings) OR
blockers are explicitly handed to the user for a decision. Without this, do not publish to the test-case system.
