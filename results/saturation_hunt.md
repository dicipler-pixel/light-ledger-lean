# The saturation pair: what checks out, and what the four data do not force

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

## The hunt, run — 23 Nov

The kill line was written before the run: *if `R` varies by more than `1e-6` across `φ` at fixed
data, the universal reading of `(C)` is dead*. **It varies by 1.000.** The universal reading is dead,
and the reason is structural, not numerical.

### The structural identity

For any region, any pure Slater state `C` and any Hamiltonian, with `T = [C,[C,F]]` as in Thm 3.8:

$$\dot\tau = \mathrm{Tr}[F\dot C] = \langle \dot C, T\rangle_F,\qquad
\|\dot C\|_F^2 = 2g,\qquad \|T\|_F^2 = 2S,$$

hence

$$R \;=\; \frac{\dot\tau^2}{4gS}
\;=\; \frac{\langle \dot C, T\rangle_F^2}{\|\dot C\|_F^2\,\|T\|_F^2}
\;=\; \cos^2\angle(\dot C,\,T).$$

`R` is the squared cosine of the angle between the velocity and the projected gradient of the offset.
Checked on 1,559 random instances (`n = 3…7`, random rank, random region isometry): the four
identities hold to `2.3e-12` relative or better
([`scripts/sat_converse.out`](scripts/sat_converse.out), section 5).

**This is the corpus's own formula, generalised.** WPMK prints, for a rank-one `P` in `ℂ²`,
`4gS − τ̇² = 4(Im b̄ḃ)²/(c(1−c))²` with `P = [[c,b],[b̄,1−c]]`. That is exactly the Gram determinant
above, in the case where the off-diagonal space has one complex dimension: checked to `4.8e-13` on
50 random rank-one states and Hamiltonians, and to `9.3e-8` against a finite-difference `τ̇`. So the
corpus's gap formula is right, it is the `2×2` instance of `‖Ṗ‖²‖T‖² − ⟨Ṗ,T⟩²`, and the general
statement is available for free.

The consequence for `(C)`: the four data fix the *spectrum* of `A_C` — the census gives `{ν(1−ν)}`,
the offset `τ = Σ log((1−ν)/ν)` breaks the `ν ↔ 1−ν` pairing, and `Tr X_A` is then redundant — and
they fix `‖Ċ‖_F = √(2g)`, but **not the direction of `Ċ`**, which is what a cosine needs. Whenever
the Hermitian off-diagonal space has real dimension `≥ 2`, taking `Ċ` parallel to `T` gives `R = 1`
and taking it orthogonal at the same norm gives `R = 0`. Nothing in the four data sees the difference.

### Where it fails, in the paper's own model

**Qubit, Hamiltonian free.** `n = 2`, region `e₁`, `C = ½(I+σ_y)`: `ν = ½`, `τ = 0`,
`Tr X_A = ¼`, `S = 4`. The off-diagonal block of `H` is the single complex number
`h = ⟨ψ|H|ψ⊥⟩`, and `g = |h|²`, so only `|h|` is a datum. Sweeping `arg h` at `|h| = ω = 0.7`:

| `φ` | `g` | `τ` | `Tr X_A` | `spec X_A` | `τ̇` | `R` |
|---|---|---|---|---|---|---|
| 0 | 0.49 | 4e-16 | 0.25 | 0.25 | 0.000 | **0.000000** |
| π/4 | 0.49 | 4e-16 | 0.25 | 0.25 | 1.400 | 0.250000 |
| π/2 | 0.49 | 4e-16 | 0.25 | 0.25 | 2.800 | **1.000000** |
| 3π/4 | 0.49 | 4e-16 | 0.25 | 0.25 | 2.425 | 0.750000 |
| π | 0.49 | 4e-16 | 0.25 | 0.25 | 0.000 | 0.000000 |
| 3π/2 | 0.49 | 4e-16 | 0.25 | 0.25 | −2.800 | **1.000000** |

`R = sin²φ` to `2.2e-16`; all four data constant to `1.1e-16`; `R` covers `[0,1]`. The two aligned
phases are `φ = π/2, 3π/2`, that is `H = ±ωσ_x`: at the first of them the state `ρ₊` has `R = 1` and
`τ̇ = +2.8`, at the second the same state has `R = 1` and `τ̇ = −2.8`. Those are the paper's two
directions, obtained here by flipping the sign of `H` instead of the sign of the state, which is the
same flow backwards. **Every other phase has the same census, offset, cross weight and coupling and
does not saturate**; at `φ = 0` the offset is stationary to first order (`R = 0`) while the state
moves at the same `g`.

So the sentence is exact in what it asserts — the pair does saturate, in opposite directions, with
equal data — and wrong only in what it invites: that circle of Hamiltonians is invisible to the four
data, and off the aligned phase the ratio falls wherever you like.

**`n = 4`, `|A| = 2`.** A pair with `A_C = ½·I₂`, `S = 8`, `g = 8` for both, all four data equal to
machine zero, and `R = 1` versus `R = 0`:

| case | `g` | `τ` | `spec X_A` | `Tr X_A` | `τ̇` | `R` |
|---|---|---|---|---|---|---|
| `H₁` aligned | 8.0000000000 | 8.9e-16 | `(0.25, 0.25)` | 0.5 | 16.0 | **1.0000000000** |
| `H₂` orthogonal | 8.0000000000 | 8.9e-16 | `(0.25, 0.25)` | 0.5 | 0.0 | **0.0000000000** |

`|ΔR| = 1` against a kill line of `1e-6`; and `|cos∠(Ċ,T)| = 1.000000000000000` for `H₁`, which is
the equality case of Thm 3.8 to fifteen digits.

### The reading under which `(C)` survives, and why that matters

Hold the Hamiltonian fixed and let only the state vary. In the qubit with `H = ωσ_x` and Bloch
vector `s` (region = `z` mode, so `ν = (1+s_z)/2` and `g = ω²(s_y²+s_z²)`):

$$R=\frac{s_y^2}{(1-s_z^2)(s_y^2+s_z^2)},
\qquad
1-R=\frac{s_x^2\,s_z^2}{(1-s_z^2)(s_y^2+s_z^2)},$$

so the data determine `R` — the free sign of `s_y` is the only ambiguity and it cancels — and

$$R = 1 \iff \langle\sigma_x\rangle = 0 \ \text{ or }\ \nu = \tfrac12 .$$

Checked over 160,801 points of the Bloch sphere: closed form to `9.6e-14`, and `R` constant on every
fibre of the data map (201 fibres, spread `0.0`). So at fixed `H` the sentence is not merely an
example: the data do force it there, and the exhibit sits at `ν = ½`, one of the two saturating loci
(the other is maximal coupling, `⟨σ_x⟩ = 0`).

That is the sharpest form of the finding. Saturation is not a property of the four data at all; it is
the alignment condition `Ċ ∝ [C,[C,F]]`. In the two-level model at fixed `H` that condition reduces
to `ν = ½` or maximal coupling. The exhibit is the point where the data and the geometry are both
symmetric, which is why it looks canonical.

### Verdict

* As printed, Prop 3.9 and the abstract sentence are **true**: that pair does saturate, in opposite
  directions, at equal data. Nothing to withdraw, nothing false found.
* The universal reading — *the four data force saturation* — is **false**, by a margin of `1.0` at
  data agreement of `1e-16`, and false already in the smallest model the paper uses.
* So the scope clause belongs, worded to name the Hamiltonian rather than the data:
  *"…in opposite directions (the Hamiltonian is part of the preparation: with it free, the same four
  data give saturation ratios from 0 to 1)."* One clause, testable, pre-empts the referee.
* Prop 3.9 **gains a characterisation it does not have**: in the two-level model at fixed `H`,
  `R = s_y²/((1−s_z²)(s_y²+s_z²))`, so the bound is saturated exactly when `ν = ½` or
  `⟨σ_x⟩ = 0`. That is a theorem worth printing and it costs three lines (`edits/05`).

Still open: the same failure at *fixed* `H` for `n ≥ 4`. The parameter count says it must happen
(8 real dimensions of rank-2 states in `n = 4` against 3 effective data), and an explicit pair is
being constructed; it is not claimed here.

Reproduce everything above with `python3 results/scripts/sat_converse.py` (numpy + scipy only); the
run recorded here is [`scripts/sat_converse.out`](scripts/sat_converse.out).
