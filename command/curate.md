---
description: Turn a research note into safe knowledge patches (proposal-only)
agent: knowledge-curator
subtask: true
---

Curate the research note: $ARGUMENTS

Follow the `knowledge-curator` protocol:
1. Read the note and `knowledge-index.md`; identify the target canonical files.
2. For each fact: dedup against the current canon, provenance, confidence.
3. Produce a proposal JSON + MD in `knowledge-inbox/proposals/` (only `append_after`/`replace`, exact anchor/old).
4. Run `tools\knowledge-lint.py`; fix errors (max 2).
5. Return: proposal paths, N candidates, lint status, conflicts, rejected, what needs a human decision.
Do not change the canon, do not apply patches.
