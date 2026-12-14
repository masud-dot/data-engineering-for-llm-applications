def apply_doc(
    conn: Conn, run_id: str, key: str, op: str
) -> None:
    """Replace one document; the caller owns the transaction."""
    conn.execute(
        "DELETE FROM documents WHERE doc_key = %s", (key,)
    )
    if op == "delete":
        conn.execute(
            "INSERT INTO tombstones (doc_key, run_id, reason)"
            " VALUES (%s, %s, 'deleted')"
            " ON CONFLICT DO NOTHING",
            (key, run_id),
        )
        return
    conn.execute(
        "INSERT INTO documents "
        "(doc_key, doc_id, version, origin,"
        " meta, run_id) SELECT doc_key, doc_id,"
        " version, origin,"
        " meta, run_id FROM staged WHERE run_id = %s"
        " AND doc_key = %s",
        (run_id, key),
    )
    conn.execute(
        "INSERT INTO chunks (chunk_id, doc_key,"
        " ordinal, section,"
        " text, embedding, embedding_model, meta, run_id)"
        " SELECT c.chunk_id, c.doc_key, c.ordinal, c.section,"
        " c.text,"
        " c.embedding, c.embedding_model, s.meta - 'minhash',"
        " c.run_id"
        " FROM staged_chunks c JOIN staged s"
        " USING (run_id, doc_key)"
        " WHERE c.run_id = %s AND c.doc_key = %s",
        (run_id, key),
    )
