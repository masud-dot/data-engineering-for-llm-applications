# A page with less text than this is read as a scan.
MIN_CHARS = 20


def ocr_page(path: Path, index: int, dpi: int = 300) -> str:
    with pdfplumber.open(path) as pdf:
        image = pdf.pages[index].to_image(
            resolution=dpi
        ).original
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "page.png"
        image.save(png)
        done = subprocess.run(
            ["tesseract", str(png), "stdout", "--psm", "6"],
            capture_output=True,
            text=True,
            check=True,
        )
    return done.stdout


def pdf_text(path: Path, parser: PdfParser) -> tuple[str, int]:
    """Every page of a PDF, and how many needed OCR."""
    pages, scanned = parser.pages(path), 0
    for i, text in enumerate(pages):
        if len(text.strip()) < MIN_CHARS:
            pages[i], scanned = ocr_page(path, i), scanned + 1
    return "\n\n".join(pages), scanned
