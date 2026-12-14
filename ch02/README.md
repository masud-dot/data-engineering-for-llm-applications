# Chapter 2: Data Contracts for LLM Applications

> Pydantic contracts for source records, documents and chunks, and per-source freshness and deletion targets, enforced so bad rows fail loudly.

Code listings from Chapter 2 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 2.1 | [`listing-01.py`](listing-01.py) | Python | Shared types: regions, roles, origins and the `Access` model |
| 2.2 | [`listing-02.py`](listing-02.py) | Python | `ClaimRecord`: the contract for one row of the claims table |
| 2.3 | [`listing-03.py`](listing-03.py) | Python | `Document` and `Chunk`: the contracts for what the index holds |
| 2.4 | [`listing-04.toml`](listing-04.toml) | TOML | Freshness and deletion targets for each source |
| 2.5 | [`listing-05.py`](listing-05.py) | Python | Validating claim rows against the contract as they are read |
| 2.6 | [`listing-06.sh`](listing-06.sh) | Shell | Open `psql` on the source database |
| 2.7 | [`listing-07.sql`](listing-07.sql) | SQL | Break the contract: blank a claim's region |
| 2.8 | [`listing-08.txt`](listing-08.txt) | Output / text | The contract violation the pipeline reports |
| 2.9 | [`listing-09.sql`](listing-09.sql) | SQL | Repair the claim |
| 2.10 | [`listing-10.py`](listing-10.py) | Python | Contract tests: valid claims pass, broken claims fail loudly |
| 2.11 | [`listing-11.sh`](listing-11.sh) | Shell | Verify Chapter 2 |

---

[← Chapter 1](../ch01/) · [Contents](../README.md#chapters) · [Chapter 3 →](../ch03/)
