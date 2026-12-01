SELECT label, coeffs, disc_abs, disc_sign, galois_label, class_number, class_group, r2, degree, is_galois, gal_is_cyclic, ramps, used_grh, "index" FROM nf_fields WHERE label = '2.0.3.1'
;;
SELECT lmfdb_label, iso_nlabel, ainvs, conductor, rank, analytic_rank, torsion, torsion_structure, cm, jinv, signD FROM ec_curvedata WHERE lmfdb_label = '37.a1'
;;
SELECT label, modulus, orbit, conductor, "order", is_even, is_primitive, is_real FROM char_dirichlet WHERE modulus IN (3, 7, 13) ORDER BY modulus, orbit
