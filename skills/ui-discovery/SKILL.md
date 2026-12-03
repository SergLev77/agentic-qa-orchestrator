---
name: ui-discovery
description: >-
  Use when you need to learn or re-learn the <PRODUCT> / <CORE> / <QUEUE> UI from a live
  stand (stand-a, stand-b, staging) and turn it into durable knowledge: open the app with the
  browse MCP, walk every tab and transition, switch locales, edit/save/hide/archive,
  capture API requests (network) and correlate them with DB writes (sqlcmd), then record
  fields, ids, endpoints and gotchas into knowledge/domain/card-ui-fields-map.md.
  Also use after a new build is deployed so an agent can re-scan the app and refresh its
  knowledge without a human listing what to check. Trigger keywords: UI discovery,
  explore card, capture fields, tabs, locales, language switch, API capture,
  network, browse, new build, new release, stand deployed, auto-discovery,
  ui discovery, card-ui-fields-map, TASK-.
---

# <PRODUCT> UI discovery - I capture UI, API and DB myself and write to knowledge

Goal: be able to investigate the app out of the box, not wait for a list from a human. Capture the UI, watch network requests and DB writes in parallel, and write the result into the knowledge canon.

## When
- You need to study/re-check the UI of a card, search, menu, modals on a live stand.
- A new build was deployed and knowledge must be refreshed (what changed, which fields/ids/endpoints).
- Preparing data for test cases: you need real `name`/`id`, controls, editability, DB mapping.
- Analyzing a task about UI/locales/saving and you need a factual result, not an assumption.

## Tools
- MCP `browse` (tabs, `eval`, `click`, `screenshot`, `network`). The relay is usually `http://127.0.0.1:<BROWSE_PORT>`.
- `sqlcmd.exe -S <server> -E -d <db>` to check a write. stand-a: `db-test-03`, DB `AppDb_<Stand>`.
- Knowledge: `knowledge/domain/card-ui-fields-map.md` (UI), `knowledge/domain/card-fields-map.md` (DB).

## Order (one cycle per action)
1. **Open the screen.** `browse.navigate` to the URL (card `/card/<ObjectCode>`, search `/search`). Wait for key text via `wait_for`.
2. **Capture the structure.** `browse.eval` over the DOM: tabs (`[role=tab]`), fields (`input,textarea,select`), filter out flickering generic ones (`_r_11_`, `_r_bm_`, `_r_t_`, `_r_c4_`, `_r_bp_`), collect `label`, `name`/`id`, `type`, `value`, `disabled/readOnly`.
3. **Action.** Change a value via the native setter + `input`/`change` events (React). Click by `role=button[name="..."]` or stable `id`. If a field flickers due to re-render, fill and save immediately in one pass.
4. **Capture the API.** `browse.network({action:"start"})` before saving, `{action:"stop"}` after. Look at `POST /api/cards/validate`, `POST /api/tasks/save`. `errors[].message` is the reason for rejection.
5. **DB cross-check.** `sqlcmd` on the specific table/column with a 10-15 sec pause (the write is asynchronous). Not right after the click.
6. **Record the fact.** Append to `card-ui-fields-map.md` (UI + behavior) and/or `card-fields-map.md` (DB mapping). Format: what was checked, value, table.column, gotcha.

## What to capture without fail
- Tabs and their stable `id`s (`AllCardInfo`, `Name`, `BaseCard`, `Contacts`, `Rubrics`, `AdditionalAttributes`, `Schedule`, `PaymentMethod`, `OrganizationData`, `BizaccountAccess`).
- Fields of each tab: `label` + `name`/`id` + type + editability.
- Modals and confirmation windows (e.g. "Changes will be applied to all branches!"), their buttons.
- Switchers (locale `_r_11_`), menus ("Create", "Link", "Archive", "Reconcile", "More").
- For each save: `validate` -> errors/ok -> `tasks/save` -> result in the DB.

## Gotchas
- UI `PaymentMethod_<ObjectCode>` is an `id`, mapping: ObjectCode -> `<schema>.<refValuesTable>.Id` -> `FieldValues.ValueUserRefValueId`.
- Firm-level fields live in `<schema>.<fieldValuesTable>` with `FirmId` and `CardId=NULL`; card-level fields with `CardId`.
- Some edits affect the whole firm (name, short name): the confirmation window is mandatory, without it the task does not go through.
- The write is asynchronous: `Cards.ModificationDateUtc` and the target tables update with a delay. A partial save may zero an attribute for a while; check the result after completion.
- A tab can "die" (closed). Reopen with `navigate` without `tab`, wait for `[role=tab]`.
- `_r_11_` is the locale: `value=RU|ZH|EN|KY|TG|UZ`.
- Playwright/React: change a value via `Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set` + events, otherwise the state does not update.

## Auto-discovery after a new build
When a build is deployed and knowledge must be refreshed without a list from a human:
1. Walk the routes: main screen, search, card (all tabs), menu modals.
2. For each screen capture the structure (step 2) and compare with the current `card-ui-fields-map.md`: new/missing fields and `id`s, changed labels.
3. Run 3-5 key saves (payment, contact, locale, archive) with API capture and a DB check.
4. Update knowledge: append "checked <date>" and the differences; mark stale items.
5. A summary line in `knowledge/domain/tasks-index.md` and, if needed, a proposal via `knowledge-curator`.

## Self-check before writing to knowledge
- The value is confirmed in the DB, not only in the UI.
- The stand, date, `ObjectCode`/`CardId`/`FirmId` are given.
- For each field there is `label` + `name`/`id` + where it is stored.
- Gotchas are recorded (flicker, confirmation, async, firm/card level).
