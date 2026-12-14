-- Readers get chunks only through row-level security:
-- the database enforces region and role on every chunk,
-- whoever asks.
DO $$ BEGIN
  CREATE ROLE llmdata_reader NOLOGIN;
EXCEPTION WHEN duplicate_object THEN NULL;
END $$;
GRANT USAGE ON SCHEMA public TO llmdata_reader;
GRANT SELECT ON chunks, documents, search_chunks
  TO llmdata_reader;
ALTER VIEW search_chunks SET (security_invoker = true);
ALTER TABLE chunks ENABLE ROW LEVEL SECURITY;
CREATE POLICY reader_access ON chunks
FOR SELECT TO llmdata_reader
USING (
  region = current_setting('llmdata.region', true)
  AND roles @> ARRAY[
    current_setting('llmdata.role', true)
  ]
);
