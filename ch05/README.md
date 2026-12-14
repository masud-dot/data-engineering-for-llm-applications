# Chapter 5: Parsing Documents: Layout, Tables and OCR

> Pluggable PDF parsers, tables rendered as Markdown in reading order, and an OCR fallback for scanned pages.

Code listings from Chapter 5 of *Data Engineering for LLM Applications*, printed exactly as they appear in the book. [Get the book](../README.md#get-the-book).

| Listing | File | Type | What it shows |
|:-------:|------|------|---------------|
| 5.1 | [`listing-01.py`](listing-01.py) | Python | The `PdfParser` protocol with pypdf and pdfplumber implementations |
| 5.2 | [`listing-02.py`](listing-02.py) | Python | Rendering ruled tables as Markdown, in reading order |
| 5.3 | [`listing-03.md`](listing-03.md) | Markdown | A parsed schedule table, as Markdown |
| 5.4 | [`listing-04.py`](listing-04.py) | Python | OCR fallback for scanned pages with Tesseract |
| 5.5 | [`listing-05.py`](listing-05.py) | Python | The parse stage for PDF, HTML, email and records |
| 5.6 | [`listing-06.sh`](listing-06.sh) | Shell | Reset and parse the corpus |
| 5.7 | [`listing-07.txt`](listing-07.txt) | Output / text | Parse stage output |
| 5.8 | [`listing-08.sql`](listing-08.sql) | SQL | Inspect the parsed text of a scanned endorsement |
| 5.9 | [`listing-09.py`](listing-09.py) | Python | Parser tests against golden text, including OCR |
| 5.10 | [`listing-10.sh`](listing-10.sh) | Shell | Verify Chapter 5 |

---

[← Chapter 4](../ch04/) · [Contents](../README.md#chapters) · [Chapter 6 →](../ch06/)
