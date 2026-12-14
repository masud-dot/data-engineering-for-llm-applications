with conn.cursor(row_factory=dict_row) as cur:
    cur.execute(sql + " ORDER BY claim_id", {"s": since})
    return require(ClaimRecord, cur.fetchall(), "claim_id")
