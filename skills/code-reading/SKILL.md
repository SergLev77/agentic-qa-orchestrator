---
name: code-reading
description: >-
  Use when analyzing a GitLab MR or feature link for <PRODUCT> / <CORE> / <QUEUE> /
  <SHOP>: what changed, how it works, impact/regression surface, QA focus.
  Read-only protocol with glab commands, URL parsing, diff/MR handling and
  citation format. Trigger keywords: GitLab, MR, merge request, diff, код,
  реализация, что изменилось, ветка, commit, impact, регресс, YR-.
---

# <PRODUCT> code reading: read-only MR and code review

Purpose: replace manual reading of a large MR in the main agent with a focused review with citations.
The source of truth is **the current code in GitLab** (not a local unpacked copy). Always record the branch and SHA.

## When to use
- The user gave a link to a GitLab MR or a feature with an MR.
- Questions: "how is it implemented", "where in the code", "why does it work this way", "what changed", "what will it affect", "what to test".
- You need to link changes to DB/API/jobs/UI and assess regression.

Do not use: a question only about a DB field/logs (→ `knowledge`), reading a single file, writing test cases (→ `testcase-pipeline`).

## Repository map
| Repository | project id | default branch | URL path |
|---|---:|---|---|
| <CORE> | <PROJECT_ID_CORE> | `dev` | `<CORE_REPO>` |
| <QUEUE_REPO> | <PROJECT_ID_QUEUE> | `master` | `<QUEUE_REPO>` |
| Unknown | - | - | `projects?search=<name>` |

`glab`: `~\AppData\Local\Programs\glab\glab.exe`
Always: `--hostname gitlab.example.internal`, otherwise it goes to gitlab.com.

## Parsing the link
### MR URL
`https://gitlab.example.internal/<group>/<project>/-/merge_requests/<iid>`
```powershell
$url = "https://gitlab.example.internal/<CORE_REPO>/-/merge_requests/2117"
if ($url -match '^https://gitlab\.example\.internal/(?<path>.+?)/-/merge_requests/(?<iid>\d+)') {
  $proj = [uri]::EscapeDataString($matches['path'])   # <CORE_REPO_ENCODED>
  $iid  = $matches['iid']
}
```
### Feature/Jira without an MR
Search for the MR by key (title/description), then the branch:
```powershell
& $glab api --hostname gitlab.example.internal "projects/<PROJECT_ID_CORE>/merge_requests?search=TASK-16352&state=all&per_page=10"
& $glab api --hostname gitlab.example.internal "projects/<PROJECT_ID_CORE>/repository/branches?search=TASK-16352&per_page=20"
```
If there are several, take the open one against `dev`, the freshest by `updated_at`; record the assumption.

## Commands (PowerShell)
Save heavy JSON to temp and parse it with a script, do not print it in full.
```powershell
$glab = "~\AppData\Local\Programs\glab\glab.exe"
$tmp  = "~~1.LEV\AppData\Local\Temp\opencode"
$proj = "<CORE_REPO_ENCODED>"
$iid  = "2117"
```
- **MR metadata:** `projects/$proj/merge_requests/$iid`
- **Diff (main):** `projects/$proj/merge_requests/$iid/diffs?per_page=100&page=1`
  - if 100 files came back, request `page=2` and so on;
  - fallback: `.../changes` (old endpoint, returns `changes[]`);
  - `too_large=true`/`collapsed=true` → the diff is empty, read the whole file by `ref=<sha>`.
- **MR commits:** `projects/$proj/merge_requests/$iid/commits`
- **Discussions:** `projects/$proj/merge_requests/$iid/discussions?per_page=100`
- **Pipeline (if needed):** `projects/$proj/merge_requests/$iid/pipelines`
- **File by SHA:** `projects/$proj/repository/files/<path-urlencoded>/raw?ref=<sha>`
- **Tree:** `projects/$proj/repository/tree?ref=<sha>&path=<dir>&per_page=100`
- **Compare:** `projects/$proj/repository/compare?from=<target_sha>&to=<source_sha>`
- **Code search:** `projects/$proj/search?scope=blobs&search=<term>&ref=<sha>&per_page=20`
  - the response contains the full `data` of every file → pick only `path`, `startline`, `filename`, `ref`; do not print `data`.

All calls: `& $glab api --hostname gitlab.example.internal "<endpoint>" 2>$null`.
`2>$null` silences only the update banner; on an error check `$LASTEXITCODE` and the exception text.

## MR review protocol
1. **Metadata:** title, description, state, source/target branch, `sha`, `diff_refs`, author, web_url.
   - For a merged MR with a deleted branch use the `sha` from the MR; `/diffs` keeps working.
2. **Files:** group `new_path` by layer. Cut off `generated_file=true`, lock files, locales, mass renames. Priority:
   - API/controllers/contracts/DTO;
   - handlers/services/domain;
   - SQL/SP/migrations/schema;
   - jobs/bus/Kafka consumers/producers;
   - config/feature flags;
   - UI (views/viewmodels);
   - tests.
3. **Diff:** read the hunks of key files. For each important file open the full file by `ref=<sha>` around the changed lines, the hunk often hides context.
4. **Commits/discussions:** find the reason for the decision, known limitations, TODO, "temporary", "later", "not for prod".
5. **Impact:** for each changed symbol/table/endpoint/job check:
   - who calls/consumes it (search by name);
   - whether there is a migration/backfill/default/nullability;
   - whether the API/bus contract changes (fields, types, error codes);
   - whether there is a feature flag and its default;
   - backward compatibility with old clients/data;
   - logs/metrics/errors.
6. **Tests:** what was added/changed; which risks are not covered. Do not write test cases, only the QA focus.
7. **Answer:** in the format below, with `path:line @ sha`.

## QA focus (what to think about)
- **API:** new/changed endpoints, validation, response codes, error localization, `api-version`.
- **DB:** migrations, SP, columns, indexes, defaults, backfill, nullable, old data.
- **Jobs/bus:** new handler, retry, idempotency, message format, dead letters.
- **UI:** tabs/fields/debounce/saving, loading/error states.
- **Config/flags:** default, rollout, disabled flag.
- **Compatibility:** old client, old format, reprocessing.
- **Observability:** new exceptions, log fields, metrics.

## Code attribution: blame down to the commit and task (mandatory when analyzing an error)
If you are analyzing an error/regression, not just an MR: after "where it fails" always go down to "who and when introduced it".
1. From the stack trace take the file and line where the exception is actually thrown, and the file of the calling code.
2. History and blame:
   - local clone: `git log -p --follow -- <file>`, `git blame -L <from>,<to> -- <file>`, `git show <sha>`;
   - without a clone (there are no local clones in this environment, this is the main path): `glab api --hostname gitlab.example.internal "projects/<id>/repository/commits?path=<urlencoded>&ref_name=<branch>&per_page=10"` and `.../repository/files/<urlencoded>/blame?ref=<branch>`. Blame is an array `{commit, lines}`: `commit.id` (sha), `commit.message` (there `[YR-xxxxx]`), `commit.author_name`, `commit.committed_date`.
3. From the commit title take `[YR-xxxxx]`, open the task/MR, check the diff: this specific change introduces the defect.
4. In the answer write `sha` + date + author + task key + `path:line`. Phrases like "it has always been this way" and "both places look correct" are not a conclusion, but a signal to go into blame.
5. Explain the trigger: why it did not fail before (which release enabled the path), and check neighboring commits on the same files.

## Answer format
```
**Result:** 1-2 lines.
**What changed:** 3-7 points by layer, without retelling every file.
**How it works:** 3-8 points, each with a `path:line @ sha` reference.
**Impact and risks:** migrations, contracts, flags, compatibility, side effects.
**QA focus:** 3-7 points: what/where to test, data, logs/tables.
**References:** MR !<iid>; key `path:line @ sha`.
**Not verified:** truncated diff, too_large, no access, branch not found.
```
10-20 lines, maximum 30. Code: maximum 1 fragment of ≤10 lines. Minimum 3 references from the MR review.

## Saving the review into the task context
After the analysis save a condensed review to `~\Documents\qa-project\features\<KEY>\<KEY>-context.md`.
- **KEY:** the first `YR-\d+` from the MR title/description/source branch; if none, `MR-<iid>`.
- Create the folder `features\<KEY>`, write the body to `features\<KEY>\.mr-<iid>-body.md`.
- Run:
```powershell
python "~\Documents\qa-project\tools\save-mr-context.py" `
  --key "<KEY>" --url "<MR URL>" --title "<title>" --state "<state>" `
  --source "<source>" --target "<target>" --sha "<sha>" --author "<author>" `
  --body-file "~\Documents\qa-project\features\<KEY>\.mr-<iid>-body.md" --delete-body
```
- The script creates the context/metadata, updates the `<!-- MR-CONTEXT:<url> -->` block idempotently, and deletes the body.
- In the context: only the condensed review and references, without the full diff and secrets.
- This is the **only** allowed write; do not change code or GitLab. If the write failed, return the analysis and "Context: not saved (<reason>)".

## Limitations
- Read-only for code and GitLab: no edit/push/merge/MR comments/pipeline restarts.
- The only exception is appending to `features/<KEY>/<KEY>-context.md`.
- Do not print secrets, tokens, `.env`, private keys.
- Do not clone the repository or read it in full.
- Do not invent files/lines/endpoints/tables. No access, say so plainly.
- Do not touch the prod DB.
