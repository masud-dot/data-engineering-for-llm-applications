TRACE = (
    "SELECT v.doc_key, v.content_hash, v.ref,"
    " v.meta ->> 'edition',"
    " v.first_run, d.version FROM versions v"
    " LEFT JOIN documents d USING (doc_id)"
    " WHERE v.doc_id = %s AND v.version = %s"
)


def trace(
    conn: Conn, chunk_id: str, archive: Path
) -> dict[str, Any]:
    """Where a chunk came from: document, version,
    bytes and run."""
    doc_id, version, _ = chunk_id.split(":")
    row = conn.execute(TRACE, (doc_id, version)).fetchone()
    if row is None:
        raise LookupError(f"no recorded version for {chunk_id}")
    key, digest, ref, edition, run, live = row
    return {
        "document": key,
        "version": version,
        "edition": edition,
        "landed_as": ref,
        "archived": str(archive / digest[:2] / digest),
        "first_run": run,
        "live_version": live,
        "current": live == version,
    }
