def erase(key: str, request: str) -> list[str]:
    """Remove a document and its copies from every store."""
    cfg = settings()
    with connect(cfg.dsn) as conn:  # one transaction
        copies = column(
            conn,
            "SELECT doc_key FROM documents"
            " WHERE meta #>> '{duplicate_of,doc_key}' = %s",
            key,
        )
        keys = [key, *sorted(copies)]
        for sql in ERASE:
            conn.execute(sql, {"k": keys, "r": request})
        gone = column(
            conn,
            "DELETE FROM versions WHERE doc_key = ANY(%s)"
            " RETURNING content_hash",
            keys,
        )
        gone -= column(
            conn,
            "SELECT content_hash FROM versions"
            " WHERE content_hash = ANY(%s)",
            sorted(gone),
        )
        paths = [cfg.data_dir / "archive" / h[:2] / h
                 for h in gone]
        paths += [
            cfg.data_dir / "landing" / k.split(":", 1)[1]
            for k in keys
            if k.startswith("file:")
        ]
        for path in paths:  # before commit, so a rerun finishes
            path.unlink(missing_ok=True)
    return keys
