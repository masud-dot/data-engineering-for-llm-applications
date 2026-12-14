CREATE FUNCTION search(
  query vector(384), reader_region text, reader_role text,
  k int DEFAULT 5
) RETURNS TABLE (chunk_id text, doc_key text, section text,
                 text text, distance float8)
LANGUAGE sql STABLE
SET hnsw.iterative_scan = relaxed_order  -- keep scanning
-- past filters
AS $$
  WITH found AS MATERIALIZED (
    SELECT s.chunk_id, s.doc_key, s.section, s.text,
           s.embedding <=> query AS distance
    FROM search_chunks s
    WHERE s.region = reader_region
      AND s.roles @> ARRAY[reader_role]
    ORDER BY s.embedding <=> query
    LIMIT k
  )
  SELECT * FROM found ORDER BY distance
$$;
