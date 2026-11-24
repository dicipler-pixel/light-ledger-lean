# Edit 5 — OPTIONAL: the saturation sentence's scope

**This is not a repair.** The sentence is true as printed, and inside its own model — two levels,
fixed transverse Hamiltonian — the four data even force the saturation, so the exhibit is canonical
there rather than curated. Nothing below is a finding. What the clause buys is only that a reader
cannot hear a universal claim; whether that is worth a parenthesis in an abstract is the author's
call.

It is worth recording that **three drafts of this clause have now been wrong**, because that is what
over-polishing does: each draft chased a counterexample rather than the statement. Draft 1 said "an
example, not a consequence of the data" — false, the data do force it at fixed transverse `H`.
Draft 2 said "the Hamiltonian is part of the preparation" — also false, a fixed *oblique* `H` gives
`44/93` against `4/31` at identical data. Draft 3 restricted it to "transverse" — wrong again, because
a purely longitudinal `H` does fix the ratio (at zero). Draft 4 offered a two-level dichotomy — and it too was false: with
`H = σ_x+σ_z` at `ν = ¾`, `g = 1` the two fibre states both give `R = 2/3`, so an oblique `H` does not
fail everywhere, and at `n = 3` a transverse `H` at `ν = ¼` gives `R = (4g−‖χ‖²)/(3g)` for every state.
Draft 5, below, states the fibre condition instead of guessing at a classification. If the
sentence is left alone, nothing in the paper is wrong; the clause is only ever an invitation-proof.

**Current:** "Two preparations with the same census, offset, cross weight and coupling saturate this
bound in opposite directions."

**Replace with:**

> Two preparations with the same census, offset, cross weight and coupling saturate this bound in
> opposite directions (the bound is saturated exactly when the velocity aligns with `[C,[C,F]]`, and
> the four data fix that alignment only when the data-fibre carries a single value of the ratio —
> for instance `ν = ½`, maximal coupling, or a transverse Hamiltonian).

**Why.** Proposition 3.9 is an existence statement and it is correct: the exhibit was re-verified
independently (`τ± = ∓2 artanh(sin 2ωt)`, `τ̇²/(4gS) = 1` to `1e-16` at three times, `ω = 0.7`). What
the sentence invites, and does not say, is that the four data force the saturation. They do so in
**identified settings**, one of which happens to be the paper's:

* **Transverse fixed Hamiltonian, two levels — the data do force it.** With `H = qσ_x` and Bloch
  vector `s`, `R = s_y²/((1−s_z²)(s_y²+s_z²))` and `1−R = s_x²s_z²/((1−s_z²)(s_y²+s_z²))`, so `R = 1`
  iff `⟨σ_x⟩ = 0` or `ν = ½`. Checked over 160,801 points of the Bloch sphere to `9.6e-14`, and `R`
  constant on every fibre of the data map.
* **Fixed Hamiltonian with an oblique component — it fails, exactly.** `H = σ_x + σ_z` with
  `s₁ = (−¼, √11/4, ½)` and `s₂ = (−¾, √3/4, ½)` gives `ν = ¾`, `τ = −log 3`, `Tr X_A = 3/16`,
  `g = 31/16` for both, and `R₁ = 44/93` against `R₂ = 4/31` — a gap of `0.344`, with no rounding
  anywhere in the construction.
* **Hamiltonian free — it fails by the whole range.** At fixed state and fixed `g`, the phase of the
  off-diagonal block sweeps `R = sin²φ ∈ [0,1]`; the paper's `H = ±ωσ_x` are the two aligned phases.
* **`n = 4` — it fails at fixed Hamiltonian too.** `R̄ = 176/651` against `16/217` at identical data.

So the earlier wording ("an example, not a consequence of the data") was wrong in one direction, and
"the Hamiltonian is part of the preparation" was wrong in the other: the second is false at fixed
oblique `H`, the first is false at transverse `H`. The clause above is the one that stayed true
under every test.

**Optional addition to Proposition 3.9** — the characterisation, which the paper does not currently
state and which makes the exhibit inevitable rather than curated. After "`τ±(t) = ∓2 artanh(sin 2ωt)`",
add:

> For a two-level system read through `z` with a general fixed `H = v·σ` the ratio is
> `R = (v_x s_y − v_y s_x)²/(g(1−s_z²))` with `g = |v|² − (v·s)²`; for transverse `v` this is
> `R = s_y²/((1−s_z²)(s_y²+s_z²))`, so the bound is saturated precisely when `ν = ½` or
> `⟨σ_x⟩ = 0`, and an oblique component is what lets two states with the same data disagree.

Every number above is in `results/scripts/sat_converse.py` (numpy + scipy, self-contained); the
analysis is `results/saturation_hunt.md`, "The hunt, run". The fixed-`H` counterexample and the
general `H = v·σ` formula came out of this session's four-worker swarm and were re-derived
independently before being used here.
