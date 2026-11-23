# The saturation pair: what checks out, and what is still worth hunting

The claim, from the abstract of *The Weight Between and the Exit Line* v4:

> Two preparations with the same census, offset, cross weight and coupling saturate this bound in
> opposite directions.

## First: the exhibited pair is exact, and I verified it

The construction (p. 249–258) is `ρ± = ½(I ± σ_y)` read through the first basis vector, with
`H = ωσ_x`. At `t = 0` both have `ν = ½`, `τ = 0`, `X = ν(1−ν) = ¼`, `g = ω²`. The Bloch vector
rotates in the `y–z` plane, so `ν±(t) = ½(1 ± sin 2ωt)` and

$$\tau_\pm(t) = \mp 2\,\mathrm{artanh}(\sin 2\omega t),\qquad
S = \frac{4}{1-s^2},\qquad \dot\tau_\pm^2 = \frac{16\omega^2\cos^2 2\omega t}{(1-s^2)^2} = 4gS .$$

Checked independently here at `ω = 0.7`, `t = 0.1, 0.3, 0.6`: the closed form matches to `1e-9`,
and `τ̇²/(4gS) = 1` to `1e-10` for both signs, with `τ̇` of opposite sign throughout. The paper's
`[T][V]` is correct, including the exclusion of `sin 2ωt = ±1` where `S` diverges.

**So there is nothing to refute in the exhibit.** A hunt aimed at it would be wasted effort, and
that is worth saying before designing one.

## What is actually worth hunting: the converse

The paper claims an *existence*: here is a pair. It does not claim the four data force saturation.
That converse is the interesting statement, and it is where a counterexample would bite:

> **(C)** If two preparations share census, offset, cross weight and coupling, then their saturation
> ratios agree — or both are 1.

`(C)` is strictly stronger than the paper and would make the pair canonical rather than curated.

**Why `(C)` might be true in the paper's own model.** For one qubit read through `z` with
`H = ωσ_x`, the data determine the state: `ν = ½` forces `⟨σ_z⟩ = 0`, `g = ω²(1−⟨σ_x⟩²) = ω²`
forces `⟨σ_x⟩ = 0`, so the Bloch vector is `(0, ±1, 0)` — exactly the pair. In that model `(C)`
holds *for the stronger reason that there are only two states with the data at all*.

**Why `(C)` should fail in general.** In dimension `n > 2` the four data are four scalars against
`n² − 1` state parameters plus the Hamiltonian's off-diagonal block. The saturation condition is the
matrix equation `Ṗ = λ[P,[P,F]]`; four scalars cannot pin a matrix.

## The hunt, concretely

* **Space.** Four-mode free-fermion (Gaussian) states, region `A` of two modes, so `C_A` is `2×2`
  and `P` is a rank-`k` projector; `E` the isometry onto `A`.
* **The four data.** Census `= spec(X_A)` up to the `ν ↔ 1−ν` symmetry; offset `τ = Σ log((1−ν)/ν)`;
  cross weight `Tr X_A`; coupling `g = ‖P H (1−P)‖²_F`. (Note the redundancy: for a pure Gaussian
  state the first three are functions of the spectrum alone, so the real content is the spectrum
  plus `g`.)
* **What varies.** The orientation of the region's basis relative to the Hamiltonian, and the
  Hamiltonian's diagonal blocks — all invisible to the four data but visible to `Ṗ`.
* **The observable.** `R = τ̇²/(4gS)` for the flow `Ṗ = −i[H,P]`.
* **Failure modes, in order of what they would mean.**
  1. Two states with identical data and `R₁ = 1`, `R₂ < 1` → `(C)` false, saturation is a property
     of the pair, not of the data. **This is the expected outcome** and would sharpen the paper's
     sentence to an existence claim explicitly.
  2. Two states with identical data, `R₁ = 1`, `R₂ = 1`, but `τ̇` of the *same* sign → "opposite
     directions" is a feature of the exhibit, not of the data.
  3. No pair at all can be matched beyond the qubit case → the exhibit does not generalise, and the
     abstract sentence should be scoped to two-level preparations.
* **A first experiment, run — and it kills the naive method.** Random collision search is hopeless:
  in `C⁴` with a two-mode region and rank-2 `P`, 59,558 admissible samples produced **59,557 distinct
  six-dimensional data vectors** at `10⁻²` resolution, and the single accidental collision had an `R`
  spread of `0.0027` on data agreeing only to `10⁻²`. Matching six continuous data is a
  codimension-six condition; it has to be **constructed**, not searched. (`R` itself spans the whole
  range `[0, 0.91]` over those samples, so there is plenty of room to move.)

* **The constructive lever.** For a fixed `P`, `[H,P] = HP − PH` depends only on the *off-diagonal*
  block `B = P H (1−P)`; the diagonal blocks `H_PP` and `H_QQ` cancel. So `g = ‖B‖²_F` and `Ṗ` see
  `B` and nothing else. The four data are functions of `(C, ‖B‖)`; but `R` is a function of the
  *pair* `(C, B)` — `‖B‖` fixes `g` without fixing `B`'s shape, and `C = E†PE` fixes the census
  without fixing `P`. That mismatch is where a counterexample lives, and it should be built by hand:
  hold `C` exactly fixed by construction, hold `‖B‖_F` fixed, and vary the shape of `B` (e.g. a
  rank-one coupling versus an evenly spread one) or the complement part of `P`.

* **Cheapest first experiment (constructive).** Fix the spectrum `ν = (0.5, 0.5)` on a two-mode region and sweep the
  relative phase `φ` of the coupling block over `[0, 2π)`; plot `R(φ)`. If `R` is constant in `φ`,
  `(C)` survives its first test and the hunt moves to the diagonal blocks; if it is not constant,
  case 1 is established and the paper's sentence needs one word — "a pair" rather than "two
  preparations".
* **Kill line, written now.** If `R` varies by more than `1e-6` across `φ` at fixed data, the
  universal reading of `(C)` is dead and the report says so.

## Recommendation

Leave the paper's sentence alone until the experiment above is run — it is an existence claim and it
is true. But add one clause to make the scope explicit: "…in opposite directions (an example, not a
consequence of the data)". That costs nothing and pre-empts the obvious referee question.
