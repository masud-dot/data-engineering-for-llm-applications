CREATE FUNCTION refuse_erased() RETURNS trigger
LANGUAGE plpgsql AS $$
BEGIN
  IF EXISTS (SELECT 1 FROM tombstones
             WHERE doc_key = NEW.doc_key AND reason = 'erased')
  THEN
    RAISE EXCEPTION 'document % was erased', NEW.doc_key;
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER documents_not_erased BEFORE INSERT ON documents
FOR EACH ROW EXECUTE FUNCTION refuse_erased();
