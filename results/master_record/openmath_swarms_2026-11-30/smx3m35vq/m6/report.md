# KnotInfo audit of the knot content of the operator-first Atlas

Member m6, direction d1 (skill: **knotinfo-query**). No file outside this directory was edited.

## Database, release, method

* Release, printed by the installed script:
  `python3 .skill/knotinfo-query/scripts/knotinfo.py version`
  → `database_knotinfo 2026.11.2 (database_knotinfo-2026.11.2-py3-none-any.whl), from KnotInfo and
  LinkInfo by C. Livingston and A. H. Moore`.
* Table read: the `knotinfo_data_complete.csv` inside that wheel through the skill script's own
  `table()` loader. **12,966 knot rows, 248 columns** (12,965 prime knots + the unknot;
  `stats crossing_number`: 13→9988, 12→2176, 11→552, 10→165, 9→49, 8→21, 7→7, 6→3, 5→2, 4→1,
  3→1, 0→1). LinkInfo was read only for one cross-check (4188 oriented link rows).
* **KnotInfo contains prime knots and the unknot only — no connected sums.** Every card below whose
  subject is a composite knot (the square knot, B7) is therefore *not* a database row; I say
  explicitly which connect-sum and mirror facts I used.
* Columns used, by KnotInfo label: Name, Crossing Number, Alternating, Braid Notation, Signature,
  **Signature function**, Determinant, Genus-3D, Bridge Index, Two-Bridge Notation, Fibered,
  Symmetry Type, Geometric Type, Volume, Alexander, Jones, HOMFLY, Conway, Seifert Matrix,
  Khovanov Red Z Poly, HFK Polyomial, Turaev Genus.
  (`python3 .skill/.../knotinfo.py columns`.) Two of these columns are not in the script's default
  `show` list and are the ones that settle most of the cards: `signature_function` (the
  Levine–Tristram function as a piecewise list) and `seifert_matrix` (which lets σ_ω be recomputed
  from scratch and checked against the card's own formula).
* Conventions I had to establish from the data and then checked:
  * Alexander polynomial is given symmetrised, with Δ(1)=±1; determinant = |Δ(−1)|
    (checked: 0 exceptions in 12,965 nontrivial rows; the unknot has Δ=1 and determinant 0 by
    KnotInfo's convention).
  * `knotinfo.py` lists **one knot of each mirror pair**. Mirror sends Δ(t)→Δ(1/t) (=Δ), Jones
    J(t)→J(1/t), HOMFLY v→1/v, and the Levine–Tristram function σ_ω→−σ_ω. I verified each of these
    against pairs in the table before using them.
  * `signature_function` is a piecewise list `[[x, [before, average, after], m], …]` with
    **x = θ/π and ω = e^{iθ}**, x∈(0,1]. Established empirically and then checked globally:
    the last value equals the `signature` column in **all 12,965** rows with a non-trivial entry;
    recomputing σ_ω = sign[(1−ω)V+(1−ω̄)Vᵀ] from the `seifert_matrix` column reproduces the
    column entries (e.g. 3_1: computed 0 for x<1/3, −1 at x=1/3, −2 for x>1/3 — exactly
    `[[0.3333333333, [0, -1, -2], 1]]`).
  * `three_genus` = classical 3-genus; deg Δ ≤ 2·genus holds in every row (equality in 12,722;
    strict inequality in 244 non-alternating 11n/12n rows, two of which have Δ=1 — e.g. 11n_34).

Reproduction script: [audit_knot.py](audit_knot.py) (loads the same table through the skill script
and re-runs every global count below).

---

## The card table

| Card (line in results/atlas_bridges.md) | Claim | Query | Database answer | Verdict |
|---|---|---|---|---|
| **B7** (56–62) | "the square knot has a double root [of Δ] on the unit circle" | `show 3_1 alexander_polynomial seifert_matrix signature signature_function` + exact arithmetic | Square knot = 3_1 # m(3_1) is **not a KnotInfo row** (no composite knots). Δ(3_1) = `1-t+ t^2`; Δ(K₁#K₂)=Δ(K₁)Δ(K₂) and Δ(mK)(t)=Δ(K)(1/t)=Δ(K) ⇒ Δ(square)=(1−t+t²)²=t⁴−2t³+3t²−2t+1, roots e^{±iπ/3}, **each of multiplicity 2**, both on \|t\|=1 (Δ(e^{±iπ/3})=1.1e−16; u-reduction = (u−1)², cos θ = ½) | **verified** |
| **B7** (60–62) | "…and a signature identically zero" (also upg v3.2: "carries unit-circle roots of multiplicity two and never steps") | σ_ω = sign[(1−ω)V+(1−ω̄)Vᵀ] with V(square) = V(3_1) ⊕ (−V(3_1)ᵀ), V(3_1)=[[−1,0],[−1,−1]] from `seifert_matrix` | 0 at all 23 points ω=e^{iπk/24} and at 200 further phases; two independent reasons: σ_ω(mK)=−σ_ω(K) and σ_ω(K₁#K₂)=σ_ω(K₁)+σ_ω(K₂) ⇒ σ_ω(3_1#m3_1)≡0 | **verified** |
| **B7** (58) | "σ_K can only change at roots of Δ lying on the unit circle … no claim runs in the other direction" | all 12,965 rows: jump set of `signature_function` vs unit-circle roots of Δ | **17,360 jumps**; every jump is at a root (0 violations) and every unit-circle root is a jump (0 violations) | **verified** (data consistent with the Gilmer–Livingston statement; the card's "may, not must" is what keeps it consistent) |
| **B10** (84) | "the determinant alone does not identify a knot" | `find determinant=3 --columns name,signature,three_genus --all`; `stats determinant` | 132 distinct knots share determinant 135; determinant 3 is shared by **64** knots, e.g. 3_1 (σ=−2, genus 1, Δ=1−t+t²) and 8_19 (σ=−6, genus 3, Δ=1−t+t³−t⁵+t⁶) | **verified** |
| **B10** (82–86) | "the constant term of the Riley polynomial is the Alexander polynomial" | no column | KnotInfo has `a_polynomial`/`boundary_slopes` but no Riley polynomial, no deformation variable, no torus-torsion column | **out of scope** |
| **B51** (408–414) | reciprocal symmetry collapses Δ to a polynomial in u=t+1/t; root on the circle ⇔ real root of the reduction (for two-bridge knots it decides the arc) | all 12,966 rows | Δ(t)=Δ(1/t) in **all 12,966** rows (0 failures). Exact identity checked: t²(au²+bu+(c−2a)) = at⁴+bt³+ct²+bt+a with u=t+1/t. #distinct unit-circle root positions = #real roots of the u-reduction in (−2,2) in 12,938 of 12,946 nontrivial rows; the other 8 all have Δ=(1−t+t²)⁵, where the float count splits a 5-fold root but the exact reduction is (u−1)⁵, one root at u=1 | **verified** |
| **B94** (752–758) | "ten two-bridge knots, n = 6 to 96"; "every two-bridge knot tested returns a non-unit twisted polynomial" | `find "two_bridge_notation~"` / `bridge_index=2` | 714 rows carry a Two-Bridge Notation, and **the same 714** rows have Bridge Index 2 (symmetric difference 0) — the class is well defined and has 714 members through 13 crossings. The ten knots are **not named** anywhere in the Atlas or the corpus; "n = 6 to 96" is a permutation degree; there is no twisted-Reidemeister-torsion, permutation-representation or η column | **out of scope** (nothing in the row set can confirm or refute it) |
| **B106** (848–854) | "For 21 computable volume-different pairs in the 11–12 crossing census, colors 2 and 3 have identical Laurent coefficient lists … Color 4 gives a differing modular evaluation" | named pairs: `show 11a_196 11a_216 11n_4 11n_21 alexander_polynomial jones_polynomial homfly_polynomial volume signature`; global pairing over all 12,965 rows | Named pairs (VOTKP v2.9 §13.4) hold: **11n_4 / 11n_21** have *identical* Δ, Jones **and** HOMFLY, volumes 12.5530574706 / 12.4679853115 (tree: 12.5531 / 12.4680); **11a_196 / 11a_216** have identical Δ and identical Jones and HOMFLY **after mirroring one knot** (the "declared mirror convention"), volumes 17.2855197857 / 17.2795328928 (tree: 17.2855 / 17.2795). Global: blind pairs (equal Δ and equal-or-mirrored Jones+HOMFLY) with both knots at 11–12 crossings = **286**, of which 101 equal volume and 185 volume-different (tree: 285 / 101 / 124 "computable"); colour 3 and colour 4 are **not** in KnotInfo (only the Jones = colour 2) | **partly verified** — the named pairs and the colour-2 half are verified; colour 3/4 out of scope |
| **B107** (856–862) | "T(3,4) supports the five loading values shown" | `show 8_19` | 8_19: `geometric_type = torus knot T(3,4)`, 8 crossings, braid `[1,1,1,2,1,1,1,2]`, bridge_index 3, Δ=1−t+t³−t⁵+t⁶, determinant 3, σ=−6, genus 3, fibered, volume 0. (5_1 = `torus knot T(2,5)`, so "different denominator knots share a charge" names two genuine, distinct knots.) The five Hopf charges 7,10,11,13,15 come from the Skyrme–Faddeev rational-map construction and are **not a KnotInfo column** | **knot identity verified; loading values out of scope** |
| **B157** (1256–1262) | σ_ω = sign[(1−ω)V+(1−ω̄)Vᵀ]; "the mirror image reverses it, so an amphichiral knot such as the figure-eight carries the zero record everywhere" | `show 4_1 signature symmetry_type signature_function seifert_matrix`; recompute σ_ω over 71 phases | 4_1: `symmetry_type = fully amphicheiral`, signature 0, **`signature_function = [0]`** (no jump anywhere on the circle); σ_ω recomputed from its own Seifert matrix [[1,0],[−1,−1]] = 0 at all 71 phases. The formula itself reproduces the `signature` column in all 12,965 rows | **verified** |
| **B157** (1261) | "Seifert-fibred pieces carry fractional values" | no column | KnotInfo records no fractional signature values; for the Seifert-fibred rows it has (torus knots) `signature_function` is integer-valued | **out of scope** (the claim is about the framework's conjecture grade, not about a database field) |
| **B163** (1304–1310) | torus-knot SU(2) arcs: (p−1)(q−1)/2 arcs, ends at unit-circle roots of Δ, count = ½\|σ_ω\| | all rows with `geometric_type ~ "torus knot"` | 8 torus knots: 3_1=T(2,3), 5_1=T(2,5), 7_1=T(2,7), 8_19=T(3,4), 9_1=T(2,9), 10_124=T(3,5), 11a_367=T(2,11), 13a_4878=T(2,13). For **every one**: (p−1)(q−1)/2 = Genus-3D = #unit-circle root pairs of Δ = \|σ(−1)\|/2 (e.g. 8_19: 3 = 3 = 3 = 6/2; 10_124: 4 = 4 = 4 = 8/2, determinant 1) | **verified** (the count side; the SU(2)-representation count itself is a theorem, not a column) |
| **B174** (1392–1398) | "The chiral torus knots are carried to their conjugates, with signatures of opposite sign"; "the amphichiral figure-eight is its own mirror"; "for 8₁₉ the constant … repeats with period 16" | `show 8_19 4_1 symmetry_type signature` | 8_19: `symmetry_type = reversible` (not amphicheiral) ⇒ chiral; σ(8_19) = −6, its mirror (not a row) has +6. 4_1: fully amphicheiral. Kashaev invariants / coloured Jones / period-16 constants are **not** KnotInfo columns | **chirality and signature sign verified; period 16 out of scope** |
| **B11** (88–94) | "the figure-eight sits over the Eisenstein field, the Whitehead link over the Gaussian one" | `show 4_1 volume`; `show "L5a1{1}"` (LinkInfo) | 4_1 volume 2.0298832128; Whitehead link L5a1{1} = 5²₁, volume 3.66386237670887604523. **No trace-field / arithmetic-invariant column** in KnotInfo or LinkInfo | **out of scope** |
| **B8, B49, B50, B52, B53** (64–70, 392–430) | peripheral gap λ_min = 2π·dist; Hessian = adjoint torsion; two-factor adjoint torsion of 4_1; arc endpoints; MMR/AJ | — | No KnotInfo column for the Riley polynomial, the deformation variety, adjoint torsion, SU(2) arcs, gap sizes or A-polynomial values (the `a_polynomial` column exists but the cards quote no value from it) | **out of scope** |
| **B68, B123, B145** (544, 984, 1160) | "signature", "signature of the coupling", "σ_ε(J_μ)" | — | These are matrix/operator signatures and a pseudospectrum, not knot invariants | **out of scope** (word match only) |

Note on the B7 signature-function row. In the *prime knot* table the jump list coincides exactly with
the unit-circle root positions (17,360 entries, 0 mismatches either way), which is stronger than the
card asserts but does not contradict it. What does fail, and is what the card's "may, not must" is
about, is "root ⇒ the value actually steps": **513 of the 17,360 entries have size 0**. Exact
factorisation confirms those sit at multiple roots — 13a_3730, 13a_1662, 13a_3034, 13a_4637 and
13a_3376 all have Δ = −(t²−3t+1)(t²−t+1)⁴, so the root at e^{±iπ/3} has multiplicity 4
(13a_3730 entry `[[0.3333333333, [0, 1, 0], 1]]`, 13a_3376 entry
`[[0.3333333333, [0, -2, -4], 2]]`); 8_10 and 10_143 have Δ = (t²−t+1)³ and jump by 2. The card's
own counterexample is the **square knot**, a connected sum, which is not in KnotInfo. This also
confirms the caption of Fig. 20 in VOTKP v2.9 ("every simple root changes it by ±2; zero changes
occur only at even multiplicity") on the rows where the multiplicity is not 1 or 2.

---

## Numbers in results/corpus that KnotInfo settles

These are not in the Atlas cards themselves (I grepped `results/atlas_bridges.md` for
`17,360`, `11,283`, `2,525`, `1,960`, `13a`, `K11`, `8_19`: 0 hits each) but they are the
database-derived numbers behind the L5/L7 cards, so I checked them.

| Claim (source) | Database answer | Verdict |
|---|---|---|
| VOTKP v2.9 Table 7 / Fig. 21: **five** pairs through 10 crossings identical on HOMFLY, Alexander and Jones, separated by volume; volumes (0; 4.056860224), (7.801341224; 8.901516637), (10.579021917; 11.163390642), (11.875779604; 12.398802156), (12.888740330; 13.874789570) | Exactly **5** blind pairs through 10 crossings, all volume-different, and the five volume pairs are **5_1/10_132** (0 / 4.0568602242), **8_8/10_129** (7.8013412244 / 8.9015166372), **8_16/10_156** (10.5790219168 / 11.1633906421), **10_25/10_56** (11.8757796036 / 12.3988021558), **10_40/10_103** (12.8887403302 / 13.8747895699) — 5/5 match on the quoted volumes. The first pair is mirror-matched: HOMFLY(10_132) = HOMFLY(5_1) with v→1/v, Jones likewise with t→1/t, Δ identical | **verified** |
| VOTKP: "through 12 crossings the tables give 354 blind pairs", "volume differs 253", "equal volume 101" | 354 / 253 / 101 — exact, and only with the mirror convention (direct-only: 253) | **verified** |
| VOTKP: "at 11 and 12 crossings … 285 blind pairs: 101 equal volume, 124 different volume and computable, the rest exceed the engine" | both knots at 11–12 crossings: **286** pairs = 101 equal volume + 185 volume-different | **101 exact; total 1 more than quoted; "124 computable" is a subset of my 185, so not contradicted** |
| VOTKP: "all 11,283 thin knots through 13 crossings" | **11,283** rows have the reduced Khovanov polynomial supported on a single diagonal (q−2h const) **and** the HFK polynomial on a single diagonal (a−m const); the two criteria select exactly the same 11,283 of 12,966 rows | **verified exactly** |
| VOTKP Fig. 20: "the change of the Levine–Tristram signature across each of the **17,360** unit-circle Alexander roots of the prime knots through 13 crossings" | `signature_function` has exactly **17,360** jump entries, one per conjugate pair of unit-circle roots; the two sets coincide in both directions | **verified exactly** |
| VOTKP §11.5: of the 2,525 thin, same-signature blind pairs, the signature function separates exactly one, **13a_3542 against the mirror of 13a_4018**, on the window t∈(0.4388,0.4609), one +2 and one −2, sharing HOMFLY, Alexander, Jones, Khovanov, HFK, classical signature 0, volumes 22.6445 / 22.6783 | Both rows confirm every quoted value: Δ identical (degree 10), `signature_function` **identical** for both = `[[0.4388324620,[0,-1,-2],1],[0.4608892336,[-2,-1,0],1]]` (these two numbers are also exactly the two unit-circle roots of their Δ, computed: 0.43883246203159787, 0.46088923357718276), signature 0 both, HFK identical, reduced Khovanov equal after the mirror, HOMFLY and Jones equal after the mirror, volumes 22.6445088048 / 22.6783271920. So 13a_3542 has σ_ω=−2 on the window and its mirror-partner has +2 | **verified** (up to the stated mirror convention) |
| VOTKP: "of 2,525 thin, same-signature blind pairs … none separated", "84 pairs with a different signature" | with the mirror-aware signature convention: blind pairs through 13 crossings = 2,918; same-signature 2,845 (2,384 if both knots must be thin), different-signature 73 (26 if both thin) | **not reproduced**: 2,525/84 vs 2,384/26 (both-thin) or 2,845/73 (no thin filter). Total blind pairs also differs: 2,918 vs the table's 3,085 (equal-volume 1,125 matches exactly) |

The through-12 and through-10 numbers reproduce **exactly** with the relation "equal Δ and
equal-or-mirrored Jones and HOMFLY"; the through-13 numbers reproduce exactly for the equal-volume
column and for the thin count, and not for the volume-different column (1,793 vs 1,960) or the
signature split. I could not locate the extra 167 pairs in the database and did not try to
reconstruct the authors' own engine, so I record these as "not reproduced with this release" rather
than as refutations. (KnotInfo's `three_genus`/Alexander rows are complete for all 12,966 rows, so
the gap is not a missing-value artefact on this side.)

---

## What I could not reach, and why

* **Coloured Jones at colours 3 and 4** (B106's "colour 3 identical", "colour 4 differs"). KnotInfo
  stores only the ordinary Jones polynomial (colour 2). No query can settle these.
* **The ten two-bridge knots of B94.** They are not named in the Atlas, in
  results/corpus/, or in any script in the tree; and the quantity tested (non-unitness of a twisted
  Reidemeister/Fox polynomial for a permutation representation) has no KnotInfo column.
* **Kashaev invariants, growth constants and the period-16 claim of B174** — no column.
* **Riley-polynomial constant term, adjoint torsion, SU(2) arc geometry, gap sizes** (B10, B49, B50,
  B52, B53) — no column.
* **Trace fields** (B11) — no column in KnotInfo or LinkInfo.
* **The "citation not verified" flags** (B7: Levine 1969, Tristram 1969) are bibliographic, not
  database questions; the mathematical content they support is consistent with the data as checked
  above. (The same card's Gilmer–Livingston 2016 reference is not flagged.)

## Data cautions worth recording

* KnotInfo lists **one mirror of each pair**, so every claim about a mirror image has to be
  transported by an explicit rule (σ_ω→−σ_ω, v→1/v, t→1/t, Δ unchanged). Several of the tree's
  pair statements are true only after that transport, and the tree says so ("the declared mirror
  convention").
* KnotInfo has **no composite knots**; the square knot of B7 is not a row, and its two properties
  were established from the 3_1 row plus the connect-sum/mirror theorems, not by lookup.
* In this release the rows named 10_161 and 10_162 are **different knots** (volumes 5.6387729488 vs
  10.6933605467, different HOMFLY), so the tree's remark that "the Perko pair 10_161/10_162 is one
  knot" cannot be matched to those two rows here; I did not chase KnotInfo's numbering for it.
* `three_genus` can be strictly larger than deg Δ / 2 (244 rows, e.g. 11n_34 with Δ=1 and genus 3);
  I used deg Δ and `three_genus` interchangeably only for the torus knots, where all eight agree.

## Exact commands (all from the project root, release 2026.11.2)

```
python3 .skill/knotinfo-query/scripts/knotinfo.py version
python3 .skill/knotinfo-query/scripts/knotinfo.py columns
python3 .skill/knotinfo-query/scripts/knotinfo.py stats crossing_number
python3 .skill/knotinfo-query/scripts/knotinfo.py stats determinant
python3 .skill/knotinfo-query/scripts/knotinfo.py find determinant=3 --columns name,signature,three_genus --all
python3 .skill/knotinfo-query/scripts/knotinfo.py show 3_1 alexander_polynomial seifert_matrix signature signature_function two_bridge_notation
python3 .skill/knotinfo-query/scripts/knotinfo.py show 4_1 signature symmetry_type signature_function seifert_matrix volume
python3 .skill/knotinfo-query/scripts/knotinfo.py show 8_19 crossing_number signature determinant volume alexander_polynomial jones_polynomial homfly_polynomial symmetry_type geometric_type bridge_index braid_notation
python3 .skill/knotinfo-query/scripts/knotinfo.py show 11a_196 crossing_number signature volume alexander_polynomial jones_polynomial homfly_polynomial
python3 .skill/knotinfo-query/scripts/knotinfo.py show 11a_216 ... / 11n_4 ... / 11n_21 ... / 13a_3542 ... / 13a_4018 ...
python3 .skill/knotinfo-query/scripts/knotinfo.py show "L5a1{1}"            # LinkInfo, Whitehead link
```
Global counts over the whole table were computed by [audit_knot.py](audit_knot.py), which reads the
same wheel through the skill script's `table()` function.
