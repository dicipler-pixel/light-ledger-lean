# Verdict table (d7, member m1) — cards examined, with the instrument question made explicit

Releases used, exactly as the tools printed them: KnotInfo `database_knotinfo 2026.11.2`
(= PyPI latest on 2026-11-30); π-Base `3e5220e8b1f3` (live bundle, same sha); LJCR
difference sets `commit e936aab (2026-11-12)`, blob `c5a01874…`, 1,085,783 rows, cache built
2026-11-30; LMFDB public API (no release string). See `instruments.md` for routes and the
failure modes F1–F11 referred to below.

| card / line | claim | query | database answer | verdict |
|---|---|---|---|---|
| **B7**, `atlas_bridges.md` 60 (plate L5) | "the square knot has a double root [of Δ] on the unit circle and a signature identically zero" | `knotinfo.py show 3_1 alexander_polynomial signature determinant`; `show "3_1#3_1"` | `alexander_polynomial = 1-t+t^2`, `signature = -2`, `determinant = 3`; no composite row exists (F1) | **verified**, with the sum and mirror steps explicit: Δ(K#K′)=Δ(K)Δ(K′) and σ(K̄)=−σ(K) give Δ(square)=(t²−t+1)², roots e^{±iπ/3} **each with multiplicity 2** (|r|=1), and σ = −2+(+2) = 0. The database contains the factor `3_1`, never the composite |
| **B10**, 84 | "the determinant alone does not identify a knot" | `knotinfo.py find determinant=5` | `(58 of 12966 knot rows match; first 50 shown, --all lists them)` | **verified**, and stronger than stated: `4_1` (`Δ=1-3t+t²`, σ=0, det 5) and `13n_2622` (`Δ=-1+3t-t²`, σ=0, det 5) agree in determinant, in Δ up to a unit, and in signature, and are different knots |
| **B51**, 412 | reciprocal symmetry collapses Δ to a polynomial in u = t+1/t, and a unit-circle root to a real cosine | `knotinfo.py show 4_1 alexander_polynomial`; `show 3_1 …` | `1-3*t+t^2`; `1-t+t^2` | **verified on the tabulated cases** (Δ(1/t)·t^deg = Δ; Δ/t = u−3 for `4_1`, u−1 for `3_1`). The general statement is algebra, not a database object; KnotInfo's one-representative-per-mirror-pair convention is exactly the normalisation freedom the card uses |
| **B94**, 756–758 | "every two-bridge knot tested returns a non-unit twisted polynomial … ten two-bridge knots, n = 6 to 96" | `knotinfo.py stats bridge_index`; `stats two_bridge_notation`; `stats crossing_number` | `12966 rows, 5 distinct values`: bridge index 1→1, 2→**714**, 3→11184, `[3,4]`→536, 4→531; `two_bridge_notation`: 715 distinct values (714 notations + one empty); `crossing_number`: 12 distinct values | **out of scope.** KnotInfo has no column for the card's `n` (a permutation-rank parameter), and the table stops at 13 crossings, so a 10-knot sample cannot be reconstructed. The card is a sample size, not a count: **if** "ten" were read as the number of two-bridge knots, the table's 714 would refute it — read as a sample, nothing refutes it. (Note the 536 range-valued rows: F5) |
| **B107**, 860 | "T(3,4) supports the five loading values shown" | `knotinfo.py show "T(3,4)"`; `show 8_19 alexander_polynomial signature determinant bridge_index braid_notation symmetry_type three_genus` | `no knot named 'T(3,4)'` (F1); the (3,4)-torus knot is `8_19`: `Δ=1-t+t^3-t^5+t^6`, σ=−6, det=3, bridge index 3, braid `[1,1,1,2,1,1,1,2]`, `reversible`, three_genus 3. The identification was checked two ways: the torus formula gives Δ_{T(3,4)} = t⁶−t⁵+t³−t+1, identical to KnotInfo's polynomial, and both genera are 3 = (3−1)(4−1)/2 | **out of scope for the assertion**: "five loading values" is the tree's own field-charge data and no database holds it. **Consistent** for the knot: the name resolves under the checked identification, and σ=−6 is KnotInfo's representative (the mirror, a different knot, has +6) |
| **B157**, 1260 | "the mirror image reverses it, so an amphichiral knot such as the figure-eight carries the zero record everywhere" | `knotinfo.py show 4_1 symmetry_type full_symmetry_group signature` | `fully amphicheiral`, `D4`, `0` | **verified for the two database-checkable parts** (amphichirality type and σ(4_1)=0). The universal quantifier — σ_ω = 0 for *every* ω — exceeds the column: KnotInfo stores one integer, not the signature function. The reversal law σ(K̄)=−σ(K) is a theorem, not a row |
| five Singer parameter sets in the tree: (21,5,1), (57,8,1), (91,10,1), (1057,33,1), (59293,244,1) | these acyclic difference sets exist, with k=q+1, v=q²+q+1, λ=1 | `ljcr.py ds 21 5 1 --sets`; `ds 57 8 1 --sets`; `ds 91 10 1 --sets`; `ds 1057 33 1 --sets`; `ds 59293 244 1 --sets` | 21: `[21] All: exists, all known up to equivalence`, `{0,1,4,14,16}`; 57: `[57] All`, `{0,1,5,7,17,35,38,49}`; 91: `[91] All`, `{0,1,3,9,27,49,56,61,77,81}`; **1057: `[1057] All`, `(2,32) Singer`, 33 elements**; **59293: `[59293] Yes: exists`, `(2,243) Singer`, 244 elements**; each set "checked here: the set shown satisfies the difference equation" | **verified**: all five parameter sets exist in the cyclic group, in the installed release. LJCR's stored sets are equivalent to, not identical with, the tree's (multiplier/translation), which is what one expects for Singer sets |
| `results/DB_AUDIT_2026-11-30.md` §4 | "the existence of the q = 32 and q = 243 objects used here is **not** covered by LJCR (beyond its stored range)" | as above, plus `ljcr.py source ds` and a direct read of the ds SQLite table | v=1057: `status='All'`, `comment='(2,32) Singer'`, `nsets=1`; v=59293: `status='Yes'`, `comment='(2,243) Singer'`, `nsets=1`; table covers v from 7 to **749,999** over 324,396 values | **refuted.** Correction: LJCR at commit `e936aab` does list both parameter sets, one stored set each; the "stored range" is not the obstacle. Second defect: the same section pairs commit `e936aab` with DOI `10.5281/zenodo.10775931`, but the tool prints `DOI none for this commit` and that the newest archived version (1.3, 2026-04-24) **predates** the commit (F11) |
| CAT(0)/nonpositively-curved claims of the Atlas and `results/vp_vnp/` | geometric/metric claims | `pibase.py property "CAT(0)"`; `property curved`; (control) `property metrizable` | `(0 properties)`; `(0 properties)`; metrizable family present (P000053 etc.) at revision `3e5220e8b1f3` | **out of scope**: π-Base's 251 properties are general-topological; curvature is not in the vocabulary. Control: `implies compact hausdorff then "sequentially compact"` → `False in π-Base` (2 counterexamples, 4 unknown), so the tool does answer when a property exists (F7) |
| LMFDB-checkable content in my table | none of the cards above needs a number field, L-function, curve or character | MCP route absent; `GET https://www.lmfdb.org/api/nf_fields/?label=2.0.3.1&_format=json` | row: `coeffs [1,-1,1]`, degree 2, `disc_abs 3`, `disc_sign -1`, `galois_label 2T1`, `class_number 1`, `r2 1`, `cm true`, `torsion_order 6`, `index 1`, `monogenic 1`; response `timestamp 2026-11-30T18:46:35.810583` | **out of scope / route finding**: LMFDB is reachable, but only off the skill's prescribed MCP route, and it prints no data release — an LMFDB verdict carries a date, not a version |

## Cardinals of the negative results

* KnotInfo cannot see: composites, links in the knot table, anything above 13 crossings,
  anything named T(p,q)/figure-eight/square, and any *function* (σ_ω, Δ(t) as a function) —
  only one number or one polynomial per row (F1, F3).
* LJCR *can* see all five of the tree's Singer parameter sets; the negative in the tree's own
  baseline is wrong.
* π-Base has no curvature vocabulary, so the Atlas's metric claims are outside every
  database in this audit, not merely unverified by one.

## Not reached, with the reason

* The `q = 289, 343, 361` composite prime powers and every `q` in `results/erdos30` beyond
  the five above were not queried in LJCR: they are outside the cards I examined.
* The B94 computational claim (twisted polynomials non-unit) is not checkable in any
  database: it is the tree's own 40-digit computation.
* OEIS was exercised only for its offset convention (F9, `A003022` offset `2,2`); the value
  audit of A003022/A143824/A227590 belongs to the math-databases seat (d2).
* Erdős problem 30 was read for the instrument check only: `erdos.py show 30` → `status:
  open (the later of the next two dates: 2025-08-31)`, prize $1000, OEIS links A143824,
  A227590, A003022.
