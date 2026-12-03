---
description: >-
  Analyze a GitLab MR/feature (read-only): what changed, how it works, impact,
  QA focus
agent: code
subtask: true
---

Analyze the GitLab MR/feature: $ARGUMENTS

Follow the `code-reading` skill:
1. Parse the link (MR URL / Jira key / project+branch), load the MR metadata.
2. Read `/diffs`, the key files by SHA, commits and discussions.
3. Trace the impact on API/DB/jobs/UI/config and assess regression.
4. Return in this format: Result -> What changed -> How it works -> Impact and risks -> QA focus -> Links `path:line @ sha` -> Not verified.
No code dump and no changes in GitLab.
