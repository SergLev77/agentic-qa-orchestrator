# Features (task artifacts)

Per-task artifacts live here: `features/<KEY>/`.

```
features/<KEY>/
  <KEY>-context.md              # metadata, essence, tests, SQL, log sources, decisions
  evidence/                     # SQL output, logs, screenshots (raw proof)
  <KEY>-testcase-pipeline/      # coverage, writer brief, cases JSON, validation/review reports
  <KEY>-data-changes.md         # test data changes and how to roll them back
```

Rules: state lives in files, not in chat. One stand per session, recorded in the context file.
