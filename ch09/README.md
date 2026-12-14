# Chapter 9: Embedding Pipelines at Scale

> Model-versioned embeddings, an embedding cache, a guard against mixed models, full re-embeds and distributed embedding on Spark.

Code listings from Chapter 9 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 9.1 | [`listing-01.py`](listing-01.py) | Python | The `Embedder` protocol and model IDs |
| 9.2 | [`listing-02.py`](listing-02.py) | Python | Embedding cache keyed by model and text hash |
| 9.3 | [`listing-03.py`](listing-03.py) | Python | Guard against mixing embedding models in one index |
| 9.4 | [`listing-04.py`](listing-04.py) | Python | The embed stage, with batching and caching |
| 9.5 | [`listing-05.py`](listing-05.py) | Python | Re-embedding the whole index in one switch |
| 9.6 | [`listing-06.py`](listing-06.py) | Python | Distributed embedding with Spark |
| 9.7 | [`listing-07.sh`](listing-07.sh) | Shell | Start the Spark profile and run |
| 9.8 | [`listing-08.sh`](listing-08.sh) | Shell | Reset and run |
| 9.9 | [`listing-09.txt`](listing-09.txt) | Output / text | Embed stage output |
| 9.10 | [`listing-10.txt`](listing-10.txt) | Output / text | Edit one document: only its changed chunk is re-embedded |
| 9.11 | [`listing-11.sh`](listing-11.sh) | Shell | Re-embed with a local model |
| 9.12 | [`listing-12.txt`](listing-12.txt) | Output / text | The model guard refusing mixed vectors |
| 9.13 | [`listing-13.py`](listing-13.py) | Python | Embedding tests: incremental re-embeds and model changes |
| 9.14 | [`listing-14.sh`](listing-14.sh) | Shell | Verify Chapter 9 |

---

[← Chapter 8](../ch08/) · [Contents](../README.md#chapters) · [Chapter 10 →](../ch10/)
