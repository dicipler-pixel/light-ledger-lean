# Card-level findings against the Atlas — 211 cards, 30 Nov 2026

Verdicts produced by the database and library audits of swarms `smx3m35vq` and `smx3m6grc`, each re-checked
here at the source where it is checkable. This is a register, not a rewrite: no card has been edited.

## REFUTED

**B91** — "`Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²`" (`atlas_bridges.md` ~line 728). **False as an equivalence.**
Counterexample verified here: `g = diag(0, −1)`, `Ω = 0` gives `g₁₁ = 0 ≥ 0` and `4 det g = 0 ≥ 0 = |Ω|²`, both
right-hand conditions true, while `Q = g` has eigenvalue `−1`. Both right-hand conditions hold and `Q` is not
PSD. Correction: `Q ⪰ 0 ⟺ g₁₁ ≥ 0 ∧ g₂₂ ≥ 0 ∧ 4 det g ≥ |Ω|²`; the printed form is valid only under `g₁₁ > 0`
(where the Schur complement carries `g₂₂`). Found by swarm `smx3m35vq` m2 against Mathlib and verified here.

**B53** — cites Garoufalidis–Le, *Geom. Topol.* **9** (2005) pages **1253–1295**. Crossref for
`10.2140/gt.2005.9.1253` gives pages **1253–1293** (volume 9, Geometry and Topology, "The colored Jones function
is q-holonomic"). Two pages wrong. Verified here.

## VERIFIED, with a defect noted

**B48** — the identity is `Matrix.det_fromBlocks₂₂`, but the card omits the hypothesis `[Invertible D]`. With
`D = 0` and blocks `(1,1;1,0)` the determinant is `−1` while the printed formula is undefined there. A missing
hypothesis, not a wrong formula.

**B66** — `det G = (det X)²` via `gram_eq_conjTranspose_mul`. **B206** — `D^{1/k} ≤ F ≤ ρ` via
`geom_mean_le_arith_mean_weighted` + Cauchy–Schwarz. **B92** — `det_rotation`. **B6** — `Real.binEntropy`.
**B1** — `PosSemidef.det_nonneg`. **B2**, **B51** compiled in the audit.

**B7** — the Atlas's only "citation not verified" **resolves**: *Zbl 0191.54703* = Tristram, A. G., "Some
cobordism invariants for links", *Proc. Camb. Philos. Soc.* **66**, 251–264 (1969). Checked directly through
zbMATH here. The record identity is now sourced rather than guessed; note that a zbMATH record with no review is
a bibliographic identity, **not** a mathematical check.

**B157** — verified only for amphichirality and `σ = 0` (KnotInfo release `2026.11.2`).
**B10** — verified and strengthened: `4_1` and `13n_2622` share determinant, Alexander polynomial and signature
while being distinct knots, so the card's "the determinant alone does not identify a knot" holds with more to
spare than it claims.

## OUT OF SCOPE, with the failing query recorded

* Mathlib: knot invariants (Alexander, Tristram, Seifert, HOMFLY, Jones — **0 hits**; Mathlib has quandles and no
  knot theory), dilogarithm/volume, heat-kernel asymptotics, index theory, and the model constants `13.96`,
  `3.8717`.
* polyDB: no matroid collection reaches the 16-element rank-4 binary object (`Matroids.Small` caps at 12,
  `Matroids.SelfDual` at 10) **and** the matroid invariant cannot see the property anyway — two explicit
  automorphisms move the rank metric (`9 → 10`) and the `GL₂(𝔽₂)`-union pair. No polytope collection contains a
  moment body of the relevant kind.
* π-Base: no curvature property exists, so the `CAT(0)` claims are out of scope rather than unverified.
* KnotInfo: no names for torus or composite knots — `T(3,4)` must be looked up as `8_19`.

## Structural defects in the record

* `results/atlas_bridges.md` has **211** B-id headings (unique, max B211); `results/atlas_bridges.json` has
  **207** entries, so **B208–B211 are missing from the parsed copy**. Two independent witnesses.
* The v6 HTML has **212** cards — a count this audit did not previously have.
* **52** cards cite a source version absent from `results/corpus/`; **8** name a source without identifying it;
  **6** contradict their own status field. (Counted by swarm `smx3m35vq` m4; not re-counted here.)

## One hypothesis sharpened

`results/formal/SingerFibre.lean` assumes every nonzero kernel difference has exactly **one** representation.
Swarm `smx3m6grc` m3 proved the sharper fact `Σ_y f_y² = |D| + Σ_{h ∈ K∖{0}} |R_h|`, so only the **summed**
count `|K| − 1` is needed — errors may cancel across `h`. Countermodels: a `Z₁₀` example with counts `2,0,0,2`
satisfies the conclusion while the pointwise hypothesis fails. That is a real weakening of a formalised
hypothesis; the file itself still compiles as shipped (re-elaborated, Lean 4.35.0, exit 0, expected axioms).

## Knot plate, second pass (swarm `smx3m35vq` m6) — and one discrepancy to investigate

Verified against KnotInfo `2026.11.2` (12,966 rows = 12,965 prime knots + unknot; no composite knots anywhere):

* **B10** — `find determinant=3` returns **64 of 12,966** rows ✅ checked here. The card's "the determinant does
  not identify a knot" holds with room to spare.
* **B107** — **better than an inference**: KnotInfo's own `geometric_type` field for `8_19` reads
  `torus knot T(3,4)` ✅ checked here. The card is verified by a database *field*, not by matching three
  invariants.
* **B51** — `Δ(t) = Δ(1/t)` verified in **all 12,966 rows**, with the root correspondence under `u = t + 1/t`
  (unit-circle roots ↔ real roots). Stronger than the single-knot check in Part 1.
* **B7** — the square knot done properly: `Δ = (1−t+t²)²` with double roots at `e^{±iπ/3}`, and `σ_w ≡ 0`
  computed from the Seifert matrices of `3_1` and its mirror at 71 phases.
* **B163** — all eight torus knots satisfy `(p−1)(q−1)/2 = genus = |σ|/2 = #root pairs`.

**DEFECT CANDIDATE, not yet a refutation.** The corpus's 13-crossing counts do not reproduce from the tables:
the corpus says `2,525 / 84` and `3,085 / 1,960`; the recount gives `2,384 / 26` and `2,918 / 1,793`. Everything
below 13 crossings reproduces exactly (5 of 5 blind pairs with Table 7 volumes, `354 / 253 / 101`, 11,283 thin
knots, 17,360 signature-function jumps) and the equal-volume count `1,125` matches. A count of this kind depends
on **which class is being counted and under what convention**, so this is recorded with both sets of figures and
flagged for a definition check: either the corpus is wrong at 13 crossings, which is a defect in a paper, or the
two readings use different statistics, which is a defect in the reading. It should not be smoothed over either
way.
