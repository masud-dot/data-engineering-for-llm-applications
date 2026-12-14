DEFAULT = "llmdata.parse:PlumberParser"


def parse_one(
    kind: str, path: Path | None, raw: str, parser: PdfParser
) -> tuple[str, int]:
    if kind == "record" or path is None:
        return raw, 0
    if kind == "pdf":
        return pdf_text(path, parser)
    if kind == "html":
        return html_text(path.read_text(encoding="utf-8")), 0
    return eml_text(path.read_bytes()), 0


def run(ctx: Context) -> None:
    parser = load_object(str(ctx.params.get("pdf", DEFAULT)))()
    landing, scanned = ctx.settings.data_dir / "landing", 0
    with connect(ctx.settings.dsn) as conn:
        rows = conn.execute(
            "SELECT doc_key, kind, ref, raw FROM staged"
            " WHERE run_id = %s AND op = 'upsert'"
            " AND parsed IS NULL"
            " ORDER BY doc_key",
            (ctx.run_id,),
        ).fetchall()
        for i, (key, kind, ref, raw) in enumerate(rows, 1):
            path = landing / ref if ref else None
            text, pages = parse_one(
                kind, path, raw or "", parser
            )
            scanned += pages
            conn.execute(
                "UPDATE staged SET parsed = %s"
                " WHERE run_id = %s AND doc_key = %s",
                (text, ctx.run_id, key),
            )
            if i % 20 == 0:
                # a retry resumes after this batch
                conn.commit()
    print(
        f"parsed {len(rows)} documents; {scanned} pages by OCR"
    )
