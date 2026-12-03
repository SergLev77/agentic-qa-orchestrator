---
name: k8s-debug
description: >-
  Read-only Kubernetes diagnostics for <PRODUCT> / <CORE> test environments.
  Use when a pod is Pending, CrashLoopBackOff, ImagePullBackOff, Evicted, not
  ready, or a deployment has no ready replicas. Trigger keywords: k8s,
  kubernetes, pod, deploy, deployment, CrashLoopBackOff, ImagePullBackOff,
  Pending, Evicted, probe, rollout, stand-b, staging.
---

# k8s-debug

**Purpose:** quickly understand why a pod/deployment in the test environment is not working and return a short diagnosis with evidence. Read only.

## Hard rules
- Test contexts only: `<CORE>-staging`, `<SHOP>-staging` and future `*-staging` / `*-test` / `*-dev`.
- **Prod is forbidden:** `*prod*` is rejected by the wrapper. Do not ask for it and do not try.
- Only the wrapper `~\Documents\qa-project\scripts\k8s-query.ps1`.
- **No raw `kubectl`**, `exec`, `delete`, `scale`, `apply`, `patch`, `port-forward`, reading secrets.
- **No restart** at this level. If a restart is needed - return the exact command and the risk; a human decides.
- Logs may contain PII/secrets: do not print in full, use `-Lines 80`, key lines; redaction is already on.

## Contexts and namespaces
| Context | Default namespace |
|---|---|
| `<CORE>-staging` | `<CORE_NAMESPACE>` |
| `<SHOP>-staging` | `<SHOP_NAMESPACE>` |

## Environments (`-Env`)
`stand-a`, `stand-b`, `stand-c`, `stand-d`, `stand-e`, `stand-f`, `stand-g`, `stand-h`, `stand-i`, `stand-j`, `staging`.
`-Env all` - no filter. Filter by the `-<env>` occurrence in the resource name.

## Wrapper commands
```powershell
& "~\Documents\qa-project\scripts\k8s-query.ps1" health -Env stand-b -SinceMinutes 60
& "...\k8s-query.ps1" pods -Env stand-b -Json
& "...\k8s-query.ps1" pod -Name <pod>
& "...\k8s-query.ps1" logs -Name <pod> -Previous -Lines 80
& "...\k8s-query.ps1" events -Env stand-b -Type Warning -SinceMinutes 30
& "...\k8s-query.ps1" deploy -Env stand-b
& "...\k8s-query.ps1" deployment -Name <deploy>
& "...\k8s-query.ps1" history -Name <deploy>
& "...\k8s-query.ps1" rollout -Name <deploy>
& "...\k8s-query.ps1" top -Env stand-b
& "...\k8s-query.ps1" contexts
```
For `<SHOP>-staging`: `-Context <SHOP>-staging -Namespace <SHOP_NAMESPACE>`.

## Diagnostic route
1. **Overall background:** `health -Env <env> -SinceMinutes 60` - what is already hurting.
2. **Specific pod:** `pod -Name <pod>` -> `logs -Name <pod> -Previous -Lines 80` -> `events -Env <env> -Type Warning -SinceMinutes 30`.
3. **Deployment:** `deployment -Name <deploy>` -> `history` -> `rollout` (status only).
4. **Resources:** `top -Env <env>`; if there are no metrics - do not treat that as a cause.
5. **Application:** if the pod is Running but not ready / errors in logs - cross-check with NLog/ES via the `db-and-errors` skill.
6. **Verdict:** symptom -> evidence -> likely cause -> safe next step.

## Quick decision tree
- `Pending` -> events: resources, node selector/taints, PVC, quota.
- `ImagePullBackOff` / `ErrImagePull` -> exact image/tag, registry, imagePullSecret; `NotFound` = the tag is not published/deleted.
- `CrashLoopBackOff` -> `logs --previous`, exit code, OOMKilled, probe, missing config/secret, dependency.
- `Evicted` -> node pressure, limits.
- `Running` but `0/1` -> readiness/liveness, app start, dependencies.
- `Deployment 0/N` -> image, events, probes, quota; `Available=True` with `Progressing=False` - look at conditions and events.
- `Succeeded` job pod - not a problem.

## Response format
```text
**Result:** 1-2 lines.
**Symptom:** what exactly is wrong.
**Evidence:** 2-5 facts (pod/status/restarts/event/log), no dumps.
**Likely cause:** main + alternatives.
**What to do:** safe steps; if a restart is needed - the exact command and the risk, but do not execute.
**Need confirmation:** yes/no and why.
```

## Level 2: actions with confirmation
Test contexts and namespace `<CORE_NAMESPACE>` / `<SHOP_NAMESPACE>` only. Prod is forbidden.

```powershell
& "...\k8s-remediate.ps1" restart -Name <deployment> -Preview
& "...\k8s-remediate.ps1" restart -Name <deployment> -Approved
& "...\k8s-remediate.ps1" set-memory -Name <deployment> -Container <name> -Memory 1Gi -Preview
& "...\k8s-remediate.ps1" set-memory -Name <deployment> -Container <name> -Memory 1Gi -Approved
```

- `set-memory` changes only the memory **limit**, maximum `1Gi` from `k8s-agent-config.json`.
- `restart` does `rollout restart`; with `replicas=1` it warns about possible downtime.
- Pass `-Approved` only after an explicit "yes" from the user to a specific proposal. In the proposal show the command with `-Preview` only, without `-Approved`.
- After an action - `rollout status`; if not Ready, report and wait for a decision, no auto-rollback.
- Do not run tests: other agents do that.
- The active environment is in `k8s-agent-config.json`; when the user moves, they say so, the agent updates `activeEnv` and `knowledge\integrations\K8S-AGENT-context.md`.

## Gotchas
- Do not confuse a `Succeeded` job pod with a crash.
- `Restarts` without `LastState` may be old; look at `--previous`.
- `Available=True` does not mean ready: look at `readyReplicas`.
- Do not conclude from a single warning event: look at count/time.
- `ImagePullBackOff`, quota, PVC, config, DB - restart/memory do not fix them.
- If the wrapper failed - return the exact error text, do not invent the cause.
