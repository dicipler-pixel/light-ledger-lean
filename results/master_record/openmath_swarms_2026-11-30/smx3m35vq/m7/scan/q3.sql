SELECT count(*) AS n_quadratic_disc3 FROM nf_fields WHERE degree = 2 AND disc_abs = 3
;;
SELECT label, modulus, "order" FROM char_dirichlet WHERE modulus IN (5, 11, 17, 23) AND "order" = 3 ORDER BY modulus
;;
SELECT modulus, "order", count(*) AS orbits FROM char_dirichlet WHERE modulus IN (3, 7, 13, 19, 91, 151, 4561) GROUP BY modulus, "order" ORDER BY modulus, "order"
