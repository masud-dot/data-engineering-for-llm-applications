ALTER TABLE staged_chunks
    ADD COLUMN section text NOT NULL DEFAULT '';
ALTER TABLE chunks
    ADD COLUMN section text NOT NULL DEFAULT '';
