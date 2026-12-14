TEXTS = (
    "SELECT encode(sha256(convert_to(text, 'UTF8')), 'hex')"
    " FROM {} WHERE doc_key = ANY(%(k)s)"
)
ERASE = [
    "DELETE FROM embedding_cache WHERE text_hash IN ("
    + TEXTS.format("chunks")
    + " UNION "
    + TEXTS.format("staged_chunks")
    + ")",
    "DELETE FROM documents WHERE doc_key = ANY(%(k)s)",
    "DELETE FROM staged_chunks WHERE doc_key = ANY(%(k)s)",
    "DELETE FROM staged WHERE doc_key = ANY(%(k)s)",
    "INSERT INTO tombstones (doc_key, run_id, reason, request)"
    " SELECT k, 'erase:' || %(r)s, 'erased', %(r)s"
    " FROM unnest(%(k)s::text[]) AS k ON CONFLICT DO NOTHING",
]
