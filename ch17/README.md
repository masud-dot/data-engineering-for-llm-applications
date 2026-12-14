# Chapter 17: Fine-Tuning and Synthetic Data Preparation

> Leak-free splits, a teacher model for synthetic labels, example filtering, n-gram decontamination and immutable JSONL releases.

Code listings from Chapter 17 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 17.1 | [`listing-01.sql`](listing-01.sql) | SQL | The `training` schema and the held-out test split |
| 17.2 | [`listing-02.py`](listing-02.py) | Python | Splitting by claim and building a dataset version |
| 17.3 | [`listing-03.py`](listing-03.py) | Python | A deterministic stand-in teacher model |
| 17.4 | [`listing-04.py`](listing-04.py) | Python | Rejecting bad examples |
| 17.5 | [`listing-05.py`](listing-05.py) | Python | Decontamination against evaluation data with n-grams |
| 17.6 | [`listing-06.py`](listing-06.py) | Python | Publishing immutable JSONL files with a manifest |
| 17.7 | [`listing-07.txt`](listing-07.txt) | Output / text | Dataset pipeline output |
| 17.8 | [`listing-08.json`](listing-08.json) | JSON | One chat-format training example |
| 17.9 | [`listing-09.txt`](listing-09.txt) | Output / text | Published dataset versions |
| 17.10 | [`listing-10.txt`](listing-10.txt) | Output / text | Dataset version history |
| 17.11 | [`listing-11.py`](listing-11.py) | Python | Dataset tests: each claim stays in one split; test notes never reach training |

---

[← Chapter 16](../ch16/) · [Contents](../README.md#chapters) · [Chapter 18 →](../ch18/)
