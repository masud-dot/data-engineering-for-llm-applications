BASELINE = (
    "SELECT q.value FROM quality_results q"
    " JOIN ledger l ON l.run_id = q.run_id"
    " JOIN quality_results d ON d.run_id = q.run_id"
    " AND d.name = 'documents' AND d.scope = %(origin)s"
    " WHERE l.status = 'succeeded' AND q.name = %(name)s"
    " AND q.scope = %(scope)s AND d.value >= %(min_docs)s"
    " ORDER BY l.finished_at DESC LIMIT %(window)s"
)
RELATIVE = {"characters per document"}  # others: shares


def drift(
    conn: Conn,
    now: dict[tuple[str, str], float],
    p: dict[str, Any],
) -> list[Result]:
    """Compare each measure with recent good runs."""
    results = []
    for (name, scope), value in sorted(now.items()):
        origin = scope
        if name == "share of claims":
            origin = "claims"
        if (
            name == "documents"
            or now["documents", origin] < p["min_docs"]
        ):
            continue  # too few documents to judge
        args = p | {"name": name, "scope": scope,
                    "origin": origin}
        rows = conn.execute(BASELINE, args)
        past = [float(v) for (v,) in rows]
        if not past:
            continue  # nothing to compare with yet
        base = statistics.median(past)
        change = abs(value - base)
        bound = p["max_share_change"]
        if name in RELATIVE:
            change /= base or 1.0
            bound = p["max_change"]
        passed = change <= bound
        results.append(Result(
            f"{name} drift", scope, change, bound, passed
        ))
    return results
