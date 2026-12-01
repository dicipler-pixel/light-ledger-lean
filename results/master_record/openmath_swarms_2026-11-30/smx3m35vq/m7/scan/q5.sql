SELECT string_agg((24 - 2*r2)::text, ',' ORDER BY r2) AS r1_values, count(*) AS n FROM nf_fields WHERE galois_label = '24T7418'
;;
SELECT column_name FROM information_schema.columns WHERE table_name = 'gps_transitive' AND (column_name LIKE '%order%' OR column_name LIKE '%class%' OR column_name LIKE '%cyc%' OR column_name LIKE '%degree%' OR column_name = 'label')
