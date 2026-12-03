# Phase 4 - Review report and test plan

Goal: a final report on the cases + a test plan and a prepared text for manual linking in the tracker. Runs automatically after phase 3.

## Steps
1. **Review report** (`<KEY>-review-report.md`):
   - OK What is good
   - Warning Remarks and recommendations (numbered list)
   - Questions to clarify
   - Verdict: "test cases ready / need rework".
2. **Test plan** (mandatory if new tests were created):
   - Create a test plan via the system API (address/body - from `testcase-authoring`); name `[<KEY>] <feature name>`.
   - Add tests: the method usually **REPLACES** the composition - send the full list of internal ids in one call. Exclude deleted ones.
   - Verify with a final read/summary (number of tests).
   - Start/complete a run - via the system API (a New->Completed jump is usually forbidden).
   - Test statuses (Passed/Failed) are often not set via the public API - only manually in the UI.
3. **Tracker link (manual linking):** prepare a ready text/identifier for linking, without writing anything to the tracker:
   - the value of the `<TEST_PLAN_FIELD>` field = a link to the test plan in your system (clean form, no filters);
   - the task key `<KEY>` it belongs to.
   The tracker is strictly read-only: sending PUT/POST and any writing requests is forbidden. The user links the test plan to the task manually.
4. **Update** `<KEY>-context.md` (results) and, if needed, `test-cards-<KEY>.md`.
5. **Coverage summary:** in the `review-report` add a summary by dimension (AC, changed code, data states, interfaces, negative, non-functional, regression), P0/P1, blocked and residual gaps. Do not claim 100% if there is an accepted risk/blocked.

## Artifacts
- `<KEY>-review-report.md`
- Ready text/identifier for manual test-plan linking in the tracker (the user does the linking)
- Final entry in `<KEY>-context.md`

## Gate
Report issued; coverage summary and residual gaps recorded; test plan created and its composition verified; the user received a ready identifier/text for manual test-plan linking (nothing written to the tracker).
