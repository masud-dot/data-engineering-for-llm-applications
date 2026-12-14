COUNTS = {  # each counts problems in a run; each must find none
    "documents without chunks": (
        "SELECT count(*) FROM staged s WHERE s.run_id = %(r)s"
        " AND s.op = 'upsert' AND NOT EXISTS (SELECT 1"
        " FROM staged_chunks c WHERE c.run_id = s.run_id"
        " AND c.doc_key = s.doc_key)"
    ),
    "chunks without ids or vectors": (
        "SELECT count(*) FROM staged_chunks"
        " WHERE run_id = %(r)s"
        " AND (chunk_id IS NULL OR embedding IS NULL)"
    ),
    "oversized chunks": (
        "SELECT count(*) FROM staged_chunks"
        " WHERE run_id = %(r)s"
        " AND length(text) > %(max_chunk_chars)s"
    ),
    "vectors off unit length": (
        "SELECT count(*) FROM staged_chunks"
        " WHERE run_id = %(r)s"
        " AND abs(vector_norm(embedding) - 1) > 0.01"
    ),
    "vectors shared by different texts": (
        "SELECT count(*) FROM (SELECT embedding"
        " FROM staged_chunks WHERE run_id = %(r)s"
        " GROUP BY embedding"
        " HAVING count(DISTINCT text) > 1) AS shared"
    ),
    "documents that lost text": (
        "SELECT count(*) FROM (SELECT doc_key,"
        " sum(length(text)) n FROM staged_chunks"
        " WHERE run_id = %(r)s GROUP BY doc_key) s"
        " JOIN (SELECT doc_key, sum(length(text)) n"
        " FROM chunks GROUP BY doc_key) i USING (doc_key)"
        " WHERE s.n < i.n * (1 - %(max_shrink)s)"
    ),
}
