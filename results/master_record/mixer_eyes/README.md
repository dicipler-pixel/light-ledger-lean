# Mixer eye records — Erdős 30, 1 December 2026

Jeromie Beasley

Each eye is recorded on its own, on its own clock. Nothing here is combined: the weight between eyes is for the
mixer playback to show. Import each CSV into the Compound Eye Matrix Mixer 5.2 All Eyes (repo operator-first,
branch claude/mixer-5-2-all-eyes) as its own study, then use Display RMS normalization.
Made by `results/master_record/tools/mixer_eye_records.py`.

Orders: q = 8, 27 (prime powers, pack 9) and 41, 59, 101 (primes, pack 3); v = q^2 + q + 1 prime in each.

| file | eye | its own clock | channels |
|---|---|---|---|
| E1_rotation_q*.csv | Singer rotation | rho, position on the Singer cycle | packing-free count n = T/3m, its deviation, the running walk |
| E2_frobenius_q*.csv | Frobenius packing | triple packs in raw event order | pack size, the pack's ratio rho, rho as a fraction of the cycle |
| E3_incidence_q*.csv | line incidence | anharmonic class index | class size, class total T, named flag (1 progression, 2 heavy, 0 ordinary) |
| E4_ruler_q*.csv | the ruler | mark index along the ruler | gap after each mark, gap / mean gap |
| E5_frobenius_orbit_q*.csv | Frobenius on the ruler | steps along each multiplier orbit | orbit id, gap after each orbit member, gap / mean gap |

Readings already seen in the records: every triple pack is full size (3m) at every order; every anharmonic class has
6 lines except one of 3 (the progression lines, T = 0) and one of 2 (the primitive sixth roots of unity, rho^2 - rho + 1 = 0),
which is the heavy class at q = 8 and 27 and an ordinary class at the primes.
