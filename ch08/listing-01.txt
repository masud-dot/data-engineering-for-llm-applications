IDENTIFY = (  # IDs come from keys, versions from content
    "UPDATE staged SET doc_id = left(encode(sha256(convert_to("
    "origin || '|' || doc_key, 'UTF8')), 'hex'), 16),"
    " version = left(content_hash, 16)"
    " WHERE run_id = %s AND op = 'upsert'"
)
NUMBER = (  # a chunk's ID: document ID, version and ordinal
    "UPDATE staged_chunks c SET chunk_id = s.doc_id || ':'"
    " || s.version || ':' || lpad(c.ordinal::text, 4, '0')"
    " FROM staged s WHERE s.run_id = c.run_id"
    " AND s.doc_key = c.doc_key AND c.run_id = %s"
)
RECORD = (  # first sight of each version;
    # later runs change nothing
    "INSERT INTO versions (doc_id, version, doc_key, origin,"
    " content_hash, ref, meta, first_run)"
    " SELECT doc_id, version, doc_key, origin,"
    " content_hash, ref,"
    " meta - 'minhash', run_id FROM staged"
    " WHERE run_id = %s AND op = 'upsert'"
    " ON CONFLICT DO NOTHING"
)
