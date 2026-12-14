# Chapter 16: Evaluation Datasets and Feedback Loops

> Versioned evaluation sets kept apart from the index, leak and staleness checks, and recall@k / MRR scoring.

Code listings from Chapter 16 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 16.1 | [`listing-01.sql`](listing-01.sql) | SQL | The `evals` schema: sets, items and scores |
| 16.2 | [`listing-02.py`](listing-02.py) | Python | Generating candidate questions from schedule tables |
| 16.3 | [`listing-03.py`](listing-03.py) | Python | Building a versioned evaluation set |
| 16.4 | [`listing-04.toml`](listing-04.toml) | TOML | Stage file for the evaluation set |
| 16.5 | [`listing-05.py`](listing-05.py) | Python | Leak and staleness checks |
| 16.6 | [`listing-06.py`](listing-06.py) | Python | Rank of the first result that holds the evidence |
| 16.7 | [`listing-07.py`](listing-07.py) | Python | Scoring recall@k and MRR |
| 16.8 | [`listing-08.txt`](listing-08.txt) | Output / text | Evaluation pipeline output |
| 16.9 | [`listing-09.txt`](listing-09.txt) | Output / text | The leak check firing |
| 16.10 | [`listing-10.txt`](listing-10.txt) | Output / text | Score history |
| 16.11 | [`listing-11.py`](listing-11.py) | Python | Evaluation tests: leaked questions stop scoring; revisions need a new version |

---

[← Chapter 15](../ch15/) · [Contents](../README.md#chapters) · [Chapter 17 →](../ch17/)
