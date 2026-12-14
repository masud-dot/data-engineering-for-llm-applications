def run(ctx: Context) -> None:
    landing, totals = (
        ctx.settings.data_dir / "landing",
        Counter[str](),
    )
    with connect(ctx.settings.dsn) as conn:
        rows = conn.execute(
            "SELECT doc_key, kind, ref, cleaned, meta"
            " FROM staged WHERE run_id = %s"
            " AND op = 'upsert' ORDER BY doc_key",
            (ctx.run_id,),
        ).fetchall()
        for key, kind, ref, text, meta in rows:
            path = landing / ref if ref else None
            names = known_names(kind, path, text)
            clean, found = redact(text, names)
            left, _ = redact(clean, names)
            if left != clean:
                raise PrivacyError(
                    f"{key}: personal data left"
                )
            if found or "pii" not in meta:  # rerun keeps counts
                meta = meta | {"pii": dict(found)}
            conn.execute(
                "UPDATE staged SET cleaned = %s, meta = %s"
                " WHERE run_id = %s AND doc_key = %s",
                (clean, Jsonb(meta), ctx.run_id, key),
            )
            totals += found
    print(f"redacted {dict(totals)} in {len(rows)} documents")
