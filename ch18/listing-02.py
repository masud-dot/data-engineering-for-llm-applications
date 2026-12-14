SOURCE = (
    "SELECT claim_id, policy_id, region, status, updated_at,"
    " transaction_timestamp() FROM claims "
    "WHERE deleted_at IS NULL"
)
COPY = (
    "INSERT INTO agent.claim_facts "
    "VALUES (%s, %s, %s, %s, %s, %s)"
)


def sync(ctx: Context) -> None:
    """Replace the agent's copy of claim facts
    in one transaction."""
    with connect(
        ctx.settings.source_dsn, vectors=False
    ) as source:
        rows = source.execute(SOURCE).fetchall()
    with connect(ctx.settings.dsn) as conn:
        conn.execute("DELETE FROM agent.claim_facts")
        with conn.cursor() as cur:
            cur.executemany(COPY, rows)
    print(f"claim facts: {len(rows)} claims copied")
