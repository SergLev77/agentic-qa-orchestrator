# Test case examples (depersonalized)

Short structure references. The data (objects, codes, fields) is always substituted per feature; the structure and wording are unified. The `app.*` schema below is conditional, replace the table/column names with your own.

---

## Example 1. Resetting related data when the parent object changes (asynchronous trigger)

**Title:** `<AREA> Related data of the object is reset when the parent is changed to a parent in the same context for object <...>`

**PRE1.** Open on the test environment **any object** (from the list, no more than 4).
`Expected:` An object with filled-in related data is opened.

**PRE2.** (shared step) Creating an object - via a link to the shared step.
`Expected:` The object is created.

**PRE3.** Get the object's current parent:
```sql
SELECT o.Id AS ObjectId, o.ParentCode, o.ContextId
FROM app.Objects o
WHERE o.Code = {ObjectCode};
```
`Expected:` Obtained `{ObjectId}`, `{ParentCode}`, `{ContextId}`.

**PRE4.** Pick another parent in the same context:
```sql
SELECT TOP 5 p.Code AS ParentCode
FROM app.Parents p
WHERE p.ContextId = (SELECT ContextId FROM app.Objects WHERE Id = {ObjectId})
  AND p.Code <> {ParentCode}
  AND p.IsActive = 1;
```
`Expected:` Obtained parent `{ParentCode_2}`.

**STEP1.** Perform the asynchronous effect (script/request) changing the parent to `{ParentCode_2}`.
`Expected:` A record about the effect is added with `{RequestId}`.

**STEP2.** Wait for processing (no more than 30 seconds) by an observable sign and check:
```sql
SELECT TOP 1 ProcessedAt, IsFailed, ResponsePayload
FROM app.RequestLog
WHERE RequestId = {RequestId}
ORDER BY Id DESC;
```
`Expected:` `IsFailed = 0`, the response has `status = "ok"`.

**STEP3.** Check in the UI that the parent changed to `{ParentCode_2}`.
`Expected:` The object's parent matches `{ParentCode_2}`.

**STEP4.** Check that the context's related data is reset:
```sql
SELECT o.Code, f.Name, fv.Value
FROM app.Objects o
  JOIN app.ObjectValues fv ON fv.ObjectId = o.Id
  JOIN app.Fields f ON f.Id = fv.FieldId
WHERE o.Code = {ObjectCode} AND f.GroupId = {ContextGroupId};
```
`Expected:` The query returns no rows, all context data is reset.

---

## Example 2. Data of another context is not reset (control)

**Title:** `<AREA> Data of another context is not reset when the object's parent changes for object <...>`

The difference from example 1 is that PRE additionally has a **field of another context** (group `{OtherGroupId}`), and the final step checks **both groups**:
```sql
SELECT o.Code, f.Name, f.GroupId, fv.Value
FROM app.Objects o
  JOIN app.ObjectValues fv ON fv.ObjectId = o.Id
  JOIN app.Fields f ON f.Id = fv.FieldId
WHERE o.Code = {ObjectCode}
  AND f.GroupId IN ({ContextGroupId}, {OtherGroupId});
```
`Expected:` Data of context `{ContextGroupId}` is absent; data of `{OtherGroupId}` is preserved.

---

## Example 3. Related entity (changing Email via the UI)

**Title:** `<AREA> The object's Email changes when editing the related entity for an active object`

**PRE1.** Find an active object with an Email:
```sql
SELECT TOP 1 o.Code
FROM app.Objects o
  JOIN app.ObjectContacts oc ON oc.ObjectId = o.Id
  JOIN app.Contacts ct ON ct.Id = oc.ContactId
WHERE ct.ContactType = {EmailType} AND oc.StatusId = {ActiveStatus} AND oc.<IsHidden> = 0
  AND o.Status = {ActiveObjectStatus} AND o.Hidden = 0;
```
`Expected:` Found object `<Object_1>`, `{ObjectCode}`.

**STEP1.** Open object `<Object_1>` and go to the "Contacts" tab.
`Expected:` The "Contacts" tab is opened.

**STEP2.** Change the Email to **any valid one. For example: "test@example.com"**.
`Expected:` The Email is changed **in less than 1 second**.

**STEP3.** Check the Email in the data:
```sql
SELECT ct.Value
FROM app.ObjectContacts oc
  JOIN app.Contacts ct ON ct.Id = oc.ContactId
WHERE oc.ObjectId = (SELECT Id FROM app.Objects WHERE Code = {ObjectCode})
  AND ct.ContactType = {EmailType} AND oc.StatusId = {ActiveStatus} AND oc.<IsHidden> = 0;
```
`Expected:` The Email matches the entered one.

---

## What all examples have in common

- The title in the format `<AREA> <What?> when <condition> for <object>`.
- PRE: descriptive step → shared step → initial data → target data.
- Every `{...}` is obtained earlier.
- One step = one action.
- A check through the data = SQL in the step.
- The data is depersonalized; the structure is the same.
