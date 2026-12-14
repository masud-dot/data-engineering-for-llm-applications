# Chapter 3: Reference Architecture and the Companion Project

> The Docker Compose stack (Postgres + pgvector, Airflow), the Airflow image, stage files and the DAG factory.

Code listings from Chapter 3 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 3.1 | [`listing-01.yaml`](listing-01.yaml) | YAML | Docker Compose: the Postgres service |
| 3.2 | [`listing-02.yaml`](listing-02.yaml) | YAML | Docker Compose: the Airflow service and volumes |
| 3.3 | [`listing-03.dockerfile`](listing-03.dockerfile) | Dockerfile | Dockerfile for the Airflow image (Tesseract and uv) |
| 3.4 | [`listing-04.toml`](listing-04.toml) | TOML | Stage file for the smoke-test stage |
| 3.5 | [`listing-05.py`](listing-05.py) | Python | Loading a pipeline's stage files up to a given chapter |
| 3.6 | [`listing-06.py`](listing-06.py) | Python | DAG factory: one Airflow DAG per pipeline |
| 3.7 | [`listing-07.sh`](listing-07.sh) | Shell | Start the stack up to Chapter 3 and list the stages |
| 3.8 | [`listing-08.sh`](listing-08.sh) | Shell | Verify Chapter 3 |

---

[← Chapter 2](../ch02/) · [Contents](../README.md#chapters) · [Chapter 4 →](../ch04/)
