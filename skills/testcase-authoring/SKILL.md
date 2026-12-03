---
name: testcase-authoring
description: >-
  Reference for the test-case system API/constants/gotchas for precise fixes and debugging. Use when the user needs specific
  test-case-system API gotchas or constants: endpoint, entity type, attachments,
  Cyrillic/encoding, parameterization, shared steps, project attributes, test plan,
  or a precise single-field fix, NOT for writing new test cases. For writing/
  creating/updating/reviewing test cases, use the testcase-pipeline skill.
  Trigger keywords: API системы тест-кейсов, тип сущности, вложения, кодировка,
  параметризация API, атрибуты, точечная правка.
---

## Which skill when (choose without guessing)

This skill is a **reference for the API and gotchas**; it does not write cases.

| Request | Skill |
|---|---|
| "write/create/update test cases" | `testcase-pipeline` |
| "check/repair existing cases", audit a section | `testcase-audit` |
| endpoint, entity type, attachments, parameterization, encoding | **this one** |

# Test-case system: ideal test cases and API gotchas

⚠️ **FIRST read fully** `reference/testcase-rules.md` (the source of truth for formatting; below is only the critical part and the API gotchas). Addresses, constants and endpoints below are placeholders for your system.

## Project constants (fill in for your system)
- Area prefix/tag: `<AREA_TAG>`.
- Project: `<PROJECT_ID>`; section/folder: `<SECTION>`.
- API: `<BASE_URL>`; auth header: `<AUTH_HEADER>`; token from env, not from a file in the repo.
- Project attributes: `<ATTR_REVIEW_STATUS>`, `<ATTR_TASK>` (task URL), `<ATTR_SYSTEM>`.

## Ideal test: mandatory properties

1. **Title** `<AREA> <What?> under <condition for which object?>`. Answers What/Where/When in one phrase.
   - ❌ vague and in parentheses; ✅ reference: `<AREA> Related data is reset when the parent is changed to a parent in the same context for object <...>`.
2. **State/priority/estimate** per team policy; link to the task + link attribute.
3. **PRE**: "Open on the test environment **any object**" or "Find ... **an active object** that has ..." + SQL block. Expected result: "**Found and opened** `<Object_1>`".
4. **One step = one action.** Verb in the infinitive. Do not merge several actions.
5. **Every variable `{...}` in SQL/steps is obtained by a separate step BEFORE use** (the main mistake!).
6. **Verification via DB → mandatory SQL in the step** (with placeholders), environment anonymized as "on the test DB".
7. **Objects anonymized** (`<Object_1>`, `{ObjectCode}`), do not expose real identifiers.
8. **Shared steps: via a reference to the shared step**, do not rewrite manually.
9. **Order in PRE:** first a simple descriptive step, then the shared step.
10. **Do not inflate coverage** with artificial checks; one case, one risk.

## Wording (single team style)
- Delay: "**Less than 1 second** ...".
- Pause: "**Wait more than 1.5 seconds** after input".
- Transitions: "switch to **any other** tab, then return to "..."".
- Do not hardcode input values: "enter **any text. For example: "..."**".
- HTML: paragraph/bold/list/code block; exact CSS classes depend on your system's editor. Inside SQL escape `& < >` (`&lt; &gt; &amp;`).

## API: common gotchas (vendor-independent)
- **Create**: required are entity type, project, section, title, state, priority, estimate, attributes, tags, links, steps. Without the entity type some systems respond 404.
- **Update** with the full object (edit, NOT delete+create): required are identifier, **attachments (even empty)**, attributes, estimate, links, title, steps, state. Without attachments often 400. Response 204 = success.
- **Shared step in the precondition**: a reference by step id; the nested step object is filled by the system, do not "flatten" it by hand.
- **Test plan**: creation via API; adding tests usually **replaces the whole composition**, send the full list of ids (internal ids, not global). Verify with a final read/summary.
- **Link in the tracker** to the test plan: per your system's template.

## Cyrillic and encoding (the most common bug)
- Keep `.ps1` **ASCII-only**; all non-Latin text goes in a separate **UTF-8 `.json`**.
- Sending: as UTF-8 bytes + `Content-Type: application/json; charset=utf-8`.
- After **any** write, re-read the object and check that the text is **not truncated and not in mojibake** (via raw JSON, NOT via the console).
- PS 5.1: no `??` operator; `-Container ""` = "parameter without a value".

## Antipatterns (forbidden)
- Editing a test via delete+create (breaks identity/history/links in plans).
- Adding tests to a plan one by one without accounting for the method replacing the composition.
- A variable in SQL without the step that obtains it.
- A title without an area tag or a vague one.
- Real object identifiers in the test text.
- Sending non-Latin text from the `.ps1` body.
