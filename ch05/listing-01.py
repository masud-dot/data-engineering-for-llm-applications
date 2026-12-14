class PdfParser(Protocol):
    """Anything that turns a PDF into one text per page."""

    def pages(self, path: Path) -> list[str]: ...


class PypdfParser:
    """Words in reading order; a table becomes plain lines."""

    def pages(self, path: Path) -> list[str]:
        return [
            p.extract_text() or ""
            for p in PdfReader(path).pages
        ]


class PlumberParser:
    """Words in reading order; a ruled table becomes
    Markdown."""

    def pages(self, path: Path) -> list[str]:
        with pdfplumber.open(path) as pdf:
            return [page_text(page) for page in pdf.pages]
