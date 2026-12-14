LATEST = (  # each published document's newest cleaned text
    "SELECT cleaned FROM (SELECT DISTINCT ON (s.doc_key)"
    " s.doc_key, s.op, s.cleaned FROM staged s"
    " JOIN ledger l USING (run_id)"
    " ORDER BY s.doc_key, l.started_at DESC) latest"
    " JOIN documents USING (doc_key) WHERE op = 'upsert'"
)


def plan(conn: Conn, size: int) -> Facts:
    """The index a chunk size would build, without
    building it."""
    stages = spec.load(settings().pipelines_dir, "documents")
    rule = next(
        s.params for s in stages if s.name == "40-chunk"
    )
    heading, now = (
        re.compile(str(rule["headings"])), measure(conn)
    )
    texts = [t or "" for (t,) in conn.execute(LATEST)]
    pieces = [p for t in texts for p in chunk(t, size, heading)]
    chars = sum(len(p.text) for p in pieces)
    fixed = (now.bytes - now.chars) / max(now.chunks, 1)
    stored = int(
        fixed * len(pieces) + chars
    )  # vectors scale by count
    return Facts(len(texts), len(pieces), chars, stored)
