HITS = (
    "SELECT c.text FROM hybrid_search(%s, %s, %s, %s, %s) h"
    " JOIN search_chunks c USING (chunk_id)"
    " ORDER BY h.score DESC, chunk_id"
)


def rank(
    conn: Conn, vector: Any, item: tuple[Any, ...], k: int
) -> int:
    """Position of the first result with the evidence, or 0."""
    _, question, region, role, evidence = item
    args = (question, vector, region, role, k)
    rows = conn.execute(HITS, args)
    found = [
        n
        for n, (text,) in enumerate(rows, 1)
        if evidence in text
    ]
    return found[0] if found else 0
