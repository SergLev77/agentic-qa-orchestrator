---
description: Find specs/decisions/links in Jira and Confluence (read-only research note)
agent: research
subtask: true
---

Research: $ARGUMENTS

Follow the `research` protocol:
1. Determine the KEY/question; find the issue in Jira and pages in Confluence (JQL/CQL).
2. Walk linked issues and child/related pages (no more than 10 tasks / 8 pages).
3. Extract AC, decisions, constraints, contradictions, gaps; separate requirements from implementation.
4. Save a compact note in `knowledge-inbox/<KEY>-<topic>.md` from the template, with `pageId@version` and links.
5. Return: note path, 3-5 key facts, contradictions, gaps, questions for `code`.
Do not change the canon, do not write to Jira/Confluence.
