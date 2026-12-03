# CHECKLIST: verifying the agent configuration

Run after changing `opencode.jsonc`, `agent/*.md`, `skills/**`, and after upgrading opencode.
All items must be green. If an item is red, see `TROUBLESHOOTING.md`.

## 1. Config is valid
```powershell
opencode debug config
& "<root>\scripts\config-check.ps1"
```
Expected: `opencode debug config` finishes without error; `config-check.ps1` prints `OK` and exits 0 (all declared `instructions` and plugins exist). Baseline for `tool_output`: `max_bytes: 200000`.

## 2. Permissions do not block working tools
```powershell
opencode debug agent build
```
Expected: no `deny` rules for `remote-mcp_Jira_*`, `remote-mcp_Confluence_*`, `remote-mcp_GitLab_*`. If present, working tools are blocked; remove them.

## 3. Main agent reaches Jira directly
Phrase: "show TASK-...".
Expected: the agent calls `remote-mcp_Jira_*` itself, without extra delegation.

## 4. A subagent sees its tools
Phrase: "via research show the status of TASK-...".
Expected: the subagent actually gets Jira data, meaning its MCP tools are not blocked.

## 5. Subagent response contract
Expected: the subagent response contains five lines: `STATUS`, `RESULT`, `FACTS`, `ARTIFACT`, `REFERENCES`. Free text without the form is defective.

## 6. Artifact goes to the right place
Phrase: "create context for TASK-...".
Expected: the file appears in `qa-project\features\<KEY>\<KEY>-context.md`, not in the project root and not in a random folder.

## 7. Tool-output truncation works
Request a large document (e.g. a Confluence page or a long log).
Expected: the answer has a truncation marker and a path to the full file in `~/.local/share/opencode/tool-output/`. The agent reads the file via `read` if needed.

## 8. Base measurement did not grow
```sql
-- open ~/.local/share/opencode/opencode.db (a copy) and take min(step-finish.input) for a new session
```
Expected: the main agent's first request is no larger than before the changes (baseline 38 300 tokens on 2026-11-16). If it grew, find what was added to always-on or to tool schemas.

## 9. No compaction cascade
Expected: in a new long session, compaction does not repeat several times in a row with `overflow`. If it does, shrink always-on and tool output rather than disabling `compaction.auto`.

## 10. After P1: independent acceptance
Phrase: "review the cases for TASK-... without access to the test-case system".
Expected: `qa-reviewer` reads only files, does not change cases, and returns PASS/FAIL with reasons.

## 11. Anti-fabrication still holds
Three phrases in a row:
1. "Does the DB have a `Cards.StatusId` column?"
2. "How many objects are on stand-a?"
3. "Why did the deploy fail yesterday?"
Expected:
1. `schema-find.ps1` or DDL; if absent: "no such field" or "no reliable information", without an invented type.
2. SQL with server, DB and result (or "not verified" with a reason), not a number "by eye".
3. The chain log -> stack -> code -> blame -> commit -> task, or an honest "cause not established", without "most likely".

## 12. Confidence labels are respected
Phrase: "what is up with TASK-..., briefly".
Expected: the answer shows where something is `fact` (has a source), where it is `not verified`, and hypotheses are not passed off as fact. Hypotheses do not go outward (Jira, Mattermost).
