# Chapter 10: Loading Vector Indexes for Hybrid Search

> pgvector HNSW search with region and role filters, hybrid search with reciprocal rank fusion, and atomic publishing.

Code listings from Chapter 10 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 10.1 | [`listing-01.sql`](listing-01.sql) | SQL | Generated filter columns and indexes for region, roles and full text |
| 10.2 | [`listing-02.sql`](listing-02.sql) | SQL | `search()`: permission-filtered vector search with HNSW iterative scan |
| 10.3 | [`listing-03.sql`](listing-03.sql) | SQL | `hybrid_search()`: vector and full-text search with reciprocal rank fusion |
| 10.4 | [`listing-04.py`](listing-04.py) | Python | Publishing one document's chunks atomically |
| 10.5 | [`listing-05.sh`](listing-05.sh) | Shell | Reset and run through Chapter 10 |
| 10.6 | [`listing-06.sql`](listing-06.sql) | SQL | Filtered vector search (query and output) |
| 10.7 | [`listing-07.sql`](listing-07.sql) | SQL | Hybrid search for a Welsh keyword |
| 10.8 | [`listing-08.py`](listing-08.py) | Python | Search tests: region and role filters, and filling *k* under strict filters |
| 10.9 | [`listing-09.sh`](listing-09.sh) | Shell | Verify Chapter 10 |

---

[← Chapter 9](../ch09/) · [Contents](../README.md#chapters) · [Chapter 11 →](../ch11/)
