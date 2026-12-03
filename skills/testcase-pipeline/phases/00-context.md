# Phase 0 - Context

Goal: gather everything needed to write tests, invent nothing.

## Steps
1. **Determine `<KEY>`** (TASK-<n>). Put pipeline artifacts into the subfolder `features/<KEY>/<KEY>-testcase-pipeline/`. The context file `<KEY>-context.md` lives in the root `features/<KEY>/` - update exactly that one.
2. **Tracker:** read the task by key via your tracker's API (token from env). Write down: essence, feature, the existing test plan.
3. **Requirements:** find related pages in the knowledge base/wiki (Confluence/Notion/...) and read them by id.
4. **Code/branch from VCS:** via CLI (`glab`/`gh`) or API read the current branch (`dev`/actual), NOT a local unpacked copy. If there is an MR/feature link - call the `code` subagent (`code-reading` skill): impact, changed files/contracts/migrations/flags.
5. **Where to write cases:** open the section map from the team knowledge base and determine the section/folder for the feature. If there is no map - determine the section by the team's agreed rule. Do not write to historical/archived folders.
   - Reading a section and creating a folder - via your test-case system's API (address, auth and format from `testcase-authoring`).
6. **Risks:** make a list of risks/checkable scenarios (from the spec, code, past bugs from the error registry). This is the input for phase 0.5.

## Artifacts
- `<KEY>-context.md` (in the root `features/<KEY>/`) - metadata (task, branch, section, stand) + feature essence + risk list.
- In the output: section id, links to requirements/MR, risk list.

## Gate
Context gathered; risks listed as one list; the section to write to is known. Otherwise - do not proceed to phase 1.
