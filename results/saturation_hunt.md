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

For an **orthogonal** projector `C = C* = C²` (the paper's §3) and any Hermitian Hamiltonian, with
`T = [C,[C,F]]` as in Thm 3.8:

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

**Scope.** Every identity in this section uses `C = C*`. Off the orthogonal locus — §4's opened
chain, §5's biorthogonal projector — the identity fails, the printed bound fails with it, and what
replaces it is worked out in [`nonnormal_speed_limit.md`](nonnormal_speed_limit.md) (see also A1 in
`formal/FAILURES.md`, which is machine-checked). Nothing below should be read into that branch.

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

`R = sin²φ` to `2.2e-16`; all four data constant to `1.1e-16`; `R` covers `[0,1]`. **The phase origin
is not absolute**: for a region whose isometry `a` satisfies `a = (ψ + e^{iθ}ψ⊥)/√2` — the family that
keeps `ν = ½` — the exact law is `R(φ) = sin²(φ + θ)`, verified to `1e-15` over the family. So the
aligned phases are `θ`-dependent, and the statement `H = ±ωσ_x` is the `θ = 0` case (`E = e₁`). With
`E = (e₁+e₂)/√2`, whose relative phase is `−π/2`, the same state at the same `H = +ωσ_x` gives
`R = 0`. For `E = e₁` the two aligned phases are `φ = π/2, 3π/2`, that is `H = ±ωσ_x`: at the first
the state `ρ₊` has `R = 1` and `τ̇ = +2.8`, at the second `R = 1` and `τ̇ = −2.8`. Those are the paper's two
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

### Where `(C)` survives — two loci, not one

Hold the Hamiltonian fixed and let only the state vary. In the qubit with a **transverse** Hamiltonian
`H = qσ_x` (no component along the measurement axis) and a pure state with Bloch vector `s` (`|s| = 1`,
which is what makes `g = |v|² − (v·s)²` the right expression rather than `|v|²|s|² − (v·s)²`), the
region being the `z` mode so that `ν = (1+s_z)/2`:

$$R=\frac{g-q^2s_z^2}{g(1-s_z^2)}=\frac{s_y^2}{(1-s_z^2)(s_y^2+s_z^2)},
\qquad
1-R=\frac{s_x^2\,s_z^2}{(1-s_z^2)(s_y^2+s_z^2)},$$

so the data do determine `R` — the free sign of `s_y` is the only ambiguity and it cancels — and

$$R = 1 \iff \langle\sigma_x\rangle = 0 \ \text{ or }\ \nu = \tfrac12 .$$

Checked over 160,801 points of the Bloch sphere: closed form to `9.6e-14`, `R` constant on every fibre
of the data map (201 fibres, spread `0.0`). So in the paper's own setting — two-level, fixed transverse
Hamiltonian — the sentence is not merely an example: the data force it, and the exhibit sits at
`ν = ½`, one of the two saturating loci (the other is maximal coupling, `⟨σ_x⟩ = 0`).

**And a second locus I had missed: a purely longitudinal fixed `H`.** With `H = qσ_z` and any state
off the `z`-axis, `F = −(4/(1−s_z²))|e₁⟩⟨e₁|` commutes with `H`, so `τ̇ = 0` while `g = q²(1−s_z²)` is
positive: `R = 0` for every such state. The data determine `R` there too — trivially, as zero, but
they determine it, which is enough to falsify "only transverse".

**There is no dichotomy, and this is the fifth attempt at the sentence.** Two earlier drafts were
false in one direction and the third and fourth in the other; what follows is a list of what is true,
without an "if and only if".

For a two-level system the fibre of the four data at a state `s` with `H = v·σ` is the set of unit
`s′` with the same `s_z` and with `v·s′ = ±(v·s)` — the same `ν` and the same `g`. On that fibre

$$R(s')=\frac{(v_x s'_y-v_y s'_x)^2}{g\,(1-s_z^2)},$$

so `R` is constant across the fibre — the data determine it — in these cases, and *only* these:

* **`v_z = 0` (transverse).** Then the numerator does not see the sign that the second branch flips.
* **`ν = ½` (`s_z = 0`).** Then `R = (g − v_z²)/g` for every `H`, oblique or not.
* **`g = ‖v‖²` (maximal coupling).** The second branch is not admissible: `v·s′ = −v·s` cannot be met
  on the sphere at that `s_z`.
* **the second branch is inadmissible** for the given `(ν, g)` — an inequality on `(ν, g, v)`, not a
  condition on the direction of `v` alone. This is the case both of my last two drafts missed.

**The counterexample to the fourth draft.** With `v = (1,0,1)` (oblique) and `s_z = ½` (`ν = ¾`), at
`g = 1` the fibre is `s = (½, ±1/√2, ½)` — two states, same census `3/16`, same `τ = −log 3`, same
`Tr X_A = 3/16`, same `g = 1` — and **both give `R = 2/3`**, verified to machine precision. So an
oblique `H` does not fail everywhere; it fails only where the fibre really carries two values.

**And the `n ≥ 3` claim in the fourth draft is also too strong.** For `n = 3`, region `e₁`, and a
transverse `H = |e₁⟩⟨χ| + h.c.` at `ν = ¼`, one gets

$$R=\frac{4g-\|\chi\|^2}{3g}$$

for **every** state — verified to `1.6e-15` over 4,000 states with `ν = ¼` exactly. So the data do
determine `R` at `n ≥ 3` in that family.

**Do not read this as a dimension count, in either direction.** Two drafts of this note tried that and
both halves are false. At `n = 2` the fibre can be a finite set of four points and still carry two
values of `R` — the `σ_x+σ_z` pair below is exactly that, `R = 44/93` against `4/31` on four points. And
at `n ≥ 3` the fibre can be a one-parameter circle and still carry a single value: for
`H = [[0,1,0],[1,0,0],[0,0,0]]` at `ν = 1/10` the whole circle of states gives `R = 0`. Counting
parameters says nothing; the question is whether the fibre meets more than one level set of `R`.

**What the five failure axes below still establish** is exactly what they were built for: the four data
do **not** force saturation. They are five exact cases, each with equal data and different `R`. What
none of them shows — and what I wrongly claimed for two drafts — is that a given `H` direction
determines whether the data will fix `R`.

**Zero speed is a separate case, not a limit.** At `g = 0` the ratio is `0/0` and the angle is
undefined: `P = ½[[1,1],[1,1]]` with `H = I` gives `C = ½`, `T = diag(−2,2)`, `S = 4` and
`Ṗ = τ̇ = 0`, so the identities hold and `R` does not exist. There is no continuous extension either:
at that same `P`, `εσ_y` gives `R = 1` and `εσ_z` gives `R = 0` for every `ε ≠ 0`. Every statement in
this note is therefore for **`g > 0`, `0 < ν < 1`** (so that `S` is finite and `T` nondegenerate) and
**`H` Hermitian**; so is "`R = 1` iff `Ṗ = λT` for real `λ`".

**It does not survive a component along the measurement axis**, and the failure is again exact. With
`H = σ_x + σ_z` fixed, the two Bloch vectors

$$s_1=\left(-\tfrac14,\ \tfrac{\sqrt{11}}{4},\ \tfrac12\right),
\qquad
s_2=\left(-\tfrac34,\ \tfrac{\sqrt3}{4},\ \tfrac12\right)$$

have identical four data — `ν = ¾`, `τ = −log 3`, `Tr X_A = 3/16`, `g = 31/16`, to the last digit —
and

$$R_1=\tfrac{44}{93}=0.473118\ldots,\qquad R_2=\tfrac{4}{31}=0.129032\ldots,
\qquad |\dot\tau| = \tfrac{4\sqrt{11}}{3},\ \tfrac{4\sqrt3}{3}.$$

That is a proof, not a collision: both states are rational/surd points and every entry is closed-form.
The mechanism is one equation short. For a general fixed `H = v·σ` the ratio is

$$R=\frac{(v_xs_y-v_ys_x)^2}{g\,(1-s_z^2)},\qquad g=|v|^2-(v\cdot s)^2,$$

and the datum `g` does not fix the combination the numerator sees once `v` has a `z` component.
Verified against the matrix definition to `4e-14` on 2,000 random `(s,v)`.

The same failure at fixed `H` in `n = 4`: extend each state by a frozen `P₊` block and take
`H̄ = (σ_x+σ_z) ⊕ 0₂`. Then `C̄ = diag(¾, ½)`, `spec X̄_A = {3/16, 1/4}`, `τ̄ = −log 3`,
`Tr X̄_A = 7/16`, `ḡ = 31/16` for both states, and

$$\bar R_1=\tfrac{176}{651}=0.270353\ldots,\qquad \bar R_2=\tfrac{16}{217}=0.073733\ldots$$

So at two levels with a Hermitian fixed Hamiltonian the data determine the ratio in **two** settings —
transverse and purely longitudinal (the first section above). Everywhere else they do not: with the
Hamiltonian free, with an **oblique** fixed `H` such as `σ_x+σ_z` (the pair just computed), or at
`n ≥ 3` even for transverse `H`. Saturation is the alignment condition `Ċ ∝ [C,[C,F]]` throughout;
the two two-level loci are the only places where that condition is a function of the four data.

### Verdict

* As printed, Prop 3.9 and the abstract sentence are **true**: that pair does saturate, in opposite
  directions, at equal data. Nothing to withdraw, nothing false found.
* The universal reading — *the four data force saturation* — is **false**, on five independent axes,
  each an exact pair or family with equal four data and different `R`:
  1. **Hamiltonian free**: at fixed state and fixed `g = ω²`, sweeping the phase of `H`'s off-diagonal
     block gives `R = sin²φ ∈ [0,1]`, the four data constant to `1e-16`; margin `1.0`.
  2. **Hamiltonian fixed but oblique** (`σ_x+σ_z`, `v = (1,0,1)`): `R = 44/93` against `4/31` at data
     agreement of `0`; margin `0.344`.
  3. **Fixed `H` in `n = 4`**: `176/651` against `16/217`; margin `0.197`.
  4. **Fixed state, fixed `H`, varying only the region**: `E = e₁` gives `R = 1` and
     `E = (e₁+e₂)/√2` gives `R = 0`, with `ν = ½`, `τ = 0`, `Tr X_A = ¼`, `g = ω²` for both; margin `1.0`.
     This is the strongest of the five: it moves nothing but the cut.
  5. **`n = 3` with Hermitian *transverse* `H`**: `ν = 0.50007` and `0.50002`, `g = 0.62298` and `0.62292`,
     `R = 1` against `0`; margin `1.0`. Transversality is not enough above two levels.
* The scope clause therefore belongs, and it has to say what saturation actually is rather than which
  ingredient is missing: *"…in opposite directions (saturation is the alignment condition
  `Ċ ∝ [C,[C,F]]`; the four data fix it only in the transverse and purely longitudinal two-level
  cases)."*
* **All of the above is the orthogonal branch.** The non-normal branch gets its own statement, and
  the printed bound does not survive there; see `nonnormal_speed_limit.md`.
* Prop 3.9 **gains a characterisation it does not have**: with a transverse fixed `H`, `R =
  s_y²/((1−s_z²)(s_y²+s_z²))`, so the bound is saturated exactly when `ν = ½` or `⟨σ_x⟩ = 0`; and the
  general fixed-`H` formula above shows why that is as far as a two-level state can go. Three lines of
  Bloch algebra, worth printing (`edits/05`).

Closed since the first draft of this section: the fixed-`H` failure at `n ≥ 3` and the oblique
counterexample (`σ_x+σ_z`) are both exact now (the second draft of this file claimed fixed `H` always forces `R`,
which was true only for transverse `H` and is corrected here).

**A reproducibility failure, since fixed.** `scripts/sat_converse.py`'s generic finite-difference
section (1b) rebound the module-level `E` and `C`, so section 2 silently ran on a random region and the
recorded output showed `τ = −0.43`, `R(π/2) = 0.943` for a while. The loop is now scoped in a function
with assertions that `E` and `C` are untouched, and the recorded output again matches the table above.
The red team found it; the numbers in this file were right, the file that was supposed to reproduce
them was not.

Reproduce everything above with `python3 results/scripts/sat_converse.py` (numpy + scipy only); the
run recorded here is [`scripts/sat_converse.out`](scripts/sat_converse.out).
