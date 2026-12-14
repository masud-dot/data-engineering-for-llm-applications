# Every evaluation text, from every set and version.
EVALUATION = (
    "SELECT prompt || ' ' || reference FROM evals.examples"
    " UNION ALL SELECT question || ' ' || evidence"
    " FROM evals.items"
)


def ngrams(text: str, n: int) -> set[tuple[str, ...]]:
    w = words(text)
    return {tuple(w[i : i + n]) for i in range(len(w) - n + 1)}


def decontaminate(ctx: Context) -> None:
    """Drop examples sharing n words in a row with
    evaluation data."""
    name, n = str(ctx.params["name"]), int(ctx.params["n"])
    with connect(ctx.settings.dsn) as conn:
        version = latest(conn, name)
        held: set[tuple[str, ...]] = set()
        for (text,) in conn.execute(EVALUATION):
            held |= ngrams(text, n)
        rows = conn.execute(
            CANDIDATES, (name, version)
        ).fetchall()
        hits = [
            eid for eid, text in rows if ngrams(text, n) & held
        ]
        conn.execute(DROP, (OVERLAP, name, version, hits))
    print(
        f"{name} v{version}: {len(hits)} of {len(rows)} overlap"
    )
