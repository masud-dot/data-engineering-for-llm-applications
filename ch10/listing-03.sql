CREATE FUNCTION hybrid_search(
  words_query text, query vector(384), reader_region text,
  reader_role text, k int DEFAULT 5
) RETURNS TABLE (chunk_id text, doc_key text, section text,
                 score float8)
LANGUAGE sql STABLE
AS $$
  WITH allowed AS (
    SELECT * FROM search_chunks s
    WHERE s.region = reader_region
      AND s.roles @> ARRAY[reader_role]
  ), by_meaning AS (
    SELECT chunk_id, rank() OVER (ORDER BY distance) AS r
    FROM search(query, reader_region, reader_role, 50)
  ), by_words AS (
    SELECT a.chunk_id,
           rank() OVER (ORDER BY ts_rank_cd(a.words, q) DESC)
             AS r
    FROM allowed a,
    websearch_to_tsquery('english', words_query) q
    WHERE a.words @@ q
    ORDER BY ts_rank_cd(a.words, q) DESC
    LIMIT 50
  )
  SELECT a.chunk_id, a.doc_key, a.section,
         sum(1.0 / (60 + x.r)) AS score
         -- reciprocal rank fusion
  FROM (SELECT * FROM by_meaning
        UNION ALL SELECT * FROM by_words) x
  JOIN allowed a USING (chunk_id)
  GROUP BY a.chunk_id, a.doc_key, a.section
  ORDER BY score DESC, a.chunk_id
  LIMIT k
$$;
