---
name: qa-project-rules
description: >-
  Use when working on ANY <PRODUCT> / <CORE> QA task (Jira YR-*, test cases in
  any test-case system , test plans, reviews of specs, bug reports, IPR/attestation, daily logs,
  SQL against Core/<QUEUE>). Enforces reading the project rule-files FIRST and checking
  them BEFORE answering. Trigger keywords: <PRODUCT>, <CORE>, Core, <QUEUE>, любая система тест-кейсов,
  тест-кейс, тест-план, чек-лист, баг-репорт, ревью ТЗ, ИПР, аттестация, YR-,
  автопроброс, зацепка, hook, тесты.
---

# QA project rules: dispatcher of mandatory files

Goal: the agent does NOT get lazy and applies the rules. **Before answering/acting**, read the needed files from the folder
`~\Documents\qa-project\` (source is `AGENTS.md`, but here with explicit triggers).

## Hard rule #1: read first, then act

Do not answer from memory. For each task type, open the corresponding file and follow it. If a file
contradicts this skill, **the file takes priority**.

**Knowledge navigation:** for any question "how is it structured / where is it stored / what does a field mean / where are the logs / how does the queue work", first open `core\knowledge-index.md` (a "question → file/section" map) or call the `knowledge` subagent (a read-only librarian that answers with `file:line` references). Do not read the whole folder and do not answer from memory.

| Task type (trigger) | MANDATORY to read before work |
|---|---|
| Test cases / test plans (create/edit) | **activate the `testcase-pipeline` skill** + `knowledge\test-management\testcase-rules.md` + `reference/template.md` |
| Test-case audit/repair (outdated SQL, schema drift) | **the `testcase-audit` skill** + `knowledge\test-management\TESTCASE-BATCH-PIPELINE.md` |
| Test preparation, spec review, checklist, coverage | `knowledge\qa\qa-ai-prompt-rules.md`, `knowledge\qa\qa-theory-notes.md`; for the coverage matrix, **the `test-coverage-planner` skill** |
| SQL against Core/<QUEUE> (permissions, cards, autopush, bus, <QUEUE>, Hooks) | `knowledge\domain\sql-cheatsheet.md` |
| Core / <QUEUE> DB structure | `knowledge\domain\db-schema-<CORE>.md`, `knowledge\domain\db-schema-<QUEUE>.md` |
| Card autopush via DB | `knowledge\integrations\queue-autoprocess.md`, `knowledge\integrations\external-b2b-card-requests.md` |
| Any error/anomaly in the logs | `knowledge\domain\known-errors-registry.md` (READ FIRST) |
| IPR / attestation (Confluence pageId 595360593) | `knowledge\team\ipr-rules.md` |
| Management/leadership/competency assessment | `manager-qualities.md` |
| Communication with the manager, feedback, escalation | `manager-1on1-prep.md`, `manager-1on1-cheatsheet.md`, `manager-relationship-memo.md` |
| Reaching out/asking a person (build rapport) | `knowledge\team\people-influence-psychology.md` |
| <PRODUCT>/<SHOP> API | `knowledge\integrations\api-and-store.md` |
| New task (Jira key/URL) | create `<KEY>-context.md` following the `TASK-15593-context.md` example |
| Question/bug from a Mattermost channel (**self-learning**) | `knowledge\domain\known-errors-registry.md` (including the section "How to run the analysis of ANY question from the channel") → after the analysis ADD the lesson to the registry |
| "start a day/log" in Obsidian | the rule in `AGENTS.md` (copy of the previous day, WITHOUT Jira) |

## Hard rule #1.5: self-learning on every analysis

Any question from a channel (Mattermost `rd-team/pl` and others), any bug the user reports, is a **new lesson**.
After the analysis, MANDATORY:
1. create/update `*-context.md` for the object/ticket;
2. **add/update a row in `knowledge\domain\tasks-index.md`** (Jira/ID, topic tags, stand, artifacts);
3. **add a marker section to `knowledge\domain\known-errors-registry.md`** (symptom/markers → cause → where to look → what to do),
   so that next time it can be localized in a minute;
4. if a data anomaly/a bug candidate arises, mark "check separately" + propose a YR ticket.
5. If the lesson is **general** (schema/field/error/SQL pattern), "promote" it to a canonical file (`db-schema-*`, `knowledge\domain\card-fields-map.md`, `knowledge\domain\known-errors-registry.md`, `knowledge\domain\sql-cheatsheet.md`, `knowledge\integrations\queue-autoprocess.md`), rather than leaving it only in the task context.

Rely on already accumulated lessons (MSDTC, Core thick client, <SHOP> hooks) BEFORE diving into code.
Verify facts on prod (`db-prod-01`, SELECT) and in the current GitLab code, do not take the complaint's wording at face value
("disappears"/"does not work" may be normal behavior, then say so directly).

## Hard rule #2: task context file

For any new task (Jira key, URL, description), **immediately** create `~\Documents\qa-project\<KEY>-context.md`
and **update it along the way** (results, DB/log specifics). This is memory between chats.

## Hard rule #3: truth is prod, current code is GitLab

- Behavior history: only the **prod DB `db-prod-01`** (SELECT only). Test stands ≠ proof.
- Code behavior: the **current branch in GitLab** (`glab`, host `gitlab.example.internal`), not a local checkout.
- A feature is tested **on the stand where the MR branch was rolled out** (an image with the sha of the MR head). Status `opened` / "not merged into dev" is not a defect and not a reason to wait for a merge. Comparison with `dev` only explains a discrepancy, it does not issue a verdict.

## Hard rule #4: self-check before the final answer

Before sending an answer on a QA task, ask yourself 3 questions and, if even one is "no", finish the work:
1. Have I read the needed file(s) from the table above?
2. Have I updated `<KEY>-context.md` (if this is a task with a Jira key)?
3. Does the task have an action that must be **actually** performed (SQL/log/API/review), not just "assumed"?

## Antipatterns (forbidden)

- Answering about test cases without reading `knowledge\test-management\testcase-rules.md`.
- Writing SQL without checking `knowledge\domain\sql-cheatsheet.md` and the DB structure.
- Drawing a conclusion about system behavior from a test stand.
- Forgetting to create/update `<KEY>-context.md`.
- Secrets (tokens/passwords): do not print to chat.
