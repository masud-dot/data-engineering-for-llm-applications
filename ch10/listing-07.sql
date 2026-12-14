SELECT doc_key
FROM hybrid_search('yswiriant',
  (SELECT embedding FROM chunks
   WHERE doc_key = 'file:guidelines/south/GL-0001.html'
   ORDER BY ordinal LIMIT 1),
  'east', 'claims', 3);
