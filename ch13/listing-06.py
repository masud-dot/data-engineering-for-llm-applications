SAMPLE = (
    "SELECT chunk_id, embedding, region, roles[1]"
    " FROM search_chunks ORDER BY md5(chunk_id) LIMIT %s"
)


def index_check(size: int = 50, k: int = 5) -> dict[str, Any]:
    """Can search() find sampled chunks by their vectors?"""
    with connect(settings().dsn) as conn:
        rows = conn.execute(SAMPLE, (size,)).fetchall()
        found = 0
        for chunk_id, vector, region, role in rows:
            hits = conn.execute(
                "SELECT chunk_id FROM search(%s, %s, %s, %s)",
                (vector, region, role, k),
            ).fetchall()
            found += (chunk_id,) in hits
    recall = found / len(rows) if rows else 1.0
    return {"sampled": len(rows), "found": found,
            "recall": recall}
