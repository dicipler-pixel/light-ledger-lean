SELECT label, "order", nclasses, name, tex_name FROM gps_transitive WHERE label IN ('24T7418')
;;
SELECT count(*) AS n_fields, min(degree) AS deg FROM nf_fields WHERE galois_label = '24T7418'
