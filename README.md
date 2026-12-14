<!--
  ┌──────────────────────────────────────────────────────────────────────┐
  │  BOOK LINK (KDP / Amazon)                                            │
  │  To point every "Get the book" button at your listing, edit ONE      │
  │  line at the very bottom of this file:                               │
  │                                                                      │
  │      [book]: https://www.amazon.com/dp/YOUR-ASIN                     │
  │                                                                      │
  │  Optional: add a cover image at assets/cover.jpg and uncomment the   │
  │  <img> tag below.                                                    │
  └──────────────────────────────────────────────────────────────────────┘
-->

<div align="center">

<!-- <a href="#get-the-book"><img src="assets/cover.jpg" alt="Data Engineering for LLM Applications book cover" width="220"></a> -->

# Data Engineering for LLM Applications

**The code from the book: every listing, chapter by chapter**

[![Get the book on Amazon](https://img.shields.io/badge/Get%20the%20book-Amazon-FF9900?style=for-the-badge&logo=amazon&logoColor=white)][book]

![Chapters](https://img.shields.io/badge/chapters-20-2563eb)
![Listings](https://img.shields.io/badge/listings-184-2563eb)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-pgvector-4169E1?logo=postgresql&logoColor=white)
![Airflow](https://img.shields.io/badge/Apache-Airflow-017CEE?logo=apacheairflow&logoColor=white)
[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a)](LICENSE)

</div>

---

## About the book

Most LLM applications fail on their **data**, not on the model: stale documents, broken tables, duplicate chunks, leaked personal data, vectors from the wrong model, evaluation sets that quietly leak into the index.

*Data Engineering for LLM Applications* treats the data behind retrieval, fine-tuning and agents as a real data-engineering problem. Across 20 chapters it builds one production-grade pipeline, from raw PDFs, HTML, email and database records to a permission-aware hybrid search index, versioned evaluation and training sets, and data served to AI agents over MCP. Each stage is contracted, tested, observable and safe to rerun.

## Get the book

<!-- The link used here is defined once, at the bottom of this file ([book]: ...). -->

📖 **[Data Engineering for LLM Applications on Amazon][book]**

If the code here helps you, a rating or review on Amazon helps other readers find the book.

## What's in this repository

Every code listing in the book, **exactly as printed**: one file per listing, one folder per chapter, numbered in the order the chapter shows them.

```text
.
├── ch01/
│   ├── README.md          ← chapter index: what each listing shows
│   ├── listing-01.sh      ← Listing 1.1
│   ├── listing-02.txt     ← Listing 1.2
│   └── ...
├── ch02/
│   └── ...
└── ch20/
```

So **Listing 9.4** in the book is [`ch09/listing-04.py`](ch09/listing-04.py). Each chapter folder has a README that lists every listing with a one-line summary.

> [!NOTE]
> These are **excerpts**, not standalone scripts. As in the book, a listing shows the code that matters for the point being made and leaves out imports and surrounding helpers. Some lines are wrapped to fit the printed page.

### File types

The extension tells you what a listing is, so GitHub highlights it correctly:

| Extension | What it holds | Count |
|---|---|---:|
| `.py` | Python: pipeline stages, contracts, tests | 88 |
| `.sh` | Commands to run in a terminal (`make …`, `uv run …`) | 29 |
| `.txt` | Console output, logs and directory layouts | 26 |
| `.sql` | SQL: schema, functions, policies and queries (some followed by their `psql` output) | 23 |
| `.toml` | Pipeline stage files, policies and targets | 11 |
| `.yaml` / `.dockerfile` | Docker Compose services and the Airflow image | 3 |
| `.json` | A tool result and a training-example record | 2 |
| `.md` | A parsed table and an operations runbook | 2 |

## Chapters

| # | Chapter | Listings | Highlights |
|:-:|---|:-:|---|
| 1 | [Why LLM Applications Fail on Data](ch01/) | 7 | Companion project, stack, synthetic corpus |
| 2 | [Data Contracts for LLM Applications](ch02/) | 11 | Pydantic contracts, freshness and deletion targets |
| 3 | [Reference Architecture and the Companion Project](ch03/) | 8 | Docker Compose, Airflow image, DAG factory |
| 4 | [Ingesting Documents and Records](ch04/) | 10 | Hash-based change detection, idempotent staging |
| 5 | [Parsing Documents: Layout, Tables and OCR](ch05/) | 10 | pdfplumber tables as Markdown, Tesseract OCR |
| 6 | [Cleaning, Normalisation and Deduplication](ch06/) | 11 | Unicode cleaning, language ID, MinHash |
| 7 | [Chunking as Data Modelling](ch07/) | 11 | Heading- and table-aware chunking |
| 8 | [Document Identity, Metadata and Lineage](ch08/) | 11 | Stable IDs, versions, content-addressed archive |
| 9 | [Embedding Pipelines at Scale](ch09/) | 14 | Embedding cache, model guard, Spark |
| 10 | [Loading Vector Indexes for Hybrid Search](ch10/) | 9 | pgvector HNSW, filtered and hybrid search (RRF) |
| 11 | [Freshness: Change Data Capture, Updates and Deletions](ch11/) | 11 | Watermarks, deletion guards, erasure, Debezium |
| 12 | [Orchestration, Backfills and Idempotency](ch12/) | 11 | Run ledger, atomic commits, backfills |
| 13 | [Data Quality for LLM Data](ch13/) | 9 | Count checks, drift, blocking quality gate |
| 14 | [Testing LLM Data Pipelines](ch14/) | 4 | Test databases, golden files |
| 15 | [Privacy, Security and Permission-Aware Data](ch15/) | 7 | PII redaction, row-level security, access log |
| 16 | [Evaluation Datasets and Feedback Loops](ch16/) | 11 | Versioned eval sets, leak checks, recall@k, MRR |
| 17 | [Fine-Tuning and Synthetic Data Preparation](ch17/) | 11 | Leak-free splits, decontamination, JSONL releases |
| 18 | [Data for AI Agents and MCP Tools](ch18/) | 6 | Semantic layer, freshness-bounded MCP tools |
| 19 | [Cost and Performance Engineering](ch19/) | 6 | Cost projections, latency benchmark |
| 20 | [Operating LLM Data Pipelines in Production](ch20/) | 6 | Service-target checks, runbooks |

## Technology used in the listings

| Area | Tools |
|---|---|
| Language and testing | Python 3.12, uv, Pydantic, pytest, Hypothesis |
| Storage and search | PostgreSQL, pgvector (HNSW), Postgres full-text search, row-level security |
| Orchestration | Apache Airflow, Docker Compose, Make |
| Parsing | pdfplumber, pypdf, Tesseract OCR |
| Embeddings | fastembed (BAAI/bge-small-en-v1.5), Apache Spark |
| Change data capture | Debezium, Kafka |
| Agents | Model Context Protocol (MCP) |

## Download and reuse

The code is released under the [MIT License](LICENSE): you are free to copy, adapt and use it in your own projects, commercial ones included. Download everything with **Code → Download ZIP** above, or clone it:

```bash
git clone https://github.com/masud-dot/data-engineering-for-llm-applications.git
```

The license covers the code in this repository. The book's text and figures remain © the author.

## Feedback and errata

Found a typo, a listing that doesn't match the book, or something unclear? Please [open an issue](../../issues). Include the listing number (for example, *Listing 7.3*) and, if you can, the page.

---

<div align="center">

**[📖 Get *Data Engineering for LLM Applications*][book]**

</div>

<!-- ▼▼▼ BOOK LINK: replace the URL below with your KDP / Amazon product page (e.g. https://www.amazon.com/dp/B0XXXXXXXX) ▼▼▼ -->
[book]: https://www.amazon.com/s?k=Data+Engineering+for+LLM+Applications
