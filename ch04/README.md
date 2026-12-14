# Chapter 4: Ingesting Documents and Records

> Hash-based change detection over a landing zone and a claims database, staged idempotently in one transaction.

Code listings from Chapter 4 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 4.1 | [`listing-01.toml`](listing-01.toml) | TOML | Stage file for ingestion with the snapshot source |
| 4.2 | [`listing-02.py`](listing-02.py) | Python | Hashing landed files into a manifest |
| 4.3 | [`listing-03.py`](listing-03.py) | Python | Reading changed claims as source items |
| 4.4 | [`listing-04.py`](listing-04.py) | Python | `SnapshotSource`: stage every document whose content differs from the index |
| 4.5 | [`listing-05.py`](listing-05.py) | Python | The ingest stage: stage changes in one transaction |
| 4.6 | [`listing-06.sh`](listing-06.sh) | Shell | Rerun the same run ID, then start a new one |
| 4.7 | [`listing-07.sql`](listing-07.sql) | SQL | Staged rows per run (query and output) |
| 4.8 | [`listing-08.sh`](listing-08.sh) | Shell | Run through Airflow, then ingest again locally |
| 4.9 | [`listing-09.py`](listing-09.py) | Python | Ingestion tests: replays are idempotent; published documents are not restaged |
| 4.10 | [`listing-10.sh`](listing-10.sh) | Shell | Verify Chapter 4 |

---

[← Chapter 3](../ch03/) · [Contents](../README.md#chapters) · [Chapter 5 →](../ch05/)
