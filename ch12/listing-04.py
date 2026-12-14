OLDER_CODE = (
    "SELECT d.doc_key, d.version FROM documents d"
    " LEFT JOIN ledger l ON l.run_id = d.run_id"
    " WHERE l.code IS DISTINCT FROM ("
    "   SELECT code FROM ledger WHERE run_id = %(run)s)"
    " AND (%(origin)s = '' OR d.origin = %(origin)s)"
    " ORDER BY d.doc_key"
)
