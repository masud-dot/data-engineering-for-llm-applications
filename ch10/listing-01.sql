ALTER TABLE chunks
  ADD COLUMN region text
    GENERATED ALWAYS AS (meta ->> 'region') STORED,
  ADD COLUMN roles text[]
    GENERATED ALWAYS AS (text_array(meta -> 'roles')) STORED,
  ADD COLUMN words tsvector
    GENERATED ALWAYS AS (to_tsvector('english', text)) STORED;
CREATE INDEX chunks_region ON chunks (region);
CREATE INDEX chunks_roles ON chunks USING gin (roles);
CREATE INDEX chunks_words ON chunks USING gin (words);
