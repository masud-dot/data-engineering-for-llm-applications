CREATE TABLE versions (
  doc_id text NOT NULL,
  version text NOT NULL,
  doc_key text NOT NULL,
  origin text NOT NULL,
  content_hash text NOT NULL,
  ref text NOT NULL DEFAULT '',
  meta jsonb NOT NULL DEFAULT '{}',
  first_run text NOT NULL,
  first_seen timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (doc_id, version)
);
