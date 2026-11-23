# Edit 5 — the saturation sentence gets its scope

**Where:** *The Weight Between and the Exit Line* v4, abstract, and Proposition 3.9.

**Current:** "Two preparations with the same census, offset, cross weight and coupling saturate this
bound in opposite directions."

**Replace with:**

> Two preparations with the same census, offset, cross weight and coupling saturate this bound in
> opposite directions. (The Hamiltonian is part of the preparation: with it free, the same four data
> give saturation ratios from 0 to 1.)

**Why.** Proposition 3.9 is an existence statement and it is correct: the exhibit was re-verified
independently (`τ± = ∓2 artanh(sin 2ωt)`, `τ̇²/(4gS) = 1` to `1e-16` at three times, `ω = 0.7`). But
the hunt for the converse was run and the universal reading died on its own kill line: at
`|h| = ω` fixed and only the phase of `H`'s off-diagonal block moving, the four data stay constant to
`1e-16` while `R = τ̇²/(4gS) = sin²φ` runs over `[0,1]`, and the paper's `H = ±ωσ_x` are the two aligned
phases, where `R = 1` with `τ̇` of opposite sign. In `n = 4`, `|A| = 2` there is an explicit pair with all four data equal to
machine zero and `R = 1` against `R = 0`. The reason is one line of Hilbert-space geometry:
`R = cos²∠(Ċ, [C,[C,F]])`, so it is a function of the *direction* of the velocity, and `g` fixes only
its length.

The earlier wording ("an example, not a consequence of the data") was too flat and has been replaced:
at **fixed** Hamiltonian the two-level data *do* determine `R`, so "not a consequence of the data" is
false as it stands. What is true, and what the referee will want, is that the data force nothing once
the Hamiltonian is free.

**Optional addition to Proposition 3.9** (a characterisation the paper does not currently state; it
makes the exhibit inevitable rather than curated, and it is three lines of Bloch algebra). After
"`τ±(t) = ∓2 artanh(sin 2ωt)`", add:

> For a two-level system read through `z` with `H = ωσ_x`, the ratio is exactly
> `R = s_y²/((1−s_z²)(s_y²+s_z²))` in the Bloch vector `s`, so the bound is saturated precisely when
> `ν = ½` or `⟨σ_x⟩ = 0`.

Both statements were checked numerically over the whole Bloch sphere (closed form to `9.6e-14` over
160,801 points; `R` constant on every fibre of the data map) and the structural identity was checked
on 1,559 random instances to `2.3e-12`. Reproduce with `python3 results/scripts/sat_converse.py`;
the run is `results/scripts/sat_converse.out`. The analysis is `results/saturation_hunt.md`,
"The hunt, run".
