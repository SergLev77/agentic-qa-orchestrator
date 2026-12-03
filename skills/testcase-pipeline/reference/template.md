# Test case template - general skeleton

A unified skeleton for test cases. The data (objects, identifiers, SQL fields) is always different, **the structure is the same**. Formatting rules: `reference/testcase-rules.md`.

## 0. Metadata

The fields and their names depend on your test case system . Fill it in for your own:

| Field | Value |
|---|---|
| system | `<TC_SYSTEM>` |
| project | `<PROJECT_ID>` |
| section/folder | `<SECTION>` (by screen/feature) |
| title | `<AREA> <What do we check?> when <condition> for <object>` |
| state | `Draft` / `NotReady` (per team policy) |
| priority | `Medium` / `High` |
| estimate | `<DURATION>` |
| attributes | area, type, risk (per project attributes) |
| tags | as needed |
| links | link to the task/requirement |

## 1. PRE skeleton (preconditions)

Order:
1. **Descriptive step**: "Find an **active object** that has …" + SQL, or "Open on the test environment **any object** …".
2. **Shared step** - if needed; via a link to the shared step, not by manual copying.
3. **Capture the initial data**: SQL + expected result with a list of variables (`{ObjectCode}`, `{Id}`).
4. **Select the target data**: SQL + expected result (`{ObjectCode_2}`, `{TargetId}`).

Rule: **every variable `{...}` is obtained by a step BEFORE its use.**

## 2. Step skeleton (steps)

One step = one action, verb in the infinitive. A typical set:
1. **Perform the effect** (via UI, API or SQL script) + expected result.
2. **Wait for processing** (if the action is asynchronous): state by what sign we wait (a record in the log table, a data change), not just "wait N seconds".
3. **Check the object created by the effect** (SQL), if the result depends on it.
4. **Check in the UI** (if applicable) + what the user sees.
5. **Check the result in the data** (SQL) + what changed/did not change.

## 3. SQL in steps

- SQL in a code block (the block markup depends on the system).
- Escape `& < >` → `&amp; &lt; &gt;` if the system stores HTML.
- A check through the DB → SQL in the step/precondition is mandatory.
- Placeholders: `{ObjectCode}`, `{RequestId}`, `{ParentCode}`, `{TargetId}` and the like.
- Do not hardcode real identifiers in the text (except test data, if the feature rule requires it).
- Parameters in SQL only as a visible placeholder `{ParameterName}`, not as a chip inside the code block (in some systems a chip inside code renders empty and breaks the SQL).

## 4. Markup (HTML)

Basic tags (the exact CSS classes depend on your system's editor):

- Paragraph: `<p>…</p>`
- Bold: `<strong>…</strong>`
- List: `<ul><li><p>…</p></li></ul>`
- Code/SQL: `<pre><code>…</code></pre>`
- Links/variables: as plain text.
- Escape angle brackets in text (`&lt;`/`&gt;`), otherwise the system will take them for tags.

**DB fields in the expected result as a list by tables.** Lead-in "In **&lt;table&gt;** there is a record:" + `<ul>`, one `<li>` = one field `<strong>Field</strong> = value`. Explain an enum value: `1 (Status)`. Do not cram several fields into one line. Negative: "The data did not change." + the same list.

## 5. Wording (unified style)

- Measurable time: "**In less than 1 second** …", "**Wait more than 1.5 seconds** after input".
- "Switch to **any other** tab, then return to "…"".
- "Enter **any text. For example: "…"**".
- Depersonalize objects: `<Object_1>`, `{ObjectCode}`.
- Full style: `reference/testcase-rules.md`, section "Step style" → "Style Blueprint".
- Do not put a period at the end of Action/Expected (per team policy).

## 6. Check before submission (gate)

- [ ] Title by format, one risk
- [ ] The case covers a `COV-*` line from `<KEY>-coverage.md`; P0/P1 not missed
- [ ] State/priority/estimate per team policy
- [ ] PRE: descriptive step → shared step → initial data → target data
- [ ] Every `{...}` is obtained by an earlier step
- [ ] One action per step
- [ ] DB checks contain SQL
- [ ] SQL is escaped and valid (run through `sql-validate`)
- [ ] No real identifiers in the text
- [ ] Shared steps via a link, not manually
- [ ] Non-Latin text in UTF-8, `.ps1` ASCII-only

## 7. Where to look for examples

- `reference/examples.md` - short depersonalized examples.
- Take reference cases and breakdowns from your team's knowledge base.
- Real feature cases are in the test case system sections per feature. The template is one, the data is different.

## 8. Creation flow

`testcase-pipeline` (phases 0-4): context → coverage → **`test-writer`** (by brief) → validation → refactoring → review. Do not publish cases before passing validation.

## 9. General canons (product-independent)

- **Asynchronous checks.** If the rule triggers by a job rather than on save, every case needs a waiting step with an observable sign (log table, data change), otherwise "the error appeared immediately" gives a false result.
- **Check the created object BEFORE checking the error.** A negative without checking the object gives a false green: the object was not created, there is no error, the test "passed for nothing". Chain: effect → processing log → object in the DB → UI → error in the DB → UI.
- **Reaching the starting state is in PRE.** Everything the tester does to "achieve" the initial state (including the first firing of the rule) goes into PRE; the steps check only the target behavior.
- **Do not do diagnostic PUTs on live cases.** An update overwrites the steps entirely. Debug only by reading or on a draft case. Before updating, back up the full JSON, after, re-read and verify.
- **Verify step indexes by reading, not by memory.**
- **Parameters: reuse existing ones first**, the project's keys and values, do not invent new names. Add new values to an existing key.
- **Do not hardcode generated codes**: a placeholder in SQL, a depersonalized expected result.
- **Test data is real**: check subdomains/hosts by DNS, take values from the registry/spec taking into account the matching type.
- **Do not leave unexecutable cases**: if the effect is impossible in the current implementation, delete the case rather than keeping it "for the future".
- **Copy reference wordings verbatim from the system, do not reinvent**: read the reference case and transfer the exact markup, substituting only the value.
