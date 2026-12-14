REMEMBER = (
    "INSERT INTO embedding_cache (model, text_hash, embedding)"
    " VALUES (%s, %s, %s) ON CONFLICT DO NOTHING"
)


def cached(
    conn: Conn, embedder: Embedder, model: str, texts: list[str]
) -> tuple[list[Vector], int]:
    """Vectors for texts, computing only unseen ones."""
    keys = [
        hashlib.sha256(t.encode()).hexdigest() for t in texts
    ]
    found = {
        str(k): np.asarray(v.to_numpy(), dtype=np.float32)
        for k, v in conn.execute(
            "SELECT text_hash, embedding FROM embedding_cache"
            " WHERE model = %s AND text_hash = ANY(%s)",
            (model, keys),
        )
    }
    hits = sum(k in found for k in keys)
    todo = [i for i, k in enumerate(keys) if k not in found]
    if todo:
        fresh = embedder.embed([texts[i] for i in todo])
        rows = [
            (model, keys[i], v)
            for i, v in zip(todo, fresh, strict=True)
        ]
        with conn.cursor() as cur:
            cur.executemany(REMEMBER, rows)
        found.update({key: vec for _, key, vec in rows})
    return [found[k] for k in keys], hits
