---
name: agent-onboarding
description: Deploys this configuration for a new user or on a new machine and brings it to a working state. Use when asked to "install the agents", "onboarding", "deploy the config", "connect MCP", "set up access to the DB/logs/specs/test cases". Do not use for a one-off edit of a single file - that is a normal task.
---

# Agent onboarding

Goal: after the skill the agent can reach the tracker, documentation, test-case system, DB, logs, VCS, k8s and the browser, and this is verified, not claimed.

Do the steps one at a time. Where a human is needed (login, token, 2FA), stop and ask instead of guessing.

1. **Read `docs/onboarding.md` and `docs/security.md`.** If the files are missing - say so and stop.
2. **Lay out the files** into `~/.config/opencode/` (AGENTS.md, opencode.jsonc, agent/, skills/, command/, plugin/). Show the list of what is missing.
3. **Create layer B (required).** Without it the agent cannot verify anything. Run `bootstrap/new-workspace.ps1` (or `.sh`) to create `~/Documents/qa-project/` with templates, then ask the human for stands/servers and fill `core/STANDS.md` and `core/knowledge-index.md`. Details: `bootstrap/README.md`.
4. **Model provider:** check `opencode.jsonc` that the provider and `baseURL` are not placeholders. If they are placeholders - ask for real values.
5. **Secrets:** check that tokens are not in files but in env/store. Do not print values. If something is missing - say which variable to create.
6. **MCP/CLI:** for each source from `docs/access-matrix.md` confirm the method (MCP or CLI) and that the server is enabled. Suggest disabling extra servers.
7. **Verification:** run the `access-verify` skill. It gives a "source / reachable / how verified / what is missing" table.
8. **Result:** show the table and the list of what the human must finish by hand (login, tokens, permissions). Stop.

Expected result of step 7: a successful read-only call for each configured source. If a source is not configured - a row with the reason, not "probably works".
