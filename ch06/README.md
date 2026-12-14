# Chapter 6: Cleaning, Normalisation and Deduplication

> Unicode normalisation, boilerplate removal, language detection and MinHash near-duplicate detection within an access scope.

Code listings from Chapter 6 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 6.1 | [`listing-01.py`](listing-01.py) | Python | Line cleaning, boilerplate removal and language detection |
| 6.2 | [`listing-02.toml`](listing-02.toml) | TOML | Boilerplate patterns in the stage file |
| 6.3 | [`listing-03.py`](listing-03.py) | Python | MinHash signatures over word shingles |
| 6.4 | [`listing-04.py`](listing-04.py) | Python | Finding near-duplicates within an access scope |
| 6.5 | [`listing-05.py`](listing-05.py) | Python | The clean stage |
| 6.6 | [`listing-06.sql`](listing-06.sql) | SQL | `search_chunks` view that hides duplicate copies |
| 6.7 | [`listing-07.sh`](listing-07.sh) | Shell | Reset and run through cleaning |
| 6.8 | [`listing-08.txt`](listing-08.txt) | Output / text | Clean stage output |
| 6.9 | [`listing-09.sql`](listing-09.sql) | SQL | Near-duplicates found (query and output) |
| 6.10 | [`listing-10.py`](listing-10.py) | Python | Property-based tests for cleaning and similarity |
| 6.11 | [`listing-11.sh`](listing-11.sh) | Shell | Verify Chapter 6 |

---

[← Chapter 5](../ch05/) · [Contents](../README.md#chapters) · [Chapter 7 →](../ch07/)
