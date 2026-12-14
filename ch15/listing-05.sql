SET llmdata.region = 'north';
SET llmdata.role = 'underwriter';
SELECT chunk_id, distance FROM reader_search($1, 5);
