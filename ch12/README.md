# Chapter 12: Orchestration, Backfills and Idempotency

> Retries and timeouts, a run ledger, single-transaction commits, batched backfills and scheduled DAGs.

Code listings from Chapter 12 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 12.1 | [`listing-01.toml`](listing-01.toml) | TOML | Retry and timeout policy |
| 12.2 | [`listing-02.py`](listing-02.py) | Python | Opening a run in the ledger and abandoning unfinished runs |
| 12.3 | [`listing-03.py`](listing-03.py) | Python | Commit: publish, advance checkpoints and record, in one transaction |
| 12.4 | [`listing-04.py`](listing-04.py) | Python | Finding documents published by older code |
| 12.5 | [`listing-05.py`](listing-05.py) | Python | The backfill stage |
| 12.6 | [`listing-06.toml`](listing-06.toml) | TOML | Staged-row retention, backfill batch size and schedules |
| 12.7 | [`listing-07.py`](listing-07.py) | Python | Scheduled DAGs that trigger pipelines |
| 12.8 | [`listing-08.txt`](listing-08.txt) | Output / text | Nightly incremental run output |
| 12.9 | [`listing-09.txt`](listing-09.txt) | Output / text | Backfill runs draining the queue |
| 12.10 | [`listing-10.txt`](listing-10.txt) | Output / text | The run ledger |
| 12.11 | [`listing-11.py`](listing-11.py) | Python | Idempotency tests: a failed run changes nothing; resume and abandon |

---

[← Chapter 11](../ch11/) · [Contents](../README.md#chapters) · [Chapter 13 →](../ch13/)
