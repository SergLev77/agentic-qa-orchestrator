# Stands and servers

> Fill this for your environment. The agent reads `1.1 SQL servers` before any SQL query and never guesses a server.

## 1. Stands

| Stand | Purpose | Owner | Notes |
|---|---|---|---|
| stand-a | ... | ... | ... |
| stand-b | ... | ... | ... |

## 1.1 SQL servers

> One row per stand. The agent maps the stand the user names to the server in this table.

| Stand | SQL server | Read-only server | Notes |
|---|---|---|---|
| stand-a | db-test-01 | - | |
| stand-b | db-test-02 | - | |
| stand-c | db-test-03 | - | |
| prod | db-prod-01 | db-prod-01 | SELECT only, mutating SQL forbidden |

## 2. Databases

| Service | Database name pattern | Example |
|---|---|---|
| core | `AppDb_<Stand>` | `AppDb_stand_b` |
| queue | `<QUEUE_DB>` | |
| logs (NLog) | `AppDb_NLogDatabase_<Stand>` | |

## 3. UI / API endpoints

| Stand | UI base URL | API base URL |
|---|---|---|
| stand-b | https://product-stand-b-client.web-staging.example.internal | ... |

## 4. Logs

| Store | Where | Filter / index |
|---|---|---|
| NLog DB | `AppDb_NLogDatabase_<Stand>.dbo.LogTable` | `ORDER BY time_stamp DESC` |
| Elasticsearch | `https://es.example.internal:<ES_PORT>` | index `*:k8s-staging-<product>` |
| File logs | `\\<INT_HOST>\Integration-Log\<stand>\Integration\` | `*.log` (read tail only) |

## 5. Kubernetes

| Context | Namespace |
|---|---|
| `<CORE>-staging` | `<CORE_NAMESPACE>` |
| `<SHOP>-staging` | `<SHOP_NAMESPACE>` |
