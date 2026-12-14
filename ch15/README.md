# Chapter 15: Privacy, Security and Permission-Aware Data

> PII redaction before indexing, row-level security by region and role, and audited reader search.

Code listings from Chapter 15 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 15.1 | [`listing-01.py`](listing-01.py) | Python | Detecting and redacting emails, phone numbers and names |
| 15.2 | [`listing-02.py`](listing-02.py) | Python | The redact stage |
| 15.3 | [`listing-03.sql`](listing-03.sql) | SQL | Row-level security on chunks by region and role |
| 15.4 | [`listing-04.sql`](listing-04.sql) | SQL | `reader_search()` with an access log |
| 15.5 | [`listing-05.sql`](listing-05.sql) | SQL | Searching as a reader |
| 15.6 | [`listing-06.txt`](listing-06.txt) | Output / text | Redact stage output |
| 15.7 | [`listing-07.py`](listing-07.py) | Python | Privacy tests: no customer details; access checked on every chunk |

---

[← Chapter 14](../ch14/) · [Contents](../README.md#chapters) · [Chapter 16 →](../ch16/)
