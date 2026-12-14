SELECT doc_key, section,
       round(distance::numeric, 3) AS distance
FROM search((SELECT embedding FROM chunks
             WHERE doc_key =
               'file:guidelines/south/GL-0001.html'
             ORDER BY ordinal LIMIT 1),
            'north', 'underwriter', 3);
              doc_key               |   section   | distance
------------------------------------+-------------+----------
 file:wordings/north/WRD-0032.pdf   | 4. Claims   |    0.325
 file:guidelines/north/GL-0040.html | ## Appetite |    0.354
 file:guidelines/north/GL-0008.html | ## Appetite |    0.372
