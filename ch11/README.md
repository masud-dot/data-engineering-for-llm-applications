# Chapter 11: Freshness: Change Data Capture, Updates and Deletions

> Watermarks, deletion detection with a mass-delete guard, right-to-erasure across every store, and CDC with Debezium.

Code listings from Chapter 11 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 11.1 | [`listing-01.py`](listing-01.py) | Python | Incremental claim reads with a watermark and overlap |
| 11.2 | [`listing-02.py`](listing-02.py) | Python | Detecting removed files, with a mass-deletion guard |
| 11.3 | [`listing-03.py`](listing-03.py) | Python | SQL that erases a document from every store |
| 11.4 | [`listing-04.py`](listing-04.py) | Python | `erase()`: right to erasure across stores and the archive |
| 11.5 | [`listing-05.sql`](listing-05.sql) | SQL | Trigger that refuses to republish erased documents |
| 11.6 | [`listing-06.py`](listing-06.py) | Python | Debezium connector configuration for change data capture |
| 11.7 | [`listing-07.py`](listing-07.py) | Python | Turning a Debezium change event into a source item |
| 11.8 | [`listing-08.sh`](listing-08.sh) | Shell | Generate day-1 changes, run, and inspect watermarks and lag |
| 11.9 | [`listing-09.txt`](listing-09.txt) | Output / text | Day-1 incremental run output |
| 11.10 | [`listing-10.txt`](listing-10.txt) | Output / text | The mass-deletion guard firing |
| 11.11 | [`listing-11.py`](listing-11.py) | Python | Freshness tests: day-1 changes arrive; an empty landing zone deletes nothing |

---

[← Chapter 10](../ch10/) · [Contents](../README.md#chapters) · [Chapter 12 →](../ch12/)
