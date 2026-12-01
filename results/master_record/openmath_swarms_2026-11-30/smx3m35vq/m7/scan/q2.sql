SELECT lmfdb_label, iso_nlabel, ainvs, conductor, rank, analytic_rank, torsion, torsion_structure, cm, jinv, "signD", bad_primes FROM ec_curvedata WHERE lmfdb_label = '37.a1'
;;
SELECT label, modulus, orbit, conductor, "order", is_primitive, is_real FROM char_dirichlet WHERE modulus IN (7,19,13,151,4561) AND "order" = 3 ORDER BY modulus, orbit
;;
SELECT label, level, weight, char_orbit_label, hecke_orbit_code, dim, trace_display FROM mf_newforms WHERE level = 37 AND weight = 2
