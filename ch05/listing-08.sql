SELECT left(parsed, 60) FROM staged
WHERE run_id = 'p-1'
  AND doc_key = 'file:endorsements/east/END-0002.pdf';
