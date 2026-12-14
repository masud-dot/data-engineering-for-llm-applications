SELECT run_id, count(*) FROM staged
GROUP BY run_id ORDER BY run_id;
 run_id | count
--------+-------
 demo-1 |   520
 demo-2 |   520
