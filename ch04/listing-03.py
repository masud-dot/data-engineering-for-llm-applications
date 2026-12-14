def claim_item(record: ClaimRecord) -> SourceItem:
    return SourceItem(
        doc_key=f"claim:{record.claim_id}",
        op="delete" if record.deleted_at else "upsert",
        origin="claims",
        kind="record",
        content_hash=sha256(record.note.encode()),
        raw=record.note,
        meta={
            "region": record.region,
            "roles": ROLES["claims"],
        },
    )


def claim_rows(
    dsn: str,
    since: datetime | None = None,
    live_only: bool = False,
) -> list[ClaimRecord]:
    """Claims changed since a point, checked
    against the contract."""
    sql = (
        "SELECT * FROM claims WHERE (%(s)s::timestamptz IS NULL"
        " OR updated_at > %(s)s::timestamptz)"
    )
    if live_only:
        sql += " AND deleted_at IS NULL"
    with connect(dsn, vectors=False) as conn:
        with conn.cursor(row_factory=dict_row) as cur:
            cur.execute(
                sql + " ORDER BY claim_id", {"s": since}
            )
            return require(
                ClaimRecord, cur.fetchall(), "claim_id"
            )
