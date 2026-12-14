SELECT origin, count(*) FROM documents
GROUP BY origin ORDER BY origin;
    origin    | count
--------------+-------
 claims       |   200
 emails       |   115
 endorsements |    25
 guidelines   |   120
 wordings     |    60
(5 rows)
