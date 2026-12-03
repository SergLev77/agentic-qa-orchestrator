---
name: db-and-errors
description: >-
  Use when querying <CORE>/<QUEUE> DBs, diagnosing errors from
  logs/Elasticsearch/Kibana, or handling the autoprocess queue
  (<schema>.<queueTable>), MSDTC, standings, RDP to Integration servers,
  publish.sql/build failures. Trigger keywords: sqlcmd, AppDb_<Stand>,
  <QUEUE>, <schema>.<queueTable>, dead letter, MSDTC, 0x8004D024,
  UnitOfWork, ProcessCardModify, autoprocess,
  hook, publish.sql,
  SQL72014, Elasticsearch, es-query, Kibana, NLog, <INT_NODE>, db-prod-01.
---

# <PRODUCT> DB & errors - mandatory methodology

Do not guess. Go by facts. Read `knowledge\domain\known-errors-registry.md` and `knowledge\domain\sql-cheatsheet.md` BEFORE work.

## DB connection (test)
```
& "C:\Program Files\SqlCmd\sqlcmd.exe" -S db-test-02 -d AppDb_<Stand> -E -Q "<sql>"
```
- Client: go-sqlcmd v1.10 (`C:\Program Files\SqlCmd\sqlcmd.exe`). Windows auth (`-E`).
- Databases: <CORE> = `AppDb_<Stand>`, <QUEUE> = `<QUEUE_DB>`.
- Warning: `-Q` breaks on nested quotes -> write the SQL to a file and use `-i <file.sql>`.
- Warning: Cyrillic: `-u` (UTF-16LE) and read the file as Unicode; the console shows it wrong - the data in the DB is fine.
- **PROD `db-prod-01` - SELECT only, never change or send test data.**

## Error search order
1. **NLog DB:** `SELECT TOP 100 * FROM [AppDb_NLogDatabase_<Stand>].dbo.LogTable ORDER BY time_stamp DESC;`
2. **Elasticsearch directly (primary for k8s container logs):** `scripts\es-query.ps1`. Credentials in `.es-cred` (JSON: `name`/`password`, role `logstash-reader`, read-only). API `https://es.example.internal:<ES_PORT>`, index `*:k8s-staging-<product>`.
   ```
   & "...\es-query.ps1" -Query "*" -Minutes 30 -Size 20
   & "...\es-query.ps1" -Query "Error OR Exception" -Minutes 1440 -Container "product-staging-queues-worker"
   & "...\es-query.ps1" -Query "<correlation-id>" -Raw
   ```
   - Use `curl.exe -sk` (self-signed certificate; `Invoke-WebRequest` fails on TLS). Request body - to a temp file, `--data-binary "@file"` (PS 5.1 quoting gotcha).
   - `_cluster/health`, `_cat/indices`, `/` -> `403` (read-only role, this is normal). `401` = wrong creds. Do not DDoS: small `size`, time filter.
3. **Integration file logs:** `\\<INT_HOST>\Integration-Log\<stand>\Integration\<level>.<date>.log` (cp1251, up to 190 MB - read only the tail via seek, not in full).
4. **Kibana** (`scripts\kibana-query.ps1`) - legacy fallback if the ES account is unavailable. Requires 3 cookies (`_oauth2_proxy_0/1` + `sid`); the Keycloak login works in the script (body `form-urlencoded`), but `sid` is a separate Kibana login, refreshed manually from the browser.

## Error root cause: from stack trace to commit (mandatory)
Do not end the analysis at "the code looks logical" or "looks like a joint defect". Until the source commit is found, the cause is not found.

1. **Log and time.** Take the exact timestamp, RequestUri/Method, ExceptionType and the full `@x` (stack). Kibana/ES/NLog - source of fact only.
2. **Stack -> code.** By the paths and line numbers from the stack find the method that actually throws (`/src/...:line`). Write down the chain up to the business call.
3. **Who and when changed it.** For each file from the stack (especially where the exception is thrown and where it is called) get the last commits and the blame of the specific line:
   - local clone: `git log -p --follow -- <file>`, `git blame -L <from>,<to> -- <file>`, `git show <sha>`;
   - without a clone, via the GitLab API (`glab api`): `projects/<id>/repository/commits?path=<urlencoded>&ref_name=master&per_page=10` and `projects/<id>/repository/files/<urlencoded>/blame?ref=master`. There are no local clones in this environment - this is the main path. Blame returns an array `{commit, lines}`: the task key and author are in `commit.message` / `commit.author_name`, the date in `commit.committed_date`, the sha in `commit.id`.
4. **Commit -> task.** From the commit title take the key (`[TASK-xxxxx]`), open the task/MR, check the merge date and what exactly changed (`git show`/`diff`). Make sure the change introduces the observed defect.
5. **Trigger.** Explain why the bug did not manifest before: which release/feature enabled the new path. Commit date vs trigger release date vs incident date.
6. **Check alternatives.** Look at neighboring commits on the same files during the incident period; if they do not touch the failed calls, state this explicitly in the conclusions.
7. **In the report** write: commit `sha` + date + author + task key + code lines. Without this the conclusion is incomplete.

A sign you are digging wrong: the cause is described as "it has historically been this way" or "both places look correct". That is a signal to go to git blame.

## Autoprocess queue (frequent question "is the queue stuck")
- Queue: `<schema>.<queueTable>` (`Version`, `BucketKey`, `<RequestType>` for modification).
- Result: `<schema>.<queueLogTable>` (`ResponseValue`=Approved/Rejected, `IsProcessingFailed`).
- Dead letter: `<schema>.<queueDeadLetterTable>` (by `RequestId`, field `ErrorInfo`).
- Handler boundaries: `common.DataMiningFlowHandlers`. **`BucketKey IS NULL` -> handler Id=1** (for RequestType only). The queue is stuck if `MAX(RequestsToProcess.Version) > handler.Version` and the log is not growing.
- `ProcessedDateUtc` in `RequestsToProcess` is NOT a processing marker.

## MSDTC (if `0x8004D024` / `TransactionManagerCommunicationException` / `ObjectDisposedException: UnitOfWork`)
- **The Integration server of all stands = `<INT_NODE>` (<INT_NODE_IP>).** RDP: domain `<DOMAIN>`, user `<RDP_USER>`.
- Check: `HKLM:\SOFTWARE\Microsoft\MSDTC\Security` (`NetworkDtcAccess`). Enable: `New-ItemProperty ...=1` + `Restart-Service MSDTC -Force`. A service restart WITHOUT enabling does not help.
- This is stand infrastructure, not code/data. In detail - `knowledge\domain\known-errors-registry.md`.

## publish.sql (SQL72014/SQL72045)
- May fail on `<schema>.tmp_*` due to duplicates after `NULL->0` (example: `<childTable>` PK `(CardId, ObjectCode)`). Do not delete millions of rows by hand - that is a question for dev/DBA. Confluence `<PAGE_ID>`.

## Anti-patterns (forbidden)
- Changing/sending test data on prod `db-prod-01`.
- Concluding "the queue does not work" without checking `RequestsToProcessLog` + a fresh error log.
- Reading a 190-MB info log in full.
- Treating a test stand as proof of system behavior.
- Printing tokens/passwords to chat.
