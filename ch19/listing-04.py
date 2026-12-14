QUESTIONS = (
    "SELECT question, region, role FROM evals.items"
    " ORDER BY version DESC, item_id LIMIT %s"
)
SEARCH = "SELECT * FROM hybrid_search(%s, %s, %s, %s, %s)"


def bench(
    conn: Conn, embedder: Embedder, n: int = 40, k: int = 5
) -> dict[str, float]:
    """Milliseconds per question, embedding plus search."""
    times = []
    for question, region, role in conn.execute(QUESTIONS, (n,)):
        start = time.perf_counter()
        [vector] = embedder.embed([question])
        conn.execute(
            SEARCH, (question, vector, region, role, k)
        )
        times.append((time.perf_counter() - start) * 1000)
    cuts = statistics.quantiles(times, n=20)
    return {
        "questions": len(times),
        "p50_ms": round(statistics.median(times), 1),
        "p95_ms": round(cuts[18], 1),
    }
