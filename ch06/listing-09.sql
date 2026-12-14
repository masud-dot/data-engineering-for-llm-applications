SELECT split_part(doc_key, '/', 3) AS copy,
  split_part(meta -> 'duplicate_of' ->> 'doc_key', '/', 3)
    AS original
FROM staged
WHERE run_id = 'c-1' AND meta ? 'duplicate_of'
ORDER BY doc_key;
     copy     |   original
--------------+--------------
 WRD-0005.pdf | WRD-0001.pdf
 WRD-0009.pdf | WRD-0001.pdf
 WRD-0013.pdf | WRD-0001.pdf
