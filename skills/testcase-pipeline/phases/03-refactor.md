# Phase 3 - Refactoring and publishing

Goal: fix the defects found in phase 2 and (if the cases are new) create/update them in the test-case system.

## Rules
- **Fix locally first** in `<KEY>-test-cases.json`, then publish.
- If after phase 2 there are >3 blockers/edits - send `test-writer` one targeted fix request with the unresolved from the validation report; do not rewrite everything in the main agent.
- **Publishing to the test-case system is a write action:** only after validation passes and with explicit permission (see the L3 policy), with a script like `testcase-apply-patches`, not by hand.
- Creation - via your system's API (address, auth, mandatory fields - from `testcase-authoring`).
- **Editing an existing test - update with the full object only**, NOT delete+create. The mandatory update fields - per the system docs (often include attachments even if empty).
- **Encoding:** keep `.ps1` ASCII-only; non-Latin text in UTF-8 `.json`.
  Sending: UTF-8 bytes + `Content-Type: application/json; charset=utf-8`.
- **After each write** re-read the object and check the text is not truncated and not mojibake - by character codes in the raw JSON file, NOT via the console.

## Artifacts
- Updated cases in the system (identifiers preserved).
- An entry in `<KEY>-context.md`: what was created/changed, case ids, results.
- A list of edits in `<KEY>-review-report.md` (phase 4 will extend it).

## Gate
All edits applied and re-read; encoding checked by character codes; the result recorded in context.
