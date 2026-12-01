# Reproduction audit of the tree's computed numbers

Member m8, swarm `smx3m35vq`, direction **d8** (registered as math-databases: the tree's own
computations, not its database-derived numbers). Every claim below says "computed here/verified by
computation". No database was queried for any verdict in this file; that is the point of the seat.

**Method.** Numbers were recomputed from their definitions with code of my own, written in this
directory, in exact integer/rational arithmetic; where the tree ships a verifier I re-ran it *and*,
where possible, recomputed its inputs independently. Nothing was imported from the tree. Files:
`repro_projection.py` (enumeration + arithmetic columns), `repro_M.py`/`repro_M2.py` (M from the
shipped difference sets), `singer_M.py` + `check_all_M.py` (Singer construction from scratch, M for
q > 256), `checks3.py` (weak rows, difference certification, k0), `check_pred.py` (correlation),
`vp_out.txt` (re-run output of the tree's own `vp_check.py`).

---

## A. `results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md` — the M(q) table (98 rows)

Definition used, the tree's own (PROJECTION_TABLE.md l.6, STATE.md l.1068):

    M(q) = max over proper d | v, over u0 in (Z/d)^x, of cyc_d(u0 * D mod d),  v = q^2+q+1,
    cyc_d(S) = largest gap of S round Z_d.

**Convention pinned down by the data.** "Largest gap" is the *distance between consecutive residues*
(so a run of g absent residues counts g+1). Under the other reading — number of absent residues —
**every one of the 56 recomputable entries is exactly 1 too small** (56/56 off by exactly 1, no other
discrepancy). The table is self-consistent under the length convention only; downstream thresholds
(e.g. "cyc_d >= r+1") inherit that convention.

| # | claim (location) | recomputation | result | verdict |
|---|---|---|---|---|
| A1 | "114 prime powers q <= 500" (l.3) | enumerate prime powers 2..500 | 114 | **verified** |
| A2 | "98 have v composite, 16 have v prime" | factor v = q^2+q+1 for all 114 | 98 / 16 | **verified** |
| A3 | "16 of 114 = 14 primes + q=8, q=27" (§3 list) | same enumeration | 16 = {2,3,5,8,17,27,41,59,71,89,101,131,167,173,293,383}; 14 prime, 8 and 27 the only non-primes | **verified, list exact** |
| A4 | v, k columns (98 rows) | v == q^2+q+1, k == q+1 | 98/98 | **verified** |
| A5 | p_min, d* columns | least prime factor; d* == v/p_min | 98/98, 98/98 | **verified** |
| A6 | ratio columns M/(q ln q), M/k | M/(q ln q), M/k from the printed M | 98/98 to printed precision | **verified** |
| A7 | **M column, q <= 256** (56 rows) | recomputed from the shipped set `D_constructions/constructions256.json` (`original_D`, Singer rows) | **56/56 exact** | **verified** |
| A8 | **M column, primes 257..499** (39 rows) | Singer set built from scratch here: GF(q^3)=GF(q)[x]/(f), primitive g, D={i: Tr(g^i)=0}; certified (v,k,1) before use | **39/39 exact** (e.g. M(277)=1612, M(409)=2465, M(461)=13) | **verified** |
| A9 | "binding divisor is always d*=v/p_min, 98 of 98" (l.9) | argmax divisor of my recomputation | 95/95 recomputed = d* | **verified on all 95 recomputable** |
| A10 | "M/(q ln q) >= 1: 2 cases, q=277 (1612), q=409 (2465)" (§2) | A8 | both reproduced; ratios 1.034758, 1.002192 | **verified** |
| A11 | counts 55 of 98 >= 0.5, 73 of 98 >= 0.25, 86 of 98 >= 0.1; median 0.600; min 0.0046 at q=461 | from table's own M, then from my M | 55 / 73 / 86; averaging median 0.598142; min 0.0046 at q=461 (v=212983=373*571, d*=571) | **verified** (median convention: see C4) |
| A12 | "56 of 114 have p_min=3 (q = 1 mod 3)" and "3 | v iff q = 1 mod 3" (§2) | direct check, all 114 | 56; equivalence holds with no exception | **verified** |
| A13 | q = 1 mod 3 class: range [0.428, 1.035], mean 0.741, median 0.739, 55 of 56 > 0.5, only q=16 below | recomputed | 0.428–1.035, mean 0.7414, median 0.7389, 55 of 56, q=16 (M=19) only | **verified** |
| A14 | "Pearson r = 0.993 against (d*/k)(ln k + ln phi(d*)), median M/pred = 0.814" (l.10) | recomputed over 98 rows with phi(d*) | r = 0.9930, median 0.8140 | **verified** |
| A15 | **"the 25 cases with M/(q ln q) < 0.25 all have p_min >= 13"** (§4) | p_min of the 25 rows | **four have p_min = 7**: q=11 (0.2275), q=23 (0.2080), q=32 (0.2164), q=53 (0.2424) | **REFUTED** |

### Refutation A15 — exact correction
The count 25 is right, the characterisation is not. The 25 weak rows have p_min ∈ {7,13,19,37,43,61,73,97,109,373};
**21 of 25** have p_min >= 13, and **4 have p_min = 7** (q = 11, 23, 32, 53, at 0.2275, 0.2080, 0.2164, 0.2424).
Correct statement: "the 25 composite cases with M/(q ln q) < 0.25 all have p_min >= 7, and all but four have >= 13."
Consequence for the document's §4 rhetoric ("the constant 2/p_min degrades as p_min grows"): intact, but the
p_min=7 bin is not uniformly above 0.25 — 4 of its 21 cases fall below it.

## B. `results/erdos30/L1_analytic/` — the three certificates

| # | claim (location) | command | result | verdict |
|---|---|---|---|---|
| B1 | replayed certificate gamma = 0.9428094912, n=512 (DB_AUDIT l.104; UPPER_BOUND_LITERATURE l.21 gives 0.9428095) | `python3 results/erdos30/L1_analytic/replay_certificate.py results/erdos30/L1_analytic/varlamov_certificate.json` | FAILURES: 0; gamma = sqrt(ab) = **0.942809491151628931** (ceiling at 1e-18), gamma^2 = 0.888889736605593450; a = 349525/262144; all 12289 covering inequalities hold, min cover/target = 1; q = Lm with equality | **verified** (3 dp chain: 0.9428094912 and 0.9428095 are correct roundings) |
| B2 | WT triple b = 1.8860636456, i.e. 0.9430318228 (DB_AUDIT l.105) | `python3 results/erdos30/L1_analytic/cot_wt/check_wt_independent.py results/erdos30/L1_analytic/cot_wt/cert_400.json` | ups=10, N=400; alpha = 0.9448073790490648, beta = 0.9412596033039545; **4 alpha beta = 3.5572360752094867**; **sqrt = 1.886063645588**; half = 0.9430318228; 1.88607^2 = 3.5572600449 > 4ab (margin 2.40e-5); min covering = 1 at j=400 | **verified** |
| B3 | "k0 = 482.35 gives b = 1.8860636456" (UPPER_BOUND_LITERATURE l.206) | own computation k0 = 4(1+ups*sqrt(beta/alpha))^2 from the certificate, 40-digit decimal | **k0 = 482.347648**; also k0 < 483 rigorously (their tighter claim) | **verified** |
| B4 | small_cert: 129 inequalities, min 1 at q=128, a=341/256, b=0.6679687867255725, gamma <= 0.9432684124591 (UPPER_BOUND_LITERATURE l.90-93) | `python3 results/erdos30/L1_analytic/small_cert/check_m32_independent.py` | min covering = 1 at q = 128, 1 equality; a = 341/256; b = 87552004813694239499941/131072000000000000000000 = 0.6679687867255725; gamma^2 = 0.8897552979430478; **gamma = 0.9432684124590666**; beats 0.9434925907, above 2 sqrt2/3 | **verified** |
| B5 | ranking Nutz 0.942809048611 < replay 0.942809491151629 < WT 0.943031822794 < COT 0.943035 (DB_AUDIT l.109-110) | compare the reproduced numbers | strict, and in that order | **verified** |

**What B1–B4 do not establish.** They reproduce the *arithmetic* of each certificate (covering inequalities,
a, b, sqrt(ab)) under the tree's reading of the Hou-Zhao-type theorem. They do not check that the theorem's
hypotheses are met or that the derivation from the paper is right — that is a proof obligation, not a
computation, and it is outside what re-running code can settle. The certificate in B1 is described in-tree as
"supplied upstream"; I did not trace its provenance.

## C. Difference sets: the two parameter sets outside the published tables

`results/DB_AUDIT_2026-11-30.md` reports La Jolla covering (21,5,1), (57,8,1), (91,10,1) and **not** the
q = 32 and q = 243 objects. Those two I can settle by construction, with no database:

| # | claim | check | result | verdict |
|---|---|---|---|---|
| C1 | (1057,33,1) exists, i.e. 1057 = 32^2+32+1, k = 33, lambda = 1 | shipped Singer set, 33 elements: all 33*32 = 1056 ordered differences of distinct elements taken mod 1057 | **1056 distinct nonzero residues = v-1**: every nonzero residue exactly once | **verified by construction** |
| C2 | (59293,244,1) exists | same, 244 elements, 244*243 = 59292 pairs | **59292 distinct nonzero residues = v-1** | **verified by construction** |
| C3 | the shipped Singer data are difference sets at all | difference test on all 70 Singer rows of `constructions256.json` | **70/70 pass, 0 failures** | **verified** |

C1/C2 make the tree's use of q = 32 and q = 243 independent of any repository's stored range. They do not
touch the first three triples, which are La Jolla rows (another seat's query).

## D. `results/vp_vnp/note_grid_k33.md` — the sixteen-matrix test

| # | claim | check | result | verdict |
|---|---|---|---|---|
| D1 | 16 matrices in M_2(F_2); nine of rank 1, six of rank 2; 72 unordered rank-1 pairs, 48 rank-2 | rank census; rank-1 count = (4-1)(4-1)/(2-1) = 9, rank-2 = |GL_2(F_2)| = 6; each nonzero C gives 16/2 = 8 unordered pairs | 9 + 6 + 1 = 16; 9*8 = 72; 6*8 = 48 | **verified** |
| D2 | R = 3/2 for Euclidean space, 5/2 for three segment coordinates, 4 for all metric spaces | `python3 results/vp_vnp/vp_check.py` (the tree's own independent-check script, 1.4 s) | "Euclidean 120 degrees: R = 3/2"; "NONPOSITIVELY CURVED (l1 / CAT(0) cube) PLACEMENT WITH R = 5/2"; "scaled rank metric: R = 4"; also tree star R = 5/3, star x segment l1 R = 2101/1219 > 5/3 | **verified** (reproduction) |
| D3 | "verified at this revision (recomputed by verify_paper_claims.py)" | not run — see E | — | **not reached** |

D2's 5/2 placement is the tree's NPC claim: the code maps the 16 matrices into F_2^3 with Hamming distance,
which sits isometrically in (R^3, l1), a product of three lines (CAT(0)). That is a metric statement; it is
reproducible as arithmetic and it is not a topological-property claim (relevant to the pi-base seat, not mine).

## E. What I could not reach, and why

1. **Three of the 98 M values**: q = 289, 343, 361 are composite prime powers, so the trace construction needs
   GF(p^{3m}) with m > 1 (17^6, 7^9, 19^6), not the prime-field code I wrote. Not attempted; the other 95
   reproduce exactly. Their table values (e.g. M(289) = 1152) are therefore **not checked here**.
2. **The 16 Atlas cards whose REF line says "checked numerically" / "recomputed"** (atlas_bridges.md l.974,
   1014, 1022, 1038, 1078, 1102, 1110, 1126, 1134, 1142, 1150, 1166, 1182, 1198, 1246, 1254): each cites an
   external document ("BH v8.4", "Light ed. 7.2", "FOFT v2", ...) that is not in `results/corpus/`. The numbers
   are not reproducible from anything in this tree, and I did not attempt them. This is the largest unclosed
   surface of "computed" claims in the Atlas: the claim type is common, the evidence is not shipped.
3. **The theorem applications** B1–B4: arithmetic reproduced, hypotheses not checked.
4. **`verify_paper_claims.py`, `folding_lemma.py`, `tree_*` searches in vp_vnp/** — not run.

## F. Summary of verdicts

* Reproduced exactly: 95/98 M values (56 from the shipped sets, 39 from sets I built), every arithmetic
  column of the 98-row table, the 114/98/16/56 census, the class statistics, Pearson r and median M/pred,
  three certificate constants (0.942809491151629; 1.886063645588 with k0 = 482.348; 0.9432684124590666),
  the two La Jolla-uncovered difference sets (1057,33,1) and (59293,244,1), and the vp_vnp ratio values.
* Refuted: one claim (A15), with a four-case counterexample list.
* Labels wrong, numbers right: A14's neighbour in §1 — "measured median" is the mean (see C4 below).
* Not reachable: E.

### C4 (presentational, evidence quoted rather than asserted)
The §1 table's column is headed "measured median M/(q ln q)"; the printed values are **means**. Where the two
differ, the printed value equals the mean to 3 dp and not the median: p_min=3 → 0.741 (mean 0.7414, median
0.7391); p_min=7 → 0.301 (mean 0.3008, median 0.3070); p_min=13 → 0.151 (mean 0.1507, median 0.1479);
p_min=19 → 0.109 (mean 0.1090, median 0.1153). Groups of size <= 2 cannot discriminate. The same file's §2
gives "mean 0.741, median 0.739" for the 56 q = 1 mod 3 rows — i.e. the file already states both correctly once,
so §1's header contradicts §2's text. Also §2's "median 0.600" is the upper median (0.599802) rounded to 3 dp;
the averaging median is 0.598142. And §4's "73 of 114" counts the 16 prime-v cases, which have no proper divisor
and hence no bound at all, as failures: 73 is the count among the **98** rows that have a bound.
