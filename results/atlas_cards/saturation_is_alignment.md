# Draft card B209 — saturation is alignment, not a consequence of the data

- **route:** L4 → L4 (Census → Census), same form as B60 (L1 → L1)
- **grade:** theorem
- **hero:** The bound is tight exactly when the velocity lies along the projected gradient.
- **eq:** `R = ⟨Ṗ,T⟩²/(‖Ṗ‖²‖T‖²) = cos²∠(Ṗ,T)`
- **eqsub:** `two-level, transverse H: R = s_y²/((1−s_z²)(s_y²+s_z²)) · saturated ⟺ ν = ½ or ⟨σ_x⟩ = 0`
- **eqcap:** the ratio is a squared cosine, so it sees the velocity's direction

**say.** Saturation is not a property of the census, the offset or the coupling; it is the statement
that the velocity is aligned with `[P,[P,F]]`. In two levels with a *transverse* Hamiltonian the
alignment is forced by the data, which is why the exhibit looks canonical rather than curated. With a
longitudinal component it is not forced: two states with identical four data give `44/93` and
`4/31`. This is B60's statement for the offset instead of the geometric tensor.

**legs.**
1. *Carry* — a state, a Hamiltonian, and the four data (census, offset, cross weight, coupling).
2. *Check* — `R` is a squared cosine, so it depends on the **direction** of `Ṗ`, which the four data
   do not fix.
3. *Arrive* — saturation ⟺ alignment, and a reading of which data determine the ratio: only the
   transverse two-level ones.

- **closed:** The data fix the ratio only for two levels with `H` transverse to the measurement axis;
  a free Hamiltonian or a longitudinal component breaks it.
- **why:** `⟨Ṗ,T⟩² ≤ ‖Ṗ‖²‖T‖²` is Cauchy–Schwarz with equality iff `Ṗ ∝ T`. The data fix `C` and
  `‖Ṗ‖² = 2g`, never the direction. For a general fixed two-level `H = v·σ`,
  `R = (v_x s_y − v_y s_x)²/(g(1−s_z²))` with `g = |v|² − (v·s)²`; a longitudinal component lets
  `g` miss the combination the numerator sees.
- **witness:** fixed data, `H(φ) = h|ψ⟩⟨ψ⊥| + h.c.` with `|h| = ω`: `R = sin²φ` to `2.2e-16` over a
  full phase circle, the four data constant to `1.1e-16`. `H = σ_x + σ_z` with
  `s₁ = (−¼, √11/4, ½)`, `s₂ = (−¾, √3/4, ½)`: `ν = ¾`, `τ = −log 3`, `Tr X_A = 3/16`, `g = 31/16`
  for both, and `R = 44/93` against `4/31`. At fixed transverse `H` the ratio is a function of the
  data (201 fibres, spread `0`).
- **ref:** `results/saturation_hunt.md`; `results/scripts/sat_converse.py`.
- **links:** same form as **B60**; sharpens **B208**; contrasted with **B210**.
