# Chapter 7: Chunking as Data Modelling

> Structure-aware chunking that respects headings and never cuts a table row, with property-based tests.

Code listings from Chapter 7 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 7.1 | [`listing-01.py`](listing-01.py) | Python | Splitting cleaned text into sections and blocks |
| 7.2 | [`listing-02.py`](listing-02.py) | Python | Packing sentences and table rows within a size budget |
| 7.3 | [`listing-03.py`](listing-03.py) | Python | Chunking that never crosses a heading or cuts a table row |
| 7.4 | [`listing-04.py`](listing-04.py) | Python | The chunk stage |
| 7.5 | [`listing-05.toml`](listing-05.toml) | TOML | Chunk size and heading pattern in the stage file |
| 7.6 | [`listing-06.sql`](listing-06.sql) | SQL | Adding the `section` column |
| 7.7 | [`listing-07.sh`](listing-07.sh) | Shell | Reset and run through chunking |
| 7.8 | [`listing-08.txt`](listing-08.txt) | Output / text | Chunk stage output |
| 7.9 | [`listing-09.sql`](listing-09.sql) | SQL | Chunks of one policy wording, by section (query and output) |
| 7.10 | [`listing-10.py`](listing-10.py) | Python | Property-based chunking tests |
| 7.11 | [`listing-11.sh`](listing-11.sh) | Shell | Verify Chapter 7 |

---

[← Chapter 6](../ch06/) · [Contents](../README.md#chapters) · [Chapter 8 →](../ch08/)
