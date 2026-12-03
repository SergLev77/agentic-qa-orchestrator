# TROUBLESHOOTING: common agent-config failures

Our stack: opencode 1.18.31, provider `example`, models `local-coding-medium` and `coding-large`, MCP via n8n (`remote-mcp`) and `n8n`.

## 1. A deny rule did not apply even though it exists
Order in `permission` matters: the **last matching** line wins. Put the broad rule first, then the narrow one.
```yaml
permission:
  "*": deny
  read: allow
  "remote-mcp_Jira_*": deny
```
If you put `allow` after `deny` for the same pattern, `allow` wins.
Check: `opencode debug agent build`.

## 2. Permissions "are not applied"
The cause is almost always broken YAML in the `agent/*.md` header or a JSON error. With a bad header the agent silently gets default permissions.
Check: `opencode debug agent <name>`. If the agent is not found or permissions are empty, fix the header. Also `opencode debug config`.

## 3. "Tool not visible" after an edit
The config is read once at startup. After changing `opencode.jsonc`, `agent/*.md`, `skills/**`, `plugin/**`, **restart opencode**. The current session keeps running on the old config.

## 4. Secret in the config
A token must not sit in the committed config. Keep it outside the repo, in a local file that is not tracked, and reference it via `{env:NAME}`.
Rule: config in `.gitignore` if it holds keys; keys only via `{env:NAME}` or a separate file; rotate the key if leaked.
Check: `git status` must not show a config file with keys.

## 5. Artifacts scattered
The single place for task context: `qa-project\features\<KEY>\<KEY>-context.md`. Do not create `research-<KEY>.md` and `<KEY>-coverage.md` in the root.
Check: `features\<KEY>\` exists and contains the needed files.

## 6. Main agent does not see Jira/Confluence/GitLab
Symptom: the tool set has no `remote-mcp_Jira_*`; the agent offers to delegate.
Check: `opencode debug agent build`. Fix: remove the `deny` for these patterns from `agent.build.permission`, restart opencode.
Direct MCP access is faster and cheaper than an extra hop; delegate only for large research tasks.

## 7. Cases written without checking the code
Symptom: the case has no `file:line @ sha` links; behavior is taken from the task text.
Rule: first `research`/context and the diff, then cases. Without `research.md` cases are not written.

## 8. Profile rules bloat the session
Symptom: the first `step-finish.input` grows (baseline 38 300 tokens on 2026-11-16), compaction triggers on `overflow`.
Treatment: keep always-on minimal (`AGENTS.md` + one brief), details in `AGENTS-DETAILS.md` and skills, `tool_output` limit 24 000 bytes, large responses to a file.

## 9. Edits do not apply
Check: are you editing the working file, not a `*.bak-*`; did you restart opencode; is there a second config in the project that overrides the global one (`./opencode.json`, `.opencode/opencode.json`).

## 10. Compaction and version
In 1.18.31 compaction settings are `compaction.auto` and `compaction.tail_turns`. The keys `keep.tokens` and `buffer` from v2 docs do not exist here and are ignored.
If compaction cascades, the cause is usually not `tail_turns` but overflow from always-on and large tool results.
