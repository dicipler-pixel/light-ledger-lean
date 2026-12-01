# Database audit — skill `math-databases` (cross-database number audit)

Member m5, direction d2, swarm smx3m35vq. Audit date 2026-11-30, all queries run in the project root
from the installed skill scripts. `math-databases` has no script of its own (it is the discipline
skill); it routes to OEIS, erdos-problems, optimization-constants and La Jolla, and to SnapPy for
census data. Every number below was re-queried; the exact command, the tool's printed version/date and
the row used are given. Raw outputs: `evidence/*.txt` (this directory).

**Tools and the version string each printed**

| database | query | version / date printed |
|---|---|---|
| Optimization Constants (`optconst.py`) | `show 5a --all` | "commit `9044cca` of 2026-11-30" |
| Erdős problems (`erdos.py`) | `show 30` | status "updated 2025-08-31" (community DB); site erdosproblems.com |
| OEIS (`oeis.py`) | `show` / `terms --count 600` | live oeis.org; b-files fetched today (A143824: 587 terms, A106683: 406 terms, A003022: 27 terms) |
| La Jolla (`ljcr.py`) | `ds <v> <k> <λ> --sets` | "La Jolla Difference Sets Repository, commit `e936aab`, doi:10.5281/zenodo.10775931" |
| KnotInfo (`knotinfo.py`) | `version`, `show <knot> ...` | `database_knotinfo 2026.11.2` |
| SnapPy (python module) | `Manifold(name).volume()` | snappy 3.3.2 |
| Kissing numbers (Cohn's table, to which the Nebe–Sloane `kiss.html` now redirects) | HTTP GET | page `last-modified: 2026-11-30 18:18:09 GMT`, retrieved 2026-11-30 18:46 GMT |

---

## A. The source of every database-settleable number in the tree

The tree's database-derived numbers live in **one lane**, `results/erdos30/` (Sidon sets / Erdős 30),
plus two isolated Atlas cards (B77 kissing records, B106 knot census). The Atlas itself is clean — §F.

---

## B. Optimization Constants, constant **C_5a** — `results/erdos30/`

Query:
```
python3 .skill/optimization-constants-query/scripts/optconst.py show 5a --all
```
README cell as printed: `best bounds in the README table: lower 0; upper 0.94304 (0.942809048611*)`
(with the skill's own gloss: "* marks a bound whose verification is currently minimal; in `a (b*)`, b is
the better bound with that mark and a the best without it").

| # | card / line | claim as written | database answer (quoted) | verdict |
|---|---|---|---|---|
| B1 | `STATE_OF_WORK.md:17` | "the live optimisation-constants table (5a) now lists `0.942809048611`* [Nutz26, 27 Nov 2026] — a symmetric Hou–Zhao certificate at `n = 4096, m = 8192, L = 12`, with `98,305` exact 256-bit checks and a Lean 4.33.1 covering proof. The gap ratio it quotes, `63.96×`, is `(4096/512)²`" | row: `0.942809048611*` [Nutz26], "at n=4096, m=8192, L=12, D=10^18", "gap 7.03×10⁻⁹ above the 2√2/3 smoothing barrier, a 63.96× reduction relative to [Var26]", "All 98305 covering inequalities are verified in exact 256-bit integer arithmetic", "a standalone Lean 4.33.1 + Mathlib file … no sorry"; Recent progress: "2026-11-27 … (previously 0.9428095*)" | **VERIFIED** — value, asterisk, author tag, date, n, m, L, 98305, 63.96× and the Lean version all match. (4096/512)² = 64 is the tree's own gloss on "63.96× reduction relative to [Var26]"; the database does not name the base it divides by, but [Var26] is the m=1024/n=512 certificate, so the gloss is consistent |
| B2 | the problem statement / `UPPER_BOUND_LITERATURE.md:19-24` | "0.942809048611 unrefereed, and 0.94304 published" | asterisk = minimal verification; the Nutz26 row ends "Unrefereed." and its contribution note says "candidate and unrefereed"; README's best **non-asterisked** upper bound is `0.94304` [COT26] | **VERIFIED** — including the distinction (the 0.9428… value is *not* the published one) |
| B3 | `BOARD.md:318` | "State of the art **`c ≤ 0.9428095`**" | the same page at the same commit lists `0.942809048611*`, which is smaller; the tree's own `STATE_OF_WORK.md` says "the `n = 512` value below is **not** the current best" | **REFUTED (stale)** — correction: state of the art `c ≤ 0.942809048611*` (unrefereed, minimal verification); best published/non-asterisked `c ≤ 0.94304` |
| B4 | `BOARD.md:319`; `L1_analytic/README.md:33,42`; `L1_analytic/replay.out` | the replayed certificate has "all **12,289** covering inequalities", `γ = √(ab) = 0.9428094912`, below Hou–Zhao | [Akw26] row, [Var26] clause: "An independent certificate in the same symmetric framework, with the same kernels at `m=1024` but boundary depth `L=12` … gives `γ ≤ 0.942809491151629`; all `12289` covering inequalities are checked in exact integer arithmetic … [Var26]" | **VERIFIED** — tree's `0.942809491151628931` matches the recorded bound to the printed digits, and 12289 = 12289. The `6145` in the same row belongs to Akw26's own `m=1024, L=6` certificate, so the two counts are not in conflict |
| B5 | `STATE_OF_WORK.md:17` | "this project's own `0.9432684` certificate is beaten by [Mad26]'s `0.943260253` on the same `m=32, L=4` grid" | [Mad26] row: "γ = 0.943244449828… < 0.94325 …; a fallback certificate at that paper's own `m=32`, `L=4` grid gives `0.943260253…`" | **VERIFIED** — and the database's *better* Mad26 value `0.943244449828…` should be quoted when "Mad26" is cited as a record |
| B6 | `UPPER_BOUND_LITERATURE.md:19,157` | COT's `0.94304N^{1/4}+0.44466` holds "**only for `k ≥ 483`**" | [COT26] row: "a Sidon set A⊆[1,N] with `k≥483` elements satisfies `k ≤ N^{1/2}+0.94304N^{1/4}+0.44466`, equivalently diam(A) ≥ k²−1.88607k^{3/2}" | **VERIFIED** — the k-range, 0.94304, 0.44466 and 1.88607 are all in the row |
| B7 | `STATE_OF_WORK.md:7-10`; `L1_analytic/README.md:47-52`; `UPPER_BOUND_LITERATURE.md:210` | `2√2/3 = 0.9428090416…` is a claimed **floor of the method**, *not* a lower bound on C_5a | comment: "**A barrier for the smoothing method, not a lower bound on `C_{5a}`.** … `γ ≥ 2√2/3 = 0.9428090415…` … it does **not** bound `C_{5a}` from below … The lower bound recorded on this page remains `0` [Si38]. None of these barrier proofs has been refereed." | **VERIFIED** — the tree states this distinction correctly and repeatedly |
| B8 | `L1_analytic/README.md:42`; `BOARD.md:321,330`; `L1_analytic/small_cert/README.md:8,21,35` | "Hou–Zhao's own certified `0.9434925907`" | the [HZ26] row gives only `γ₀ = 0.94349… < 0.9435`; the ten digits do **not** occur anywhere on the 5a page | **NOT IN THIS DATABASE** — not refuted, but the digits rest on arXiv:2607.01169 (marked "abstract read directly ✓" only in `UPPER_BOUND_LITERATURE.md`). Correction: cite the paper's abstract/section with those digits, or quote `0.94349…` |
| B9 | `lead_drive/00_LIVE_BOARD_v23.md:20` | "Best listed: `0.942809` on the N^(1/4) term (nütz, Nov 2026, unrefereed, **Tao's constants page 5a**)" | page is at commit `9044cca`, date 2026-11-30 | **VERIFIED value, UNVERSIONED citation** — 0.942809 is a 6-dp truncation of 0.942809048611 (the page's digits are 0.942809048611); no commit or date is given for the page |

---

## C. Erdős problem 30 — `results/erdos30/`

Query: `python3 .skill/erdos-problems-query/scripts/erdos.py show 30`

Printed: `status: open` — "as understood by human readers: open (updated 2025-08-31)", "solution
formalized in Lean: none recorded", "statement formalized in formal-conjectures: yes", "prize: $1000;
tags: number theory, sidon sets, additive combinatorics", "OEIS: A143824, A227590, A003022".
Statement quoted from the site: *Let h(N) be the maximum size of a Sidon set in {1,…,N}. Is it true
that, for every ε>0, h(N) = N^{1/2} + O_ε(N^ε)?*

| # | card / line | claim | database answer | verdict |
|---|---|---|---|---|
| C1 | `erdos30/README.md:3-4` | "Problem: h(N) = largest size of a Sidon set in {1,…,N}; is h(N) = √N + O_ε(N^ε)? erdosproblems.com/30, **prize $1000, open** as understood by human readers (**erdosproblems database, 2025-08-31**)" | exactly the fields above | **VERIFIED** — statement, prize, status, status date and source all match |
| C2 | `UPPER_BOUND_LITERATURE.md:29-31` | "`erdosproblems.com` is stale for both — it still reports `0.98183` as the record, and its status line is dated `2025-08-31`." | remarks: "The current record is h(N) ≤ N^{1/2}+0.98183N^{1/4}+O(1), due to Carter, Hunter, and O'Bryant"; status date 2025-08-31 | **VERIFIED** |
| C3 | `UPPER_BOUND_LITERATURE.md:13,15` | "Erdős–Turán 1941, independently Lindström 1969 … both give exactly `N^{1/2}+N^{1/4}+1` ✓ (database)"; "`0.998` Balogh–Füredi–Roy 2021 ✓ (database)" | remarks: "Both proofs in fact give h(N) ≤ N^{1/2}+N^{1/4}+1"; "Balogh, Füredi, and Roy [BFR21] improved the bound in the error term to 0.998N^{1/4}" | **VERIFIED** |
| C4 | nowhere in the tree | the prize | erdosproblems.com: **$1000**; OEIS A143824 comment (formula section): "It is conjectured by Erdos (**for $500**) …" | **CROSS-DATABASE CONFLICT** — the two databases disagree. The tree quotes $1000 and attributes it to the Erdős database, which is the right database for a prize. Do not take the prize from OEIS |
| C5 | `erdos30/README.md:5` | "Nothing here touches the conjecture, either side of it" | status open | **VERIFIED** (the tree does not claim progress on the statement) |

---

## D. OEIS — A003022 (optimal Golomb rulers), A143824 (h(N)), A227590 (thresholds), A106683 (marks)

Queries: `oeis.py show A003022|A143824|A227590|A106683` and `oeis.py terms <A> --count 600`.

Rows used:
* A003022, offset `2,2`, data `1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585` — b-file **27 terms, ends a(28)=585**.
* A143824, offset `0,3`, "Size of the largest subset … all differences |x(i)−x(j)| are distinct" — b-file **587 terms, 0…586**.
* A227590, offset `1,2`, "a(n) = A003022(n)+1 with a(1)=1", data `1,2,4,7,12,18,26,35,45,56,73,86,107,128,152,178,200,217,247,284,334,357,373,426,481,493,554,586`.
* A106683, "row n gives marks on lexicographically earliest n-mark optimal Golomb ruler" — b-file **406 terms = 28 rows**, last row `0,3,15,41,66,95,97,106,142,152,220,221,225,242,295,330,338,354,382,388,402,415,486,504,523,546,553,585`.

| # | card / line | claim | database answer | verdict |
|---|---|---|---|---|
| D1 | `B_table_audit/report.md` §Input; `B_table_audit/data/A003022-b003022.txt` | a(2…28) as tabulated; "G(28) = 585" | A003022 data and b-file identical to the snapshot (27 values, byte-identical md5 `1ea022…` with the second in-tree copy `erdos30/fetched/A003022.txt`) | **VERIFIED** |
| D2 | `B_table_audit/report.md` | "I generated h(N) from A003022 and reproduced every term 0…586 of OEIS A143824" | snapshot of A143824 is byte-identical to the live b-file (`2a8f8b…`); max{k : G(k) ≤ N−1} computed from A003022 reproduces the live b-file for every N=1…586 with **0 mismatches** | **VERIFIED** |
| D3 | `B_table_audit/report.md` | "I independently reproduced every threshold G(k)+1 in OEIS A227590" | A227590 = A003022(n)+1, values 2,4,7,12,…,554,586 for k=2…28 plus a(1)=1 = G(1)+1 with the tree's G(1)=0 (the tree defines G(1)=0, the database entry a(1)=1 by convention) | **VERIFIED**, convention noted |
| D4 | `B_table_audit/report.md` | "I took all 28 explicit ruler rows from A106683 … ending with 378 distinct differences at k=28" | b-file has exactly 28 rows, 406 terms, last entry 585; snapshot byte-identical (`400856…`); C(28,2)=378 | **VERIFIED** |
| D5 | `B_table_audit/report.md` headline table | D(N)=h−⌊√N⌋ counts `1,11,97,347,130`; strict records D=0,1,2,3,4 first at N=1,2,7,35,217; 16 strict record sites of E(N)=h−√N, last at N=493, `E(493)=26−√493` maximal with `3<E<4` | re-derived exactly from the live b-file (`evidence/recompute.out`): distribution `{0:1, 1:11, 2:97, 3:347, 4:130}`; D records `(1,0),(2,1),(7,2),(35,3),(217,4)`; 16 E-record sites `[1,2,4,7,12,18,26,35,45,56,86,200,217,247,373,493]`; E(493)=3.796397 > E(586)=3.792563 | **VERIFIED** (every number) |
| D6 | `C_endpoint/README.md`, `report.md` | `h(587)=28`, `a(29)≥587`, `h(588)∈{28,29}`, from `a(28)=585` | A003022 gives a(28)=585; the endpoint lemma is correct (both outer gaps would be 1, repeating a difference), and the witness is A106683's own 28th row +1, i.e. `1,4,16,42,…,554,586` | **VERIFIED** as a deduction from the database premise, which the tree states plainly; A003022 has no a(29), so `h(588)` is correctly left open |
| D7 | `D_constructions/report.md`, `G_excess/report.md` | Singer/Bose–Chowla sets for all prime powers q≤256; "There is no conflict with A003022"; excess records only for k≥29 | no k-mark ruler in the tree is shorter than A003022's G(k) for k≤28; the k≤28 rows of `excess_records.csv` are sourced "OEIS A106683/A003022" | **VERIFIED** (no contradiction with the database) |
| D8 | `G_excess/report.md` | "For 29≤k≤3999, choose the shortest metadata line … Tomas Rokicki and Gil Dogon's published `golomb-all-{…}` files" | not in OEIS (A003022 stops at 28); `G_excess/data/` does contain the four `golomb-all-*`/`rulers-all-*` archives with a `SHA256SUMS` | **OUT OF OEIS SCOPE** — no version/date of the Rokicki–Dogon release is recorded in the report |

---

## E. La Jolla (LJCR) difference sets — the Singer parameters

Query (one per parameter):
```
python3 .skill/ljcr-query/scripts/ljcr.py ds {21 5 1 | 57 8 1 | 91 10 1 | 1057 33 1 | 59293 244 1} --sets
```
Source line printed every time: "La Jolla Difference Sets Repository, commit `e936aab`,
https://doi.org/10.5281/zenodo.10775931 (CC BY 4.0)".

| parameters | database row | status | stored set (first entries) |
|---|---|---|---|
| (21,5,1) | `[21]` cyclic, "(2,4) Singer", 1 set | "All: exists, all known up to equivalence" | `{0,1,4,14,16}` |
| (57,8,1) | `[57]`, "(2,7) Singer" | "All: exists, all known up to equivalence" | `{0,1,5,7,17,35,38,49}` |
| (91,10,1) | `[91]`, "(2,9) Singer" | "All: exists, all known up to equivalence" | `{0,1,3,9,27,49,56,61,77,81}` |
| (1057,33,1) | `[1057]`, "(2,32) Singer" | "All: exists, all known up to equivalence" | `{0,12,92,96,151,…,837,859}` |
| (59293,244,1) | `[59293]`, "(2,243) Singer" | **"Yes: exists"** (existence known, not classified up to equivalence) | 244 elements, `{0,974,1234,…,58809,59010}` |

Independent check by me (not the script's): for (1057,33,1) and (59293,244,1) the 1056 and 59292
ordered differences are **all distinct and cover every nonzero residue exactly once**, i.e. these are
genuine cyclic (v,k,1) difference sets — which is exactly the object `D_constructions` builds for
q=32, 243.

| # | card / line | claim | database answer | verdict |
|---|---|---|---|---|
| E1 | `DB_AUDIT_2026-11-30.md` §4 table | (21,5,1), (57,8,1), (91,10,1) exist, cyclic group unique, sets different from the tree's but equivalent | all three rows as quoted (same groups, same stored sets) | **VERIFIED** — the in-tree audit's quoted rows are real and reproduce |
| E2 | `DB_AUDIT_2026-11-30.md` §4 last paragraph | "The existence of the **q = 32 and q = 243** objects used here is **not covered by LJCR** (beyond its stored range)" | LJCR has a row for each: (1057,33,1) "All: exists, all known up to equivalence" with a stored (2,32) Singer set; (59293,244,1) "Yes: exists" with a stored (2,243) Singer set | **REFUTED** — correction: LJCR covers both parameters and both sets pass the difference equation; the tree's own sets still stand on their own explicit check, but LJCR is not the reason they must |
| E3 | `D_constructions/report.md` | "Singer (1938): v = q²+q+1, |D| = q+1; h(q²+q+1) ≥ q+1", for 70 prime powers q≤256 | (21,5,1),(57,8,1),(91,10,1),(1057,33,1),(59293,244,1) are the q=4,7,9,32,243 cases and are all in the database | **VERIFIED** for those five; the remaining 65 q are the same theorem (Singer 1938), not a database claim |
| E4 | `BOARD.md:145` | "For a Singer set v = k²−k+1" | with k=q+1, v=q²+q+1=k²−k+1 | **VERIFIED** (arithmetic identity, no database needed) |

---

## F. Two Atlas cards that are database-shaped

### F1 · B77 (`results/atlas_bridges.md:616-622`) — kissing numbers

| claim | database answer | verdict |
|---|---|---|
| "Fix the threshold at three quarters and the same question becomes extremal: the largest set of directions pairwise at sixty degrees or more, **the kissing number**, which is dimension-specific and **open in most dimensions**" | Cohn's table (to which the Nebe–Sloane `kiss.html` now redirects): bounds for dimensions 1–48; **exact in exactly 6** of them (1,2,3,4,8,24); the other 42 rows have a gap | **VERIFIED** |
| "Kissing numbers are known exactly only in a few dimensions; **the dimension-11 record is cited**" · `prior source "kissing records" (unnamed table)` | dimension 11: lower **604**, upper **867**, ratio 1.436, refs Bianchi–Kwon–Pappu–Zou (arXiv:2606.10402) and Nyam-Osor | **REFUTED as written**: no table is named and no value is quoted anywhere on the card, so nothing is cited. Correction: cite Cohn's *Kissing numbers* table (retrieved 2026-11-30) and state κ(11) ∈ [604, 867] |
| `results/edits/09_atlas_reference_fields.md:64` | "Bianchi–Kwon–Pappu–Zou, arXiv:2606.10402 (2026): the best known dimension-11 kissing lower bound improved from 593 to 604" | the table's dim-11 lower bound is 604 and its reference [2] is exactly arXiv:2606.10402 | **VERIFIED** |

### F2 · B106 (`results/atlas_bridges.md:849-856`) — the 11–12 crossing knot census

| claim | database answer | verdict |
|---|---|---|
| "For **21** computable volume-different pairs in the 11–12 crossing census, colors 2 and 3 have identical Laurent coefficient lists, with the declared mirror convention. Color 4 gives a differing modular evaluation in every pair" | SnapPy 3.3.2: K11a196 17.285520, K11a216 17.279533, K11n4 12.553057, K11n21 12.467985 — matching the volumes the paper quotes (17.2855, 17.2795, 12.5531, 12.4680) for the two 11-crossing pairs it names. KnotInfo `2026.11.2`: K11n_4 and K11n_21 have **identical** Alexander `1-5t+11t²-15t³+11t⁴-5t⁵+t⁶`, Jones and HOMFLY; K11a_196 and K11a_216 have identical Alexander, and their Jones/HOMFLY differ exactly by t→1/t, v→1/v, i.e. the declared mirror convention | **VERIFIED** for the volumes and the blindness of both named 11-crossing pairs |
| the count 21 (and 124) | the source (`corpus/VOTKP_…v2_9…txt:1809`) says "Among the **124** computable volume-different blind pairs at 11 and 12 crossings, **21** are identical on J₂ and J₃ … 14 directly and 7 after mirroring" | **NOT CHECKABLE with a database** — these are counts from the project's own coloured-Jones computation, not rows anywhere. The card's "21 … pairs" compresses "21 of 124"; 14+7 = 21 is consistent. Wording should say "21 of 124" |

---

## G. The Atlas scan — the negative result, with the scan

`results/atlas_bridges.md` holds 211 cards (B1…B211, `grep -c '^## B'` = 211).

Case-insensitive counts over the whole file, for every source `math-databases` covers:

* **0** occurrences: `Sidon`, `Golomb`, `difference set`, `OEIS`, `A00…`, `KnotInfo`,
  `π-Base`/`pi-base`, `SnapPy`, `zbMATH`, `FindStat`, `polyDB`, `Hadamard`, `Ramsey`, `cap set`,
  `Shannon`, `Grothendieck`, `matroid`, `polytope`, `Latin square`, `tournament`, `strongly regular`,
  `treewidth`, `clique-width`, `twin-width`, `Noetherian`, `Artinian`, `hereditary`, `SmallGroup`,
  `transitive group`, `character table`, `hyperbolic 3-manifold`, `3-manifold`, `Chern-Simons`,
  `elliptic curve`, `number field`, `Galois`, `class number`, `Dirichlet character`, `L-function`,
  `cyclotomic`, `covering design`, `error-correcting code`, `quantum error`, `Busy Beaver`,
  `Turing machine`, `CSP`, `TPTP`. (`first-order` has 4 hits, all first-order phase/logic usage — no
  prover problem, so no TPTP claim.)
* present, and disposed of: `kissing` 3 (B77, §F1); `lattice` 8 (all Z², integer lattice or lattice
  sum — no lattice database); `covering` 2 ("covering datum", "covering an interval" — not covering
  designs); `LMFDB` 1 (**B198 line 1590: "LMFDB 37a1"** — an elliptic-curve label, the LMFDB skill's
  card, not mine); `hyperbolic` 4 (hyperbolic volume/distance in the geometric sense, one card at line
  852 about the knot census, §F2); `knot` 21 and `Alexander` 10 (KnotInfo's scope — m6's).
* **Every** numeric token of length ≥ 4 in the file was extracted (133 distinct): they are DOIs, arXiv
  ids, years, volume/page numbers, section numbers and formula indices, plus seven constants that are
  the card's own or a paper's own: `0.531186` (= sin 0.56, computed on the card), `2.48527`, `3.8717`
  (closed-form eigenvalues on their cards), `0.99931` and `0.992` (values the cards attribute to a
  tomography paper and a finite prescribed-field model), `0.4446`/`0.450` (ratio conventions on a card),
  and `108.190602` (a journal volume/page). **Not one is a database value.**

**Verdict on the Atlas**: apart from B77's unnamed kissing table (§F1) and B198's `LMFDB 37a1`, the 211
cards assert **no** number that any of the twenty databases of the `math-databases` skill settles. That
is a clean negative result, not an absence of checking: the scan above is the evidence.

**Atlas cards I could not reach, and why**
* B76 (`~line 610`): "`24 > (n−1)² = 16` at `n = 5`" — a 2026 counterexample to the Maxwell bound on
  non-degenerate critical points, source not named. No database in any skill covers critical-point
  counts of n-source potentials; **out of scope for every database I hold**.
* B106's 21/124 count (§F2) — a computation, not a database row.
* B7's `citation not verified` on Tristram (1969) — a bibliographic matter for zbMATH, not a number.

---

## H. Mismatches and unversioned citations (the full list I found)

**Refutations (3)**
1. `BOARD.md:318` "State of the art c ≤ 0.9428095" → the same page lists `0.942809048611*`. Correction in B3.
2. `DB_AUDIT_2026-11-30.md` §4 "q=32 and q=243 not covered by LJCR" → both are, with stored sets. Correction in E2.
3. Atlas B77 "the dimension-11 record is cited" → nothing is cited. Correction in F1.

**Cross-database conflict (1)**: Erdős 30 prize $1000 (erdosproblems.com) vs `$500` (OEIS A143824
comment). The tree uses $1000 from the right source.

**Values quoted with no version or date** (the tree's own rule is version + date; these break it)
1. `BOARD.md:318-321` — C_5a values `0.9428095`, `0.9434925907`, `0.94304` with no commit/date of the optimisation-constants page.
2. `lead_drive/00_LIVE_BOARD_v23.md:20` — "Tao's constants page 5a", no commit/date.
3. `L1_analytic/README.md:42`, `small_cert/README.md:8,21,35`, `BOARD.md:321,330` — `0.9434925907` has no paper section and, as shown in B8, is not on the database page at all.
4. `B_table_audit/data/` — four OEIS snapshots with **no retrieval date** and **no `SHA256SUMS`**, although `B_table_audit/fetch_data.sh` ends with `sha256sum -c data/SHA256SUMS`: that script fails as shipped. (The same four files exist again in `erdos30/fetched/`, md5-identical, also undated. `G_excess/data/SHA256SUMS` does exist, so the pattern is inconsistent.)
5. `DB_AUDIT_2026-11-30.md` §2 — LMFDB field `2.0.3.1` quoted with **no LMFDB release or data date** (the other three sections there do carry KnotInfo `2026.11.2`, π-Base `3e5220e8b1f3`, LJCR `e936aab`).
6. Atlas B77 — "kissing records (unnamed table)": no name, no revision.
7. Atlas B106 — "the 11–12 crossing census": no census, SnapPy or KnotInfo version in the REF (only the project's own scripts).
8. `G_excess/report.md` — Rokicki–Dogon `golomb-all-*/rulers-all-*` files with no release or date.

**Clean where it matters**: `erdos30/README.md` carries the Erdős status *with its date*;
`UPPER_BOUND_LITERATURE.md` marks what was read directly ✓; `C_endpoint` labels `a(28)=585` as a
conditional published input; `D_constructions` says "no conflict with A003022".

---

## I. What this audit did not establish

* A database row is data, not a proof. "C_5a ≤ 0.942809048611*" is a recorded *candidate* bound with
  minimal verification; nothing here shows the certificate is correct, only that the tree quotes it
  correctly. Likewise A003022's a(28)=585 is the OEIS claim of optimality (OGR-28, distributed.net
  2022-11-23); I did not reproduce the exhaustive search.
* A003022 has no a(29): `h(588)` is genuinely open, and the tree says so.
* I did not audit the KnotInfo cards (m6's direction) beyond the four census knots in §F2, nor the
  LMFDB card (m3's), nor the π-Base question (m7's).
* `LMFDB` itself was not queried by me; the only LMFDB-shaped object I found in the Atlas is `37a1` at
  line 1590, which belongs to that member's scope.
