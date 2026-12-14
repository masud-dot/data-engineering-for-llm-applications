def reembed(
    conn: Conn, embedder: Embedder, batch: int = 64
) -> int:
    """Embed every published chunk again; switch at once."""
    model = model_id(embedder)
    conn.execute(
        "LOCK TABLE chunks IN SHARE ROW EXCLUSIVE MODE"
    )
    conn.execute(
        "CREATE TEMP TABLE fresh (chunk_id text PRIMARY KEY,"
        " embedding vector(384)) ON COMMIT DROP"
    )
    rows = conn.execute(
        "SELECT chunk_id, text FROM chunks"
    ).fetchall()
    for start in range(0, len(rows), batch):
        part = rows[start : start + batch]
        vectors, _ = cached(
            conn, embedder, model, [t for _, t in part]
        )
        with conn.cursor() as cur:
            cur.executemany(
                "INSERT INTO fresh VALUES (%s, %s)",
                [
                    (c, v)
                    for (c, _), v in zip(
                        part, vectors, strict=True
                    )
                ],
            )
    conn.execute(
        "UPDATE chunks c SET embedding = f.embedding,"
        " embedding_model = %s FROM fresh f"
        " WHERE f.chunk_id = c.chunk_id",
        (model,),
    )
    return len(rows)
