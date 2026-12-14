# Chapter 8: Document Identity, Metadata and Lineage

> Stable document IDs, content-derived versions and chunk IDs, a content-addressed archive, and tracing any chunk back to its bytes.

Code listings from Chapter 8 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 8.1 | [`listing-01.py`](listing-01.py) | Python | SQL for document IDs, versions and chunk IDs |
| 8.2 | [`listing-02.sql`](listing-02.sql) | SQL | The `versions` table |
| 8.3 | [`listing-03.py`](listing-03.py) | Python | Content-addressed archive and the identity stage |
| 8.4 | [`listing-04.py`](listing-04.py) | Python | Tracing a chunk back to its document, version and bytes |
| 8.5 | [`listing-05.sh`](listing-05.sh) | Shell | Reset and run the full pipeline |
| 8.6 | [`listing-06.txt`](listing-06.txt) | Output / text | Identity stage output |
| 8.7 | [`listing-07.sql`](listing-07.sql) | SQL | Find a chunk ID to trace |
| 8.8 | [`listing-08.sh`](listing-08.sh) | Shell | `make trace` and the lineage record it prints |
| 8.9 | [`listing-09.sh`](listing-09.sh) | Shell | Edit a guideline, rerun, and trace the old chunk |
| 8.10 | [`listing-10.py`](listing-10.py) | Python | Lineage tests: old chunks still trace; mid-run changes are refused |
| 8.11 | [`listing-11.sh`](listing-11.sh) | Shell | Verify Chapter 8 |

---

[← Chapter 7](../ch07/) · [Contents](../README.md#chapters) · [Chapter 9 →](../ch09/)
