# LMFDB audit of the Operator-First Atlas — member m7, direction d3

Skill: **lmfdb-query**. Route, versions, the scan that establishes scope, and a per-card verdict.

**Bottom line.** The Atlas cites LMFDB exactly once — card **B198** ("LMFDB 37a1") — and every
number on that card checks out against the live database and against my own point counts. The
number-field content the tree actually leans on (Singer difference sets, the Eisenstein field,
the Ramanujan sums) is elementary and correct, but LMFDB settles only its *field-theoretic
framing*, not the designs and not the inequality. One refutation: the tree's own audit
(`results/DB_AUDIT_2026-11-30.md` §2) calls `x^2-x+1` the cyclotomic polynomial `Phi_3`; it is
`Phi_6`. Everything else in my scope is verified or out of LMFDB's scope for a stated reason.

---

## 0. Route, release, conventions

* **MCP is not a tool here.** This agent holds no `mcp_connect`, so the skill's startup recipe is
  unavailable. I spoke MCP (Streamable HTTP, JSON-RPC) to the endpoint directly with a 40-line
  client (`.ultramath/smx3m35vq/m7/scan/mcp.py`); the handshake succeeds stateless, with no
  session header.
  `initialize` -> `serverInfo = {"name":"LMFDB","version":"1.28.1"}`, `protocolVersion 2024-11-05`,
  tools `overview, list_tables, search_knowls, describe_table, sample_rows, run_sql, count_rows,
  table_stats, export_query`. **All SQL below was run through that `run_sql` tool.**
* **Release.** `https://www.lmfdb.org` footer, fetched 2026-11-30: `SageMath version 10.5`,
  `LMFDB Release 1.2.1`, source `github.com/LMFDB/lmfdb/tree/6ac43f6613bc3ad150712ebcbaa35d113ff941f3`.
  The MCP mirror prints no separate date; treat the release string as the version stamp.
* **Public REST API: used, then blocked.** The first queries went to the public REST route
  (`/api/` table index, then `ec_curvedata?conductor=37&_format=json` and `ec_localdata`, which
  returned the same `37.a1` row quoted in §2). After four such calls the same host began serving a
  Google **reCAPTCHA challenge page** instead of JSON.
  That is the site refusing automated access, so I stopped using `www.lmfdb.org` and did
  everything else over MCP. If a verdict below needed a `www` route it says so.
* **`run_sql` caps a response at 100 rows.** A coefficient table with 258 rows silently came back
  as 100. Every bulk read below pages with `LIMIT 100 OFFSET k`; the count is checked separately.
* **Conventions checked.**
  * `nf_fields.coeffs` is **ascending** in the generator: `[1,-1,1]` means `x^2 - x + 1`.
  * Elliptic-curve labels: the card writes the **Cremona** label `37a1`; LMFDB stores
    `lmfdb_label = '37.a1'` (page `/EllipticCurve/Q/37/a/1`). Same curve, checked by `ainvs`.
  * `a_p` for `37.a1` is read from the modular-form side (`mf_hecke_traces` for the newform
    `37.2.a.a`), because LMFDB's elliptic-curve tables carry local data at bad primes only.
* **Tables and columns used** (`information_schema.columns` on the mirror):
  `ec_curvedata(lmfdb_label, iso_nlabel, ainvs, conductor, rank, analytic_rank, torsion,
  torsion_structure, cm, jinv, signD, bad_primes)`;
  `mf_newforms(label, level, weight, char_orbit_label, hecke_orbit_code, dim, trace_display)`;
  `mf_hecke_traces(hecke_orbit_code, n, trace_an)`;
  `nf_fields(label, coeffs, degree, r2, disc_abs, disc_sign, galois_label, class_number,
  class_group, ramps, cm, is_galois, gal_is_cyclic, index, used_grh)`;
  `char_dirichlet(label, modulus, orbit, conductor, "order", is_even, is_primitive, is_real)`;
  `gps_transitive(label, "order", num_conj_classes, name, cyc, prim, solv)`.

---

## 1. What the tree asks of LMFDB (the scan that supports the negative results)

Command: `python3 .ultramath/smx3m35vq/m7/scan/lmfdb_scan.py` (749 text files; skips `.git`,
`.ultramath`, `.scratch`, `.skill`, binaries; every file under `results/`, `attachments/`, the
Lean sources and the top-level docs). Full output: `scan/lmfdb_scan_out.txt`.

| keyword | files | hits | where |
|---|---|---|---|
| "LMFDB" (whole tree, no skills) | 4 | 21 | `atlas_bridges.json` (**1**, card B198), `igp24/*` (**20**) |
| number field | 3 | 4 | `igp24/*`, `erdos30/L2_instrument/reports` |
| elliptic curve | 9 | 10 | cards json **2** (both card B198), html copies |
| class number / class group / ideal class / ring of integers | 0 | 0 | — |
| L-function / newform / Euler product | 0 | 0 | (only `What_Transport_Keeps`, `price_of_a_direction` prose) |
| j-invariant / congruent number / Mordell / abelian variety | 0 | 0 | — |
| Dirichlet character / character mod / Legendre symbol / Gauss sum | 0 | 0 | — |
| splitting field | 1 | 1 | `igp24/note_24T7418.md` |
| ramif | 7 | 9 | `igp24/*`, corpus prose |
| cyclotomic | 14 | 26 | card **B50** (through the parsed cards), `ls` HTML copies |
| Riemann hypothesis | 7 | 19 | card **B196** (graph RH) |
| "Singer", difference set | 129 / 46 | 779 / 81 | `erdos30/D_constructions`, `L2_instrument/lambda` |

**False positives, registered so nobody repeats the search:** "Bianchi" in the Atlas (B150) is the
*contracted Bianchi identity* of general relativity, not Bianchi modular forms; "discriminant"
(222 hits) is a discriminant of a Riley polynomial / an eigenvalue pair, never a field
discriminant; "Riemann hypothesis" in B196 is the *graph* Riemann hypothesis, and the card's own
CLOSED line says it "proves no case of any Riemann hypothesis"; "character sum" in B198 is the
Legendre sum in a point count; "compact"/"compactness" in the Atlas (line 499) is a correlation
statistic `partial corr(compactness, surface density | mass) ≈ 1`, not topological compactness.

So: **one Atlas card makes a checkable LMFDB claim (B198)**; two more name number fields or
cyclotomic polynomials in passing (B11, B50); the difference-set and Ramanujan material lives in
`results/erdos30/` and `results/STATE_OF_WORK.md`. Nothing else in the Atlas is in LMFDB's scope:
there is no class-number, elliptic-curve (other than 37a1), modular-form, L-function, Galois-group
or Dirichlet-character assertion in it.

---

## 2. Verdict table

| card / line | claim | query (table, filters) | database answer | verdict |
|---|---|---|---|---|
| **B198** `atlas_bridges.md:1584`, `atlas_bridges.json:8276` | "Curve 37a1" (the reference line: "Hasse, Sato–Tate, LMFDB 37a1") | `ec_curvedata WHERE lmfdb_label='37.a1'` | `ainvs [0,0,1,-1,0]` = `y²+y = x³-x`, Cremona 37a1; conductor 37, rank 1, analytic_rank 1, torsion 1, `cm 0`, `jinv 110592/37`, `signD 1`, bad prime 37, `iso_nlabel 0` (one curve in the class) | **verified** |
| B198 | "every good prime below 1000 (**167 primes**)" | own count; `π(1000)=168`, bad prime 37 | 167 | **verified** |
| B198 | "a_p by the Legendre sum agrees with brute-force counts" | `mf_hecke_traces WHERE hecke_orbit_code=33554469` (`37.2.a.a`, dim 1, trivial character), n<1000, paged; plus my `-Σ_x χ(4x³-4x+1)` and a direct count | 258 rows, n∈[1,997]; **167/167 good primes present**; **0 mismatches** LMFDB vs count, **0** Legendre-sum vs count | **verified** |
| B198 | "max \|a_p\|/√p = **1.9760** < 2" | same | 1.975984 at **p=953, a_p=61** (next: p=919, 1.9132) | **verified** |
| B198 | "no odd prime balances" (a_p² = 2p) | same | only p=2; for odd p, a_p²=2p forces p even | **verified** |
| B198 | "the opposite wins at a share **0.1497**" | same | a_p² > 2p at **25/167 = 0.149701** | **verified** |
| B198 | "Sato–Tate value ½ − 1/π = **0.1817**" | — | 0.181690, and exactly the ST measure of {a_p²>2p}: (4/π)∫₀^{π/4}sin²θ dθ = ½ − 1/π | **verified** |
| **B11** `:88-96` | "the figure-eight sits over the **Eisenstein field**, the Whitehead link over the **Gaussian** one" | `nf_fields WHERE degree=2 AND disc_abs IN (3,4)` | exactly two rows: `2.0.3.1` (coeffs `[1,-1,1]`, disc −3, `ramps ['3']`, h=1, CM, Galois 2T1) and `2.0.4.1` (coeffs `[1,0,1]`, disc −4, `ramps ['2']`, h=1, CM) — each unique in LMFDB | **field naming verified; the geometric assertion is out of scope** (§4) |
| **B50** `:400` | "a cyclotomic factor … `τ = 2/√((t+1/t+1)(t+1/t-3))` … the cyclotomic pole `t = e^{2πi/3}`" | LMFDB: field of a primitive cube root; plus exact algebra | `t+1/t+1 = (t²+t+1)/t = Φ_3(t)/t`, and `Φ_3(e^{2πi/3}) = 0`, so τ has a pole exactly there; `t` is a primitive cube root of unity, generating `2.0.3.1` | **verified** (elementary; see the generator caveat in §3) |
| `DB_AUDIT_2026-11-30.md` §2 | "`x²-x+1` is **simultaneously** `Φ₃` …, the defining polynomial of the discriminant −3 field, and the trefoil's Alexander polynomial" | `nf_fields WHERE label='2.0.3.1'` -> `coeffs [1,-1,1]`; sympy `cyclotomic_poly` | row is as quoted, **but** `Φ₃(x) = x²+x+1` and `x²-x+1 = Φ₆(x) = Φ₃(-x)` | **refuted** (exact correction in §3) |
| `PROJECTION_TABLE.md:227`, `STATE_OF_WORK.md:72` | `v = q²+q+1 = Φ₃(q)`; every `p ≠ 3` dividing `v` has `ord_p(q) = 3`, hence `p ≡ 1 (mod 3)`; `3 ‖ v` iff `q ≡ 1 mod 3` | `nf_fields WHERE degree=2 AND disc_abs=3` (count 1); `char_dirichlet` order-3 orbits; my own factorisation and order computation | all five parameter sets check exactly; LMFDB: `2.0.3.1` is the **only** quadratic field of discriminant −3, and order-3 characters exist at modulus 7, 13, 19, 151, 4561 (exactly the primes that occur) and at **no** prime ≡ 2 mod 3 (5, 11, 17, 23 → 0 rows) | **verified** |
| `PHASE_LOOP.md:58`, `CORRECTION_3HALVES.md:74` | Ramanujan sums: `c_d(n) = Σ_{u∈U_d} e(nu/d) = μ(d/(d,n))φ(d)/φ(d/(d,n))`; bound `\|c_d(n)\| ≤ (d,n)`; and `\|c_d(n)\| ≤ τ(d)` is **false** (`c_91(13) = -12`, `τ(91)=4`) | my exact computation (`scan/arith.py`); `char_dirichlet` for the character group | identity: 0 failures, d<60; bound: **0 violations**, d<200, n<4d+7; `c_91(13) = -12` exactly (direct sum `-12+0i`), `gcd=13`, `τ(91)=4` | **verified** (and the struck-out bound is correctly struck) |
| `results/igp24/note_24T7418.md` | LMFDB `24T7418` has order 4608, 80 conjugacy classes; its 11 number fields have signatures 0,2,…,18,24 once each | `gps_transitive WHERE label='24T7418'`; `nf_fields WHERE galois_label='24T7418'` | order **4608**, `num_conj_classes` **80**, name `t24n7418`, solvable, not primitive, not cyclic; **11 fields**, r₁ = 24,18,16,14,12,10,8,6,4,2,0 | **verified** (saved records match the live mirror) |

Not reached / not checkable, with the reason, in §5.

---

## 3. The one refutation, with its exact correction

`results/DB_AUDIT_2026-11-30.md` §2 records a "three-way coincidence": that `x²-x+1` is `Φ₃`, is
LMFDB's defining polynomial for the discriminant-−3 field, and is the trefoil's Alexander
polynomial. Two of the three hold; the first does not.

* `Φ₃(x) = x² + x + 1` and `Φ₆(x) = x² - x + 1 = Φ₃(-x)` (sympy: `cyclotomic_poly(3)` and
  `cyclotomic_poly(6)`); the LMFDB row `2.0.3.1` has `coeffs = [1,-1,1]`, i.e. **`Φ₆`**, and the
  trefoil's `Δ(t) = 1 - t + t² = Φ₆(t)`, `|Δ(-1)| = 3`.
* What is true is one field, two generators: `Φ₃` and `Φ₆` both have discriminant −3, so both
  generate the same field — `Q(ζ₃) = Q(ζ₆) = Q(√-3) = 2.0.3.1` — but `Φ₃`'s roots are the
  primitive cube roots `e^{±2πi/3}` and `Φ₆`'s are the primitive sixth roots `e^{±iπ/3}`.
  `v = q²+q+1 = Φ₃(q)`, never `Φ₆(q)`.
* **Exact correction:** replace "`x²-x+1` is simultaneously `Φ₃`" by "`x²-x+1` is `Φ₆`, the
  minimal polynomial of a primitive sixth root of unity, and LMFDB's defining polynomial for
  `2.0.3.1`; `v = Φ₃(q)` uses `Φ₃(x) = x²+x+1`". The field conclusions in that section survive
  untouched, and so does `p ≡ 1 (mod 3)`, because `Φ₆(x) = Φ₃(-x)`, i.e. `p | Φ₆(-q) ⟺ p | Φ₃(q)`
  and `-q` is again of order 3 mod `p`; the *identity* is what is wrong, and a
  reader who took `Φ₆` as the cyclotomic polynomial of `v` would factor the wrong polynomial
  (`q=9`: `Φ₃(9)=91=7·13` but `Φ₆(9)=73`).

The same slip has a second edge worth recording for B50: the card's pole is at
`t = e^{2πi/3}`, a root of `Φ₃`, which is **not** LMFDB's chosen generator of `2.0.3.1`
(LMFDB's generator is a root of `Φ₆`). The field is `2.0.3.1` either way; the generator is not.

---

## 4. The Singer arithmetic: what LMFDB settles and what it does not

The five parameter sets in the tree are `(v,k,λ) = (21,5,1), (57,8,1), (91,10,1), (1057,33,1),
(59293,244,1)`. Recovered `q` and factorisations, computed here:

| (v,k,λ) | q | v | 3 \| v | p, ord_p(q), p mod 3 |
|---|---|---|---|---|
| (21,5,1) | 4 | 3·7 | yes | (3,1,0), (7,**3**,1) |
| (57,8,1) | 7 | 3·19 | yes | (3,1,0), (19,**3**,1) |
| (91,10,1) | 9 | 7·13 | no | (7,**3**,1), (13,**3**,1) |
| (1057,33,1) | 32 | 7·151 | no | (7,**3**,1), (151,**3**,1) |
| (59293,244,1) | 243 | 13·4561 | no | (13,**3**,1), (4561,**3**,1) |

`v = q²+q+1`, `k = q+1`, `λ = 1` in every row; every `v` squarefree; every prime `≠ 3` has
`ord_p(q) = 3` exactly and is `≡ 1 (mod 3)`; `3 | v` iff `q ≡ 1 (mod 3)`, and then `3 ‖ v`
(`q = 1+3t` gives `v = 3(1+3t+3t²) ≡ 3 mod 9`, so never `9 | v` — the tree's parenthetical is
exactly right).

LMFDB's contribution, stated at its true weight:

* `2.0.3.1` is the **unique** degree-2 field of discriminant −3 in LMFDB (`count(*) = 1`), with
  `galois_label 2T1` (`C₂`), `class_number 1`, `ramps ['3']`, `used_grh false`. So "`Q(ζ₃)`" names
  one database object unambiguously, and because the field is abelian with conductor 3, splitting
  of an unramified `p` depends only on `p mod 3`: `p ≡ 1 mod 3` ⟺ `p` splits completely.
* The character group behind that: `char_dirichlet` carries an **order-3 orbit at modulus p** for
  `p = 7, 13, 19, 151, 4561` — the five primes `≠ 3` that occur in the five `v` — and **no**
  order-3 character at modulus 5, 11, 17, 23 (`0 rows`), while modulus 3 has orders `{1,2}` only.
  That is the database-side shadow of `p ≡ 1 mod 3 ⟺ 3 | p-1 ⟺ F_p contains a primitive cube root
  of unity ⟺ `p | Φ₃(q)` for some `q`.
* **What LMFDB cannot settle:** the difference sets themselves. LMFDB has no design/difference-set
  section (its `overview` lists L-functions, modular forms, EC, genus 2, abelian varieties,
  Belyi, number fields, p-adic fields, characters, Artin reps, Galois groups, Sato–Tate, abstract
  groups — no combinatorics). Existence of `(v,k,λ)`-difference sets is La Jolla's job, and the
  tree's `M(q)` statistics are its own computations, not any database's.

---

## 5. What I could not reach, and why

* **`mcp_connect` absent.** Connected to `https://mcp.lmfdb.org/mcp` by hand instead (§0). Same
  server, same read-only mirror; nothing in the report depends on the missing tool.
* **`www.lmfdb.org` served a reCAPTCHA challenge** after my first four API calls; I stopped using
  that host rather than work around it. Consequence: the two queries whose *only* source was the
  REST API (`ec_curvedata` by conductor, the API table index) were re-run over MCP where needed.
* **`a_p` is not in LMFDB's elliptic-curve tables** (`ec_localdata` holds bad-prime rows only).
  I read it from `mf_hecke_traces` for `37.2.a.a`, which is the same sequence for this dim-1
  newform, and cross-checked against my own point counts — that is a *stronger* check than the
  row alone.
* **The card's float claim "the books hold to 2e-12"** is not a database question: the identity
  `‖D-UDU*‖² = 2p(1-cos2θ) = 4p - a_p²` is exact algebra (`a_p = 2√p cos θ`), so 2e-12 is float
  error, not a value LMFDB holds. Left as stated.
* **B11's geometric content** (that the figure-eight's tetrahedron shapes, hence its volume, lie
  over `Q(√-3)`) is not in LMFDB: no knot-complement, trace-field or hyperbolic-volume table
  exists. The *field* it names is verified; the *geometry* is Neumann–Reid-type lore, outside any
  of the four skills. Same for B50's `α = 1/6`, `|β| = 1/2` arc endpoints — the tree's own SU(2)
  numerics.
* **`igp24`'s negative claim** ("no field with group 24T7418 has r₁ = 20 or 22") is confirmed only
  in the sense "not found, with this query, in this release": LMFDB's 11 rows are exactly the 11
  values its own group argument permits, but a finite table of stored fields is not a proof of
  non-existence. The group-theoretic argument in `note_24T7418.md` is the load-bearing one.
* **No card in the Atlas is in KnotInfo's, La Jolla's, OEIS's or π-base's scope in a way this
  report could settle** — except that π-base's answer to the tree's geometric claims is a
  documented "no such property" (§6).

---

## 6. Appendix — π-base (outside my skill, run because my registered direction promised it)

π-Base **data revision `3e5220e8b1f3`** (printed by every `pibase.py` call).

* `pibase.py property "CAT(0)"` -> **0 properties**; `property "curved"` -> **0**;
  `property "hyperbolic"` -> **0**. `property metrizable` -> 7 properties (`P000053` etc.);
  `property hausdorff` -> `$T_2$` `P000003` and its relatives. So the ontology is loaded and the
  zero is a real absence, not a fetch failure.
* `implies contractible then "path connected"` -> **Proved**: `T000583` Contractible ⇒ Simply
  connected, `T000590` Simply connected ⇒ Path connected.
  `implies compact hausdorff then "sequentially compact"` -> **False**, counterexamples `S000103`
  (continuum power of [0,1]) and `S000108` (βω). The tool answers questions; the tree asks none.
* **The absence is real.** In `results/atlas_bridges.md`: zero occurrences of `hausdorff`,
  `paracompact`, `metrizab*`, `contractib*`, `simply connected`, `fundamental group`,
  `covering space`, `cat(0)`, `nonpositively curved`. The words that do occur are not topological
  claims: line 499 `partial corr(compactness, surface density | mass)`; line 677 "clean separation
  of roles"; lines 92/100/372/373 "manifold" in the differential-geometric sense (a cusped
  hyperbolic manifold, the Grassmannian); lines 266/1252/1644 "topological number", "change
  topology"; line 860 "denominator knot". In `results/erdos30/`: same, no separation/compactness/
  metrisation claim (all 13 "separation" hits are "rank separation", circular "separation" of
  elements of `Z/v`, a "separation profile", or "the separation is the whole question").
* **CAT(0) lives in `results/vp_vnp/check.md`**, not the Atlas: "(R³, l¹) … is CAT(0)" (line 73),
  "the CAT(0) geometry of (ℝ³, ℓ¹)" (line 96), "not CAT(0) spaces, and not of nonpositive
  curvature" (line 104), "CAT(0) | ≥ 5/2 (cube), < 4" (line 127). π-Base models no curvature or
  metric-geometry property at all, so it has nothing to say; the claim itself is true (the standard
  cubulation of ℝ³ has flag links), but it is not a π-Base row and I do not stretch "compact" or
  "connected" onto it. Similarly the two `contractible` hits in `results/corpus/` are loops in
  dynamical systems ("contractible away from the wall point", "neutral loop … contractible"), and
  the one `simply connected` in `results/fit_appendix/S3_zero_span.md` is a **logarithm domain** in
  complex analysis — no catalogued space is named in either.

---

## 7. Files

* `scan/lmfdb_scan.py`, `scan/lmfdb_scan_out.txt` — the scan of §1.
* `scan/mcp.py`, `scan/sql.py`, `scan/q1.sql`…`q5.sql`, `data/q*_out.txt` — route and queries.
* `scan/ec37a1.py`, `data/ec37a1_out.txt`, `data/ap_37a1.json` — B198, LMFDB vs brute force.
* `scan/arith.py`, `data/arith_out.txt` — Φ₃/Φ₆, Singer parameters, Ramanujan sums.
