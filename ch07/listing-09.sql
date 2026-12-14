SELECT ordinal, section, length(text) AS chars
FROM staged_chunks
WHERE run_id = 'k-1'
  AND doc_key = 'file:wordings/east/WRD-0022.pdf'
ORDER BY ordinal;
 ordinal |    section    | chars
---------+---------------+-------
       0 | 1. Cover      |   826
       1 | 2. Conditions |   439
       2 | 3. Exclusions |   521
       3 | 4. Claims     |   559
       4 | 5. Complaints |   651
