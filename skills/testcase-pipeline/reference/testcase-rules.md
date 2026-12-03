# Reference - test case formatting rules (general)

These are general QA rules for writing test cases. They are not tied to a specific product or vendor and work the same for any test case system, Allure TestOps, Zephyr and any other test case system. The examples are depersonalized; for your own system only the addresses, endpoints and identifiers change (see "Adapting to your system" at the end).

Keep the full formatting canon in your own knowledge base and adapt it to the team. This is a condensed summary you can use to write and check cases.

## 1. Test case structure

Every case consists of mandatory parts:

- **Title** - what we check, under what condition, on what object.
- **PRE (preconditions)** - the initial state: data, roles, settings, stand availability. Everything that must be ready before the first step.
- **Steps (Action)** - what the tester does, one action per step.
- **ER (expected result)** - the verifiable outcome of each meaningful step: what is visible in the UI and what changed in the DB/API/logs.
- **Test data** - concrete values or placeholders, explicitly listed.
- **Parameters** - if the case is parameterized, all substitutions are described and used consistently.
- **Links/Tags** - the link to the task/requirement and labels (area, risk, type).

Without PRE and without a verifiable ER the case is incomplete.

## 2. Title

Format: `[Area] <What do we check?> when <condition> for <which object?>`.

Rules:
- One title = one verifiable risk.
- No task numbers and internal codes in the title (they go in links/tags).
- Understandable to a person who did not write the product.

## 3. Step style

### Style Blueprint (personal style)

- **One step = one action.** Preparation goes into PRE, result verification goes into ER, do not mix.
- **Write in the imperative, briefly:** "Open …", "Click …", "Enter …", "Run the SQL query …".
- **No unnecessary explanations of the obvious**, but with explicit values: what to enter, which button to click, which parameter to substitute.
- **One way of affecting the case.** If the way changes (for example, through the UI instead of the DB), that is an edit of the existing case, not a new case.
- **Selecting from a list is inside the step, not a separate step.** Example: "…click "Save as hidden" with any reason of your choice", not "open the reasons list" + "select a reason".
- **Confirmation is a separate short step**, if it is a separate action.
- **Several obtained values as a list**, each `Key = {Placeholder}`, not a single comma-separated line.
- **At the end of a SQL action state the target object** for which the result is recorded ("… for {ObjectCode}").

## 4. PRE

- PRE describes only the "before" state, without checks.
- If the checked property is not required, "any object" in PRE is enough, SQL is not needed. SQL only when the object must have the property.
- Format obtaining a value predictably: "Obtained value X = {X}".
- Describe the found object by a stable attribute that exists in the system (code/identifier), not "the card I created".

## 5. ER

- ER is verifiable and concrete: what is visible in the UI **and** what changed in the data.
- The number of verified points equals the number of entities actually changed/created, not "by eye".
- "One new record" and similar as a bulleted list, not a comma-separated line.
- Formulate the negative briefly and unambiguously: "The confirmation window did not appear, the changes were saved", without long quotes of the interface.
- After a DB check a UI step is mandatory: the value is visible not only in the data but also to the user.

## 6. Parameterization and placeholders

- Do not hardcode generated values (codes, identifiers): use a placeholder such as `{RequestCode}`, `{ObjectCode}`.
- ER is then depersonalized: "a request to change object <Object_1> was added", without real numbers.
- The placeholder must be substituted both in Action and in Expected, if ER depends on it (the parameter chip in both places).
- The same parameter is named identically in all steps of the case.

## 7. Test data

- Test data is created as **new** objects with a recognizable name, and does not overwrite existing ones.
- An existing object is changed only if the scenario requires exactly its state; then a rollback plan is needed.
- For DB checks always add a filter for the "active" state (not archived, not deleted) so as not to catch a historical record.
- Do not hardcode identifiers that depend on the stand.

## 8. Verification through data and UI

- Verify the expectation with a fact: SQL/API/log, not only by code.
- For each step that changes data, state exactly what to look at (table, field, status) and with which query.
- After the DB check a UI step showing that the user sees the result.
- For negative cases explicitly state what must not exist and where that is visible.

## 9. Coverage and duplicates

- **One case, one risk.** Do not mix preparation and verification.
- The positive already carries the DB write check, a separate case "the error is saved to the DB" is not needed.
- Cover: the main scenario, boundaries, negatives, rights/roles, data state (hidden/archived/deleted).
- Before submission, audit duplicates: does the new case repeat an existing one, is it time to edit the existing one.
- Do not leave "extra" cases that check nothing.

## 10. Self-check before submission

Walk through the whole case, not only the changed parts:

- [ ] The title matches the format, one risk.
- [ ] PRE is complete, without checks, the object is stably recognizable.
- [ ] Steps are one action each, in the imperative, not mixed with verification.
- [ ] Each meaningful step has a verifiable ER.
- [ ] Parameters/placeholders are consistent in Action and Expected.
- [ ] Test data is real and does not hardcode generated values.
- [ ] There is a check in the data and in the UI.
- [ ] No duplicate with existing cases.
- [ ] Links/tags are in place.
- [ ] Step and ER numbering is correct.

## 11. Automation via the test case system API (common pitfalls)

Vendor-independent, occurs in any system:

- **Editing via delete+create is forbidden**: it breaks identity, history and links in test plans. Only update via API/UI.
- **Read-modify-write**: before editing, get the full object, change only the target fields, return the rest as it was.
- **Verify step indexes by reading, not by memory**: before editing, fetch the steps, check which index is needed, after editing re-read and verify the number and text of the steps.
- **Mandatory fields**: in some systems update requires the attachments field (even empty) and the entity type; without them the response is an error. Check against your system's documentation.
- **The test plan composition** is usually **replaced entirely**: send the full list, not "add one".
- **Bulk editing of N cases = N reads + N updates**, not recreating.
- **Encoding**: keep non-Latin text in UTF-8; send as UTF-8 bytes with `charset=utf-8`; verify the result by the raw JSON, not by the console.
- **Identifiers**: distinguish the internal id from the global one; different calls need different ones.

## 12. Adapting to your system

When porting the rules to your own test case system, replace:

- **Addresses and endpoints** - with your system's API .
- **Identifiers** (project, sections, attributes, shared steps) - with your own.
- **Mandatory fields and statuses** - per the system's documentation.
- **Test plan format** - per the system's API.
- **Field and type names** - with the ones used by you.

The formatting rules (sections 1-10) transfer without changes: they are about the content of the case, not about the vendor.
