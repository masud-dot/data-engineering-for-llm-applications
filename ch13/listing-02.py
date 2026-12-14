PROFILE = (
    "SELECT origin, count(*), percentile_cont(0.5)"
    " WITHIN GROUP (ORDER BY length(cleaned))"
    " FROM staged WHERE run_id = %(r)s"
    " AND op = 'upsert' GROUP BY origin"
)
REGIONS = (
    "SELECT meta ->> 'region',"
    " count(*)::float / sum(count(*)) OVER ()"
    " FROM staged WHERE run_id = %(r)s"
    " AND op = 'upsert' AND origin = 'claims'"
    " GROUP BY 1"
)
PDFS = (
    "SELECT origin, ref FROM staged WHERE run_id = %(r)s"
    " AND op = 'upsert' AND kind = 'pdf'"
)


def profile(
    conn: Conn, run_id: str, landing: Path
) -> dict[tuple[str, str], float]:
    """This run's measures, by name and by origin or region."""
    found: dict[tuple[str, str], float] = {}
    rows = conn.execute(PROFILE, {"r": run_id})
    for origin, docs, chars in rows:
        found[("documents", origin)] = docs
        found[("characters per document", origin)] = chars
    for region, share in conn.execute(REGIONS, {"r": run_id}):
        found[("share of claims", region)] = share
    pages: Counter[str] = Counter()
    scanned: Counter[str] = Counter()
    for origin, ref in conn.execute(PDFS, {"r": run_id}):
        texts = PypdfParser().pages(landing / ref)
        pages[origin] += len(texts)
        scanned[origin] += sum(
            len(t.strip()) < MIN_CHARS for t in texts
        )
    for origin, total in pages.items():
        found[("share of pages scanned", origin)] = (
            scanned[origin] / total
        )
    return found
