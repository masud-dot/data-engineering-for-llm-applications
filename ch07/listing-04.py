def run(ctx: Context) -> None:
    size = int(ctx.params.get("size", 900))
    pattern = str(ctx.params.get("headings", "(?!)"))
    heading = re.compile(pattern)
    total = 0
    with connect(ctx.settings.dsn) as conn:
        conn.execute(
            "DELETE FROM staged_chunks WHERE run_id = %s",
            (ctx.run_id,),
        )
        rows = conn.execute(
            "SELECT doc_key, cleaned FROM staged"
            " WHERE run_id = %s AND op = 'upsert'"
            " ORDER BY doc_key",
            (ctx.run_id,),
        ).fetchall()
        for key, cleaned in rows:
            pieces = chunk(cleaned or "", size, heading)
            for ordinal, piece in enumerate(pieces):
                conn.execute(
                    "INSERT INTO staged_chunks"
                    " (run_id, doc_key, ordinal, section, text)"
                    " VALUES (%s, %s, %s, %s, %s)",
                    (
                        ctx.run_id,
                        key,
                        ordinal,
                        piece.section,
                        piece.text,
                    ),
                )
            total += len(pieces)
    print(f"{total} chunks from {len(rows)} documents")
