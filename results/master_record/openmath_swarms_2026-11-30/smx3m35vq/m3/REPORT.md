# LMFDB audit of the Atlas and of the tree's number-theoretic claims

Direction **d4** (`lmfdb-query`), swarm `smx3m35vq`, 2026-11-30.
Nothing in the repository was edited. Every file named here is in this directory;
the machine-readable query log is [queries.md](queries.md).

## 0. Access, and what was and was not available

* The skill was loaded as `SKILL.md` only: `skills_load` and `mcp_connect` do not
  exist in this session, so the documented Open Math OS route could not be used.
* `SKILL.md` names `https://mcp.lmfdb.org/mcp` as the official primary endpoint,
  so I spoke MCP to it directly (JSON-RPC over Streamable HTTP, no auth) with a
  40-line client, `mcp.py`. The server self-reports
  `serverInfo = {"name":"LMFDB","version":"1.28.1"}` (`q/mcp_initialize.txt`),
  and the tools used are `overview`, `describe_table` and `run_sql`.
* The fallback route `https://www.lmfdb.org/api/` (used before MCP, per the skill's
  "if you cannot connect through MCP") served three JSON documents between
  18:41:15Z and 18:41:23Z and then returned a Google reCAPTCHA challenge page for
  **every** route, including one that had succeeded ninety seconds earlier. I
  treated that as the site refusing automated access, stopped, and did not retry
  or route around it. The three pre-block documents (`q/nf_2.0.3.1.json`,
  `q/charmod3.json`, `q/char3b.json`) agree with the MCP rows.
* The mirror carries no release string; what is citable is the MCP server version
  `1.28.1` and the per-request `timestamp` the `/api/` replies print
  (`2026-11-30T18:41:…Z`). Two queries did not return within 60 s (Q8 with
  `conductor = 4`) and one live `gps_transitive` lookup failed twice on column
  names; both are listed under "not reached" below.
* The mirror exposes **no character-value table**: `information_schema` has only
  `char_dirichlet`, `char_dirichlet_counts`, `char_dirichlet_stats`. So LMFDB here
  can be asked *which* character a modulus carries, not *what value* it takes at a
  given integer. This matters for two of the items below.

## 1. Is the absence real? The scan

Scanned 367 files / 12,444,876 bytes:
`results/atlas_bridges.md` (168,165 B), `results/atlas_bridges.json` (527,840 B),
`results/corpus/` (39 files, 4,047,961 B), `results/erdos30/` (326 files,
7,700,910 B); extensions `.md .txt .json .py .csv .tex .lean .out`.
Terms were grouped by LMFDB section (number fields / Galois groups / elliptic
curves / modular forms / L-functions / genus 2 and abelian varieties / p-adic and
local fields / Belyi, Artin, abstract groups). Script: `scan.py`; raw output
`q/scan.out`, hits `q/scan_hits.json`.

| group | atlas .md | atlas .json | corpus | erdos30 |
|---|---|---|---|---|
| number fields | 0 | 2 | 4 | 4 |
| Galois groups | 0 | 0 | 0 | 0 |
| elliptic curves | 2 | 4 | 0 | 0 |
| modular forms | 1 | 2 | 8 | 0 |
| L-functions | 1 | 4 | 7 | 2 |
| genus 2 / ab. varieties | 0 | 0 | 0 | 0 |
| p-adic / local fields | 1 | 1 | 6 | 0 |
| Belyi / Artin / abstract groups | 0 | 0 | 8 | 3 |

Every non-zero cell was read. Classification:

* **Atlas, elliptic curves (2 hits).** Both are card **B198**: `LMFDB 37a1` in its
  REF and `Birch–Swinnerton-Dyer` in its CLOSED line, which *disclaims* rank and
  BSD ("nothing here bears on rank or on the Birch–Swinnerton-Dyer conjecture").
  **This is the only Atlas card that names an LMFDB object.**
* **Atlas, "cyclotomic" (card B50, json only).** "a cyclotomic factor and
  an Alexander factor" — the factor is t²−t+1 = Φ₆ of the Alexander polynomial,
  a knot-invariant statement. Not a field datum; see §4 for the one place the
  tree confuses Φ₃ with Φ₆.
* **Atlas, "zeta zero" (B196).** Graph (Ihara) zeta of a graph, and B195's CLOSED
  line says so explicitly: "These are graph primes, closed non-backtracking walks,
  not prime integers." No LMFDB L-function.
* **Atlas, "Bianchi" (card B150)**: the *contracted Bianchi identity* of general
  relativity, not Bianchi modular forms.
* **Atlas, "local field" (card B40)**: an optical/electromagnetic local field, not a p-adic field.
* **corpus "cyclotomic"** (4): Habiro's cyclotomic form of the coloured Jones
  function, and the same Alexander-polynomial use. **corpus "number field" (0
  beyond that).** **corpus "modular form" (8)**: mock/quantum modular forms and
  Ramanujan's mock theta functions in `bh_paper` — objects LMFDB does not hold.
  **corpus "Hecke operator" (1)**: a reference title (Lubotzky–Phillips–Sarnak).
  **corpus "p-adic/local field" (6)**: physical local fields. **corpus
  "gap identity" (5)**: matched on "gap id", false positive.
* **A residual-word check** for terms the grouped lists could miss: in
  `atlas_bridges.md`, `modular` (5 hits) is always `unimodular`; `Hecke` (25 hits)
  is always the word `checked`; `conductor`, `Weierstrass`, `j-invariant`,
  `class number`, `Galois` all 0; `Eisenstein` 1, in B11 and there the *field*, not
  an Eisenstein series.
* **erdos30 "number field" (4):** three are "cyclotomic quotient" in the sense of a
  quotient of the group ring by a cyclotomic polynomial (a finite-geometry object,
  not a number field); one is `reports/05_fixed_primes.md:98`, "splitting of rational
  primes in a number field", which reports *another paper's* hypotheses without
  naming a field — nothing for LMFDB to check. **erdos30 "L-functions" (2)**:
  "real-valued", "kernel values", false positives. **erdos30 "gap id" (3)**:
  false positives.

**Conclusion.** The Atlas asserts exactly one LMFDB object (the elliptic curve
37.a1, card B198); it names no number field, no Galois group, no modular form, no
L-function, no Dirichlet character. Outside the Atlas the tree has four further
LMFDB-scope sites, all of which I adjudicate below: the two quadratic fields of
card **B11**; `results/igp24/note_24T7418.md` (an LMFDB number-field argument);
`results/exit_v4_pass.md` §5 (characters 3.b, 4.b and two L-values); and the
`Φ₃(q)`/Singer arithmetic of `results/erdos30/` (which is a statement about
splitting in **Q(ζ₃) = 2.0.3.1**).

## 2. The table

Verdicts are about what the database contains (or about a computation stated as
such), not about the truth of the mathematics.

| # | card / line | claim | query | database answer | verdict |
|---|---|---|---|---|---|
| 1 | B198, `atlas_bridges.md:1584–1590` (+ json card fields `say`, `eqsub`, `why`, `witness`, `ref`) | "LMFDB 37a1"; point counts at every good prime < 1000 (167 primes); books E⁻=4p−a_p², E⁺=a_p² on budget 4p; "at an odd prime they never balance, since a_p²=2p has no integer solution"; max \|a_p\|/√p = 1.9760; the opposite wins at share 0.1497; Sato–Tate value ½−1/π | Q1 `ec_curvedata` 37.a1; Q2 `ec_classdata` 37.a `aplist` (25 entries, p ≤ 97); Q3 `mf_newforms` 37.2.a.a + `mf_hecke_traces` (168 primes < 1000); own point count on the LMFDB model for all p < 1000 | 37.a1 = y²+y = x³−x, conductor 37, rank 1, trivial torsion, cm = 0, j = 110592/37. a_p from the two LMFDB tables agree with **my** count on all 167 good primes (< 1000): a₂=−2, a₃=−3, a₅=−2, a₇=−1, a₁₁=−5, a₁₇=0, a₂₉=6, a₃₇=−1 (bad). Hasse holds everywhere, strict; max \|a_p\|/√p = **1.9760** (at p = 953). a_p² = 2p occurs at **p = 2 only** (a₂² = 4); no odd prime; 25/167 = **0.1497** have a_p² > 2p. ½−1/π = 0.1817 is exactly the Sato–Tate measure of \|cos θ\| > 1/√2 | **verified** |
| 2 | B198 `why`: "‖D ∓ UDU*‖² = 2p(1∓cos 2θ) = 4p−a_p² and a_p²" | the algebra of the card | none (exact algebra) | with D = √(p/2)σ_x and U = diag(e^{iθ},e^{−iθ}), ‖D∓UDU*‖² = 2p(1∓cos2θ) = 4p−a_p², a_p²; the two sum to 4p by the parallelogram identity | **verified** |
| 3 | B198 `say`: "the curve and its local quadratic twist are the two ends … a_p/(p+1) keeps the sign" | twist invariance of a_p² , sign flip of a_p | Q4 `ec_curvedata` with j = 110592/37, conductor ≤ 3000, then point counts on **each** stored model for all p < 400 | 8 curves in the twist class; at every prime p < 400 good for both curves (76 or 77 primes) a_p(E^d) = (d/p)·a_p(37.a1), with d = −3, −1, 5, 37, −7, −2, +2 for 333.d1, 592.e1, 925.e1, 1369.e1, 1813.a1, 2368.b1, 2368.q1. The only primes that break the relation are the twisted curve's own bad primes (e.g. p = 2 for 592.e1, where 2² \| 592 and a₂ = 0) — a bad-reduction position, not a counterexample | **verified** |
| 4 | B11, `atlas_bridges.md:88–95` | "the figure-eight sits over the Eisenstein field, the Whitehead link over the Gaussian one" | Q5 `nf_fields` 2.0.3.1, 2.0.4.1 | 2.0.3.1: coeffs [1,−1,1], degree 2, disc −3, ramified {3}, h = 1, Galois 2T1, unit group of order 6 (μ₆); 2.0.4.1: coeffs [1,0,1], disc −4, ramified {2}, h = 1, 2T1, unit group μ₄ | **verified as field data**; the knot↔field pairing is not an LMFDB datum (see §5) |
| 5 | B11 / `exit_v4_pass.md` §5 | "no small integer relation joins them", checked to a coefficient bound | none (LMFDB has no object here) | PSLQ on (2D(e^{iπ/3}), 4D(i), 1) with coefficients ≤ 10⁶ returns no relation; 2D(e^{iπ/3}) = 2.029883212819307 = vol(4₁), 4D(i) = 3.663862376708876 = vol(Whitehead link) | **reproduced** (not a database claim) |
| 6 | `results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md:227`; `results/STATE_OF_WORK.md:71` | every prime p ≠ 3 dividing v = q²+q+1 = Φ₃(q) has ord_p(q) = 3, hence p ≡ 1 mod 3; and 3‖v exactly when q ≡ 1 mod 3; p_min = 3 ⟺ q ≡ 1 mod 3 | Q5/Q6 (the field and the character); own computation over **all** prime powers q ≤ 500 | 114 prime powers q ≤ 500: no exception to any of the three claims; 56 have 3 \| v, 58 do not, 98 have v composite — reproducing the tree's own 114/56/58/98; 3‖v in all 56 and 9 ∤ v anywhere. The five named sets: v = 21=3·7, 57=3·19, 91=7·13, 1057=7·151, 59293=13·4561, each with ord_p(q) = 3 for p ≠ 3 and k(k−1) = v−1. LMFDB's part: 2.0.3.1 is the field with disc −3 and 3.b the unique primitive quadratic character mod 3, so "p ≡ 1 mod 3" is exactly "p splits in the field LMFDB records" | **verified** (computation + the field/character rows); the `ord_p(q) = 3` step is not a database fact |
| 7 | `results/erdos30/L2_instrument/lambda/PHASE_LOOP.md:58`; `CORRECTION_3HALVES.md` item 3; `swarm_smx3fol7a/m7/audit_exact.py` | c_d(t) = Σ_{u∈(Z/d)^×} e(tu/d) = μ(d/(d,t))φ(d)/φ(d/(d,t)); \|c_d(t)\| ≤ gcd(d,t); c₉₁(13) = −12, so the retracted \|c_d\| ≤ τ(d) fails | none — out of LMFDB's scope (see §5) | divisor form = closed form = the explicit unit sum for d ≤ 300 (max deviation 2.7e−15); \|c_d(t)\| ≤ gcd(d,t) with no exception; c₉₁(13) = −12 against τ(91) = 4; the retracted bound fails already at (d,t) = (14,7), c = −6, τ(14) = 4 | **verified** (own computation) |
| 8 | `results/igp24/note_24T7418.md` §3–§4 | 24T7418 has order 4608 and 80 classes; LMFDB holds 11 fields with that group, signatures r₁ = 0,2,…,18,24, one each | Q10 `nf_fields WHERE galois_label='24T7418'`; Q9 saved `gps_transitive` record + `verify_24T7418.py` re-run | live: 11 fields, r₂ ∈ {0,3,4,5,6,7,8,9,10,11,12}, 11 distinct → r₁ = 24−2r₂ ∈ {24,18,…,0} exactly once each; group recomputed from the record's generators: \|G\| = 4608, 80 classes, involution fixed-point spectrum {0,…,18}, so 20 and 22 are impossible | **verified**; the 11 rows carry `used_grh = true` (class group/units conditional on GRH) |
| 9 | `results/exit_v4_pass.md` §5 | "the two primitive quadratic characters the B11 row needs are 3.b and 4.b (modulus 3 and 4, conductor 3 and 4, order 2, real)" | Q6 `char_dirichlet` modulus 3, 4 | 3.b: modulus 3, conductor 3, order 2, primitive, real, **odd**; 4.b: modulus 4, conductor 4, order 2, primitive, real, **odd**. Only one non-principal character exists at each modulus, so the identification is unique | **verified** (refinement: both are odd, `is_even = false`, as the characters of imaginary quadratic fields must be) |
| 10 | `results/exit_v4_pass.md` §5 and §11 | "`lfunc_lfunctions` has no stored special value"; "the LMFDB value query failed" | Q8 `lfunc_lfunctions WHERE conductor=3 AND degree=1` | a special value **is** stored for χ₋₃: label 1-3-3.2-r1-0-0, `values = [[1, 0.604599788078072616864692752547]]`, which equals π/(3√3) to all 30 printed digits; `st_group mu(2)`, `types ["DIR"]`, `order_of_vanishing 0`, `root_number 1`. What is *not* stored is L(2,χ₋₃), the value the paper needs | **refuted as stated** — correction in §3 |
| 11 | `results/exit_v4_pass.md` §5 | the L-value identity the failed query was to check: 2D(e^{iπ/3}) = (3√3/2)L(2,χ₋₃), 4G = 4L(2,χ₋₄) | none (LMFDB stores neither L(2,χ)) | L(2,χ₋₃) = 0.7813024128964863; 2D(e^{iπ/3}) − (3√3/2)L(2,χ₋₃) = 5.5e−17; D(i) = L(2,χ₋₄) = 0.9159655941772190 = G; Humbert 4^{3/2}ζ_{Q(i)}(2)/4π² = G/3 = 0.305321864726, ×12 = 4G | **verified by computation**, not by database |
| 12 | `results/DB_AUDIT_2026-11-30.md` §2 | "x²−x+1 is simultaneously Φ₃ (the cyclotomic polynomial defining v = Φ₃(q))" | none (elementary) | x²−x+1 = Φ₆(x) = Φ₃(−x); Φ₃(q) = q²+q+1. The field 2.0.3.1's defining polynomial is x²−x+1, whose root ζ₆ = −ζ₃ generates Q(ζ₃) — the coincidence with the trefoil's Alexander polynomial stands, the index does not | **refuted** — correction in §3 |
| 13 | `results/DB_AUDIT_2026-11-30.md` §2 | "The only load-bearing number-field fact in the tree is the arithmetic of v = q²+q+1" | Q4, Q10 + the scan | false: card B11 names two quadratic fields, and `results/igp24/note_24T7418.md` is entirely a number-field/Galois-group argument resting on LMFDB | **refuted** |
| 14 | B195, B196, B197 (`Ihara zeta`, "graph primes") | zeta zeros, prime-trace recurrences | none | not LMFDB objects (graph zeta; the card says so itself) | **out of scope** |
| 15 | `results/erdos30/.../reports/05_fixed_primes.md:98` | "splitting of rational primes in a number field" | none | no field is named; it reports another paper's hypotheses | **out of scope** (nothing to query) |

Dates/versions: the only LMFDB citation in the tree that carries a date is
`results/igp24/note_24T7418.md` ("queried 2026-11-26", with the saved JSON). Card
B198's "LMFDB 37a1", `exit_v4_pass` §5's characters and `DB_AUDIT`'s §2 field all
quote LMFDB with **no version and no date**; B198 does not even say which table.

## 3. Refutations, with the exact correction

**R1 — `exit_v4_pass.md` §5/§11, "no stored special value".**
LMFDB's `lfunc_lfunctions` row for the conductor-3, degree-1 L-function (label
`1-3-3.2-r1-0-0`, `st_group mu(2)`, `types ["DIR"]`) stores
`values = [[1, "0.604599788078072616864692752547"]]` and
`order_of_vanishing = 0`, i.e. the special value L(1,χ₋₃) = π/(3√3) =
0.604599788078072616864692752547…, and also `leading_term =
0.480867557696828626181220063236`, which is a different quantity in LMFDB's
normalization (I did not pin that convention down; the audit rests on `values`).
Correct sentence: *LMFDB stores L(1,χ₋₃) and not L(2,χ₋₃); the value the paper
needs is outside what this table stores.* The claim that the connection "died" is
also reproducible in a weaker form: the mirror has no character-value table at all
(only `char_dirichlet`, `char_dirichlet_counts`, `char_dirichlet_stats`), so the
*character values* were never retrievable; only the character's invariants were.

**R2 — `DB_AUDIT_2026-11-30.md` §2, "x²−x+1 is Φ₃".**
x² − x + 1 = Φ₆(x) = Φ₃(−x). Φ₃(q) = q² + q + 1, which is v, not the field's
defining polynomial. Correct sentence: *x²−x+1 is Φ₆, the defining polynomial of
the discriminant −3 field (a root is ζ₆ = −ζ₃, so the field is Q(ζ₃)); it is the
same polynomial as the trefoil's Alexander polynomial, while v = Φ₃(q) is the
value of the other cyclotomic polynomial at q.* The three-way object identity the
audit wants (field ↔ Alexander polynomial) survives; the "Φ₃" label does not.

**R3 — `DB_AUDIT_2026-11-30.md` §2, "the only load-bearing number-field fact".**
Card B11 names Q(√−3) and Q(i) (both verified in `nf_fields`), and
`results/igp24/note_24T7418.md` is built on LMFDB's number-field table. Correct
sentence: *the only number-field fact in the `erdos30` gap lane is the Φ₃
arithmetic; the Atlas and `results/igp24/` contain others.*

**R4 (no correction needed, recorded for the record) — B198's witness numbers.**
The card's witness is exactly reproducible from LMFDB's a_p: 167 good primes below
1000, max \|a_p\|/√p = 1.9760, 25 of 167 (= 0.1497) with a_p² > 2p. Its "the books
hold to 2e−12" is weaker than the truth: E⁻ + E⁺ = 4p holds exactly (both terms are
integers), and my count from the LMFDB model agrees with LMFDB's Hecke eigenvalues
in 167 of 167 primes. The card's restriction "at an odd prime" is necessary and
sharp: its own curve balances at p = 2, where a₂ = −2 gives a₂² = 4 = 2p.

## 4. What LMFDB can and cannot settle about the tree's arithmetic

* **Can, and did.** (i) The one Atlas object it holds — 37.a1 — down to the
  individual Hecke eigenvalues, twice over (`ec_classdata.aplist` for p ≤ 97,
  `mf_hecke_traces` for all p < 1000), agreeing with point counts on the stored
  model. (ii) The twist class: the eight curves with the same j-invariant, each
  satisfying a_p(E^d) = (d/p)a_p(E). (iii) The two imaginary quadratic fields of
  B11 and the two characters of `exit_v4_pass` §5, with conductor, order, parity
  and ramification. (iv) The Galois-group/number-field data behind
  `results/igp24/`. (v) The one stored L-value L(1,χ₋₃) = π/(3√3).
* **Cannot.** (i) `ord_p(q) = 3` for p \| q²+q+1 — a statement about q and p, not a
  database row; I verified it by computation for all 114 prime powers q ≤ 500. The
  *consequence* p ≡ 1 mod 3 is the splitting law of 2.0.3.1, and that the database
  does pin: 3.b is the unique primitive quadratic character mod 3, its kernel is
  the squares {1}, so χ₃(p) = 1 ⟺ p ≡ 1 mod 3.
  (ii) **Ramanujan sums.** c_d(t) is the discrete Fourier transform of the
  indicator of (Z/d)^×; it is *not* a sum of Dirichlet character values — that sum
  is φ(d) if t ≡ 1 (mod d) and 0 otherwise (checked for d = 3,4,5,6,7,9,11:
  `q/char_vs_ramanujan.out`; e.g. d = 91, t = 13 gives 0, whereas c₉₁(13) = −12).
  So LMFDB's character tables do not contain Ramanujan sums even in principle, and
  in this mirror they contain no values at all. The bound \|c_d(t)\| ≤ gcd(d,t)
  follows from the closed form and is verified directly; it is not a database fact.
  (iii) Anything about mock/quantum modular forms (`corpus/bh_paper`), graph zeta
  (B195–B197), or the dilogarithm/L-value identities — LMFDB holds none of these
  objects.

## 5. What I could not reach

* **The L-function of χ₋₄** (conductor 4, degree 1). The `run_sql` call did not
  return within 60 s, twice. So L(1,χ₋₄) is not quoted; L(2,χ₋₄) = G was verified
  by my own computation instead.
* **A live `gps_transitive` row for 24T7418.** Two attempts failed on column names
  (`order` and `transitive_degree` need quoting / do not exist); I did not spend a
  third call, because the tree's saved record of 2026-11-26 is in the repository
  and the number it supplies (4608, 80) was independently recomputed from that
  record's generators by running `results/igp24/verify_24T7418.py`. The live
  number-field count (11 fields) *was* obtained.
* **Character values.** Not stored in this mirror; and the `/api/char_values/`
  route was the first request answered with a reCAPTCHA page. Consequences: χ₃(p)
  is never quoted numerically in this report; the splitting conclusion rests on the
  character's invariants plus orthogonality, which is a proof from the row, not a
  value lookup.
* **The knot↔number-field pairing in B11.** LMFDB holds the fields, not the knots;
  KnotInfo holds no shape field. Confirming that the figure-eight's tetrahedron
  shape lies in Q(√−3) needs a hyperbolic-geometry computation (SnapPy or the
  shape z = e^{iπ/3}), not a database. I did not run it, and I do not count the
  B11 field identification as verified beyond "these are the two fields the card
  names, and their invariants are as stated".
* **Existence of the difference sets** with parameters (21,5,1), (57,8,1), (91,10,1),
  (1057,33,1), (59293,244,1). That is the La Jolla repository's scope (`ljcr-query`,
  directions d5/d6), not LMFDB's. I checked only the arithmetic of v and k for those
  five (factorisation, ord_p(q) = 3, k(k−1) = v−1); I did not query LJCR.
* **A release string for the mirror.** Only the MCP server version (1.28.1) and
  per-request timestamps are printed; there is no LMFDB data release identifier to
  quote.
* **LMFDB's Sato–Tate group label for 37.a1.** `ec_classdata` in this mirror has
  no `st_group` column (columns are listed in `q/desc_ec.txt`), so the card's
  Sato–Tate citation is checked only as "the data are consistent with SU(2)"
  (mean x² = 0.237 vs 1/4, mean x⁴ = 0.117 vs 1/8) and as the exact value
  ½ − 1/π = 0.1817 that the card quotes. The card cites Sato–Tate as a prior
  source, not as a database claim.

## 6. Reproduction

| file | what it does |
|---|---|
| `mcp.py` | LMFDB MCP client (`--sql < file.sql`, `--list`, `<tool> '<json>'`) |
| `queries.md` | every SQL sent and the row returned, verbatim |
| `scan.py` → `q/scan.out`, `q/scan_hits.json` | the scope scan of §1 |
| `b198_check.py` → `q/b198_check.out` | point counts on the LMFDB models; Hasse; the 2p balance; E±; Sato–Tate moments; the seven twist comparisons |
| `singer_check.py` → `q/singer_check.out` | the Φ₃ arithmetic over all 114 prime powers q ≤ 500 and the five named parameter sets |
| `arithmetic_check.py` → `q/arithmetic_check.out` | Ramanujan sums (three definitions, the gcd bound, c₉₁(13), the first failure of τ(d)); the B11 dilogarithm/L-value identities; PSLQ |
| `q/*.txt`, `q/*.json` | raw tool output, saved as returned |

Commands: `python3 b198_check.py`, `python3 singer_check.py`,
`python3 arithmetic_check.py`, `python3 scan.py` (scan.py must be run from the
repository root), `python3 mcp.py --sql < q/q_ap37a.sql`.
