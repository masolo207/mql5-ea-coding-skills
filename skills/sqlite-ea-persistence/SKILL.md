---
name: sqlite-ea-persistence
description: >-
  Use MQL5 Database* SQLite APIs (DatabaseOpen/Prepare/Bind/Read/Transactions,
  memory DBs, import/export) for EA journals, recovery, and tester caches.
---

# SQLite / Database* persistence (senior)

## Reference API (preferred names)

`DatabaseOpen`, `Close`, `Execute`, `Prepare`, `Bind`, `BindArray`, `Read`, `ReadBind`, `Finalize`, `Reset`, `TransactionBegin/Commit/Rollback`, `TableExists`, `Import`/`Export`/`Print`, column getters.

Book chapters describe the same engine; **reference function names** are what seniors should code against.

## Practices

1. `DATABASE_OPEN_MEMORY` for ephemeral speed (not shared across programs)
2. Disk DB: wrap bulk writes in transactions
3. Prefer bind parameters over string-built SQL
4. One writer discipline if multiple EAs could share a file
5. Store absolute-enough paths inside allowed sandboxes; document tester file shipping (`tester_file`)

## Sources

`database.htm` + children, book `7_6_sqlite.htm`, `4_5_files.htm`
