# d6 — Mathlib as the database: formalisation-coverage audit of the Atlas

Skill declared: `math-databases`, pointed at a database of *checked statements* rather than of
numbers: Mathlib. A card is settled here when Mathlib contains a declaration whose type implies
the card's claim, or when a claim can be compiled against Mathlib; "not found" is a statement
about this release, not a refutation.

## Instrument (recorded, not inferred)

* `lean --version` → `Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7…, Release)`.
  The repository's `lean-toolchain` says `leanprover/lean4:v4.33.0`; the installed binary and the
  installed Mathlib are 4.35.0, so the repo's pin is behind the library used here.
* Mathlib checkout `/opt/mathlib`, detached HEAD `56a005855ea17e0b0958f73ec801ae140b0a1679`
  (`.git/HEAD`); imported via the session `LEAN_PATH`.
* Query protocol: `rg -il -F "<term>" /opt/mathlib/Mathlib --glob '*.lean'`, then `#check`/`#print`
  in a file compiled by `lean <file>` (exit 0 = the declaration exists with the quoted type, or the
  proof compiles). Counts below are file counts from that exact command.
* Artefact inspected: `results/atlas_bridges.md` (211 cards) and `results/atlas_bridges.json`.
  **The JSON holds only 207 of them** — B208–B211 are in the markdown and in
  `results/atlas/operator_first_atlas_continuous_v5.html` (grep hits present) but absent from the
  parse. Any audit driven off the JSON silently skips four cards.

## 1. Verified — Mathlib contains the statement

| card · line | claim | query → Mathlib answer | verdict |
|---|---|---|---|
| B2 · 16 | `HHᵀ − HᵀH = −2[S,K]` for `H = S+K`, `Sᵀ=S`, `Kᵀ=−K`, and the commutator vanishes iff `H` is normal | no single declaration; compiled here over `Matrix n n ℝ` (`b2.lean`: `b2_identity`, `b2_normal_iff`) | **verified** (proved) |
| B48 · 384 | `det M = det D · det(A − BD⁻¹C)` | `Matrix.det_fromBlocks₂₂ : … [Invertible D] → (fromBlocks A B C D).det = D.det * (A - B * ⅟D * C).det` (Mathlib/LinearAlgebra/Matrix/SchurComplement.lean:383) | **verified with hypothesis** |
| B51 · 408 | `at⁴+bt³+ct²+bt+a ↦ au²+bu+(c−2a)`, `u = t+1/t` | no declaration; compiled here (`b51_reciprocal`: `… = t^2 * (a*(t+1/t)^2 + b*(t+1/t) + (c-2*a))`, `t ≠ 0`) | **verified** (algebraic half) |
| B66 · 528 | `det G = (det X)²` | `Matrix.gram_eq_conjTranspose_mul` (`gram 𝕜 v = mᴴ * m`) + `det_mul` + `det_conjTranspose : Mᴴ.det = star M.det`; compiled (`b66_91.lean`) | **verified** |
| B92 · 736 | `det R = 1` for a rotation | `Oriented.det_rotation (θ : Real.Angle) : LinearMap.det (o.rotation θ).toLinearMap = 1`; `Complex.det_rotation (a : Circle) : … = 1` | **verified** for rotations |
| B206 · 1648 | `D^{1/k} ≤ F ≤ ρ`, `D = Πc_a`, `F = ((1/k)Σ√c_a)²`, `ρ = (1/k)Σc_a` | `Finset.geom_mean_le_arith_mean_weighted (w z : ι → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (hw' : ∑ i ∈ s, w i = 1) (hz : …) : ∏ i ∈ s, z i ^ w i ≤ ∑ i ∈ s, w i * z i` (MeanInequalities.lean:129) gives `D^{1/(2k)} ≤ √F`; `F ≤ ρ` is Cauchy–Schwarz | **verified** (both named inequalities are in Mathlib) |
| B1 · 8 | `4 det g ≥ |Ω|²` | `Matrix.PosSemidef.det_nonneg : A.PosSemidef → 0 ≤ A.det` with `Matrix.det_fin_two`; the card's inequality is exactly `det Q ≥ 0` written out (`det Q = det g − (Ω/2)²`) | **verified** as a consequence |
| B6 · 48 | `S = Σ_k H(ν_k)` | `Real.binEntropy (p : ℝ) : ℝ := p * log p⁻¹ + (1 - p) * log (1 - p)⁻¹`; `binEntropy_nonneg (hp₀ : 0 ≤ p) (hp₁ : p ≤ 1) : 0 ≤ binEntropy p` | ingredient **verified**; the free-fermion entropy formula itself absent |

## 2. Refuted — Mathlib is not even needed to see it, but here is a checked counterexample

| card · line | claim | counterexample | verdict |
|---|---|---|---|
| B91 · 728 | `Q ⪰ 0 ⟺ g₁₁ ≥ 0 and 4 det g ≥ |Ω|²` | Take `g = diag(0,−1)`, `Ω = 0`, so `Q = g`. Then `g₁₁ = 0 ≥ 0` and `4 det g = 0 ≥ |Ω|² = 0` both hold, but `Q = diag(0,−1)` is not positive semidefinite (vector `(0,1)` gives quadratic form `−1`). Compiled in `b66_91.lean`. | **refuted as stated** |

Exact correction: for a `2×2` Hermitian `Q = g − (i/2)Ω`,
`Q ⪰ 0 ⟺ g₁₁ ≥ 0 ∧ g₂₂ ≥ 0 ∧ 4 det g ≥ |Ω|²`. The card's two-condition form is valid only on
`g₁₁ > 0` (equivalently, inside `det g > 0`): the missing case is the degenerate one where the
criterion fails. Since B91's own EQSUB puts the wall `4 det g = |Ω|²` "strictly inside `{det g > 0}`",
the intended scope is the positive-definite interior, where the card is right; the biconditional as
printed over all `g` is false.

## 3. Not in this database's scope — the search, and what it returned

| card · line | claim | query → result | verdict |
|---|---|---|---|
| B7 · 56 | knot signature can step only at unit-circle roots of the Alexander polynomial; square knot has a double root and zero signature | `-F "Alexander polynomial"` → 0 files; `-F "Tristram"` → 0; `-F "Seifert"` → 0; `-F "Reidemeister"` → 1 (a comment in `Algebra/Quandle.lean`) | **out of scope** |
| B10 · 80, B50 · 400, B53 · 424, B157 · 1256, B163 · 1304, B174 · 1392 | knot invariants `Δ_K`, `τ`, `ρ(S_K,χ)`, `⟨K⟩_N`, reciprocity `⟨K⟩_N(q⁻¹) = conj ⟨K⟩_N(q)` | `-F "HOMFLY"` → 0; `-F "Jones polynomial"` → 0; `-F "Alexander polynomial"` → 0 | **out of scope** |
| B11 · 88 | `Vol(M) = Σ_j D(z_j)` (dilogarithm) | `-F "dilog"` → 1 file, and it is a comment (`Integrals/Log.lean:18`, "involves the dilogarithm"); no `Li₂` function | **out of scope** |
| B29 · 232 | `Tr e^{−tΔ} ∼ Σ a_k t^{(k−d)/2}` | `-F "heatKernel"` → 0 files | **out of scope** |
| B156 · 1248 | `ind(N) + ind(S) = 2 = χ(S²)` | `-F "EulerCharacteristic"` → 0 files; no index theorem | **out of scope** |
| B40 · 320, B41 · 328 | `λ/d = 13.96`, `α₀* = 3.8717`, `κ√δ → 1.853` | no statement to look up: numerical outputs of this tree's own models | **out of scope** (not a statement any database holds) |

Nuance worth recording: a naive keyword scan for "Signature" returns 154 Mathlib files, but none is
the Levine–Tristram knot signature (the knot-theory searches return 0). Mathlib carries the algebra
knot theory is built on — `Algebra/Quandle.lean` (racks, quandles, Fox `n`-colourings, described as
"an algebraic invariant of knot and link[s]") — but holds no knot, no knot table and no knot
invariant. That is the honest boundary for the whole L5 plate.

## 4. Census and scope

Keyword classification of the 207 JSON cards (hero + eq + say + closed + cross + why):
linear-algebra 120, physics 37, other 33, knot 14, analysis 3. Mathlib can decide the algebraic
core of a substantial minority and nothing at all of the knot or model-specific numerical content.
Of the 211 cards I examined the claims of all; 9 were settled by a declaration or a compiled proof,
1 was refuted, 7 groups were placed outside this database with the query recorded, and the rest
(name-, table- or model-specific statements) have no statement to match.

## 5. Not reached

* Cards whose objects are defined only in this tree (`L²` rigged Hilbert structures, the "opposite"
  energy, the Atlas's own `K_A`, `τ_A`): their definitions are not in Mathlib, so no declaration can
  be matched; I did not attempt to formalise the definitions.
* B191 · 1528 (`[H + cI,(H + cI)*] = [H,H*]`) is an elementary ring identity that I checked by hand
  and did not compile; it is provable from `add_mul`/`mul_add` and centrality of `c • 1`.
* B208–B211 were absent from the JSON; I read them in the markdown only. B210's `625/16 > 5009/200`
  is arithmetically true and compiled (`b208_211.lean`: `(625:ℚ)/16 > 5009/200`); B211 (`ν(1−ν)` hits
  every `λ ∈ ℂ`) is a surjectivity statement Mathlib could prove via the fundamental theorem of
  algebra, but I did not compile it.

## Files

* `b2.lean` — B2 identity and normality equivalence, B51 reduction, B48 instantiation and the
  `D = 0` witness. Compiles, exit 0.
* `b66_91.lean` — B66 Gram-determinant square, B91 refutation (both halves). Compiles, exit 0.
* `numeric_checks.txt` — exact/float cross-checks: B1/B32/B54 (2000 random PSD Gram matrices, 0
  violations), B85 (`max |lhs−rhs| = 1.4e−14`), B22 (corrected test, 500 trials, 1.1e−14),
  B206 (3000 trials, 0 violations), B51 quadratic case.
* `b208_211.lean` — B210's arithmetic (`625/16 > 5009/200`, as `ℚ` and as `ℝ`), the card the JSON
  drops. Compiles, exit 0.
* `cards.txt` — the 207-card extraction used for the census.
