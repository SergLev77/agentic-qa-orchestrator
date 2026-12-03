---
name: access-verify
description: Verifies access to all external sources with one read-only call each and returns a "source / reachable / how verified / what is missing" table. System-neutral: not tied to a specific test-case system or tracker. Use when asked to "verify access", "doctor", "self-check", "is everything connected", after onboarding. Do not use to change data - read only.
---

# Access verification (doctor)

Goal: prove with a fact that the agent sees each source, not that it is written about it. Read only, change nothing.

1. Read `docs/access-matrix.md`. Take from it the list of sources that should be configured. If the file is missing - take the sources from `AGENTS.md`.
2. For each configured source make **one** read-only call:
   - task tracker - fetch one task by a known key;
   - documentation - read one page by id;
   - test-case system (any) - project list or one case;
   - DB (test stand) - `SELECT 1` and one `TOP 1`/`LIMIT 1` row; prod - `SELECT 1` only;
   - logs - one latest event by filter;
   - VCS - auth status (`glab auth status` / `gh auth status`) or one MR;
   - k8s - `kubectl get pods` in the test context;
   - browser - open one page.
3. For a source that is not configured, do not invent: fill the row as "not configured" with the reason.
4. Fix and change nothing. Report only.
5. Output the table:

```
| Source | Reachable | How verified | What is missing |
|---|---|---|---|
| ...    | yes/no    | command/call | ...             |
```

6. At the end - a short list of what the human must finish (log in, issue a token, grant permissions). Stop.

Rules: read-only; do not print secrets; one call per source, no guessing variants.
