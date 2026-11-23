# Draft card B208 — the offset speed limit

*Draft only: written in the Atlas's own fields so it can be transcribed. Ids B208–B210 are free
(B207 is the last card).*

- **route:** L4 → L5 (Census → Memory)
- **grade:** theorem
- **hero:** A record moves no faster than twice the square root of the weight.
- **eq:** `τ̇² ≤ 4gS,  S = Tr[(C(I−C))⁻¹]`
- **eqsub:** `g = ½‖Ṗ‖² · equality ⟺ Ṗ ∥ [P,[P,F]] · F = EW E†, W = −(C(I−C))⁻¹`
- **eqcap:** the offset's rate is bounded by the weight between and the cut's sensitivity

**say.** The offset is the log-odds of a cut, and its rate is the Hilbert–Schmidt inner product of
the velocity with the projected gradient of the offset. So the bound is Cauchy–Schwarz and nothing
else; the sharpening to `4gS` uses only that for an *orthogonal* projector the velocity is
`P`-off-diagonal, so only the off-diagonal part `T = [P,[P,F]]` of the gradient can pair with it, and
`‖T‖² = 2S`. Two preparations saturate it, in opposite directions — the two signs of the alignment.

**legs.**
1. *Carry* — a smooth family of orthogonal projectors on `ℂⁿ`, an isometry `E` onto the region,
   `C = E†PE` with `0 < C < I`, and `g = ½‖Ṗ‖²`.
2. *Check* — differentiating `P² = P` shows `Ṗ` is `P`-off-diagonal, and `W = −(C(I−C))⁻¹` is a
   function of `C`, hence commutes with it.
3. *Arrive* — `τ̇ = ⟨Ṗ,T⟩`, `‖T‖² = 2S`, and the bound, with its equality case.

- **closed:** Drop orthogonality (`P ≠ P*`) and the bound fails — B210 measures where. Equality is a
  separate question (B209).
- **why:** `τ̇ = Tr[WĊ] = Tr[FṖ]`. Only `T = [P,[P,F]]` pairs with an off-diagonal velocity, and
  `‖T‖² = 2Tr[W(I−C)WC] = 2S` because `W` and `C` commute. Cauchy–Schwarz on Hermitian matrices gives
  `τ̇² ≤ ‖Ṗ‖²‖T‖² = 4gS`. For `Ṗ = −i[H,P]`, `g = ‖PH(1−P)‖²`.
- **witness:** the pair `ρ± = ½(I ± σ_y)` with `H = ωσ_x` has `R = τ̇²/(4gS) = 1` to `1e-16` at
  `ω = 0.7`, `t = 0.1, 0.3, 0.6`, with `τ̇ = ∓4ω` and closed form `τ± = ∓2 artanh(sin 2ωt)`. The two
  identities hold to `2.3e-12` on 1,559 random instances (`n = 3…7`). WPMK's rank-one formula
  `4gS − τ̇² = 4(Im b̄ḃ)²/(c(1−c))²` is the `2×2` case to `4.8e-13`.
- **ref:** *The Weight Between and the Exit Line* v4, Thm 3.8 and Prop 3.9; WPMK `thm:osl`;
  `results/scripts/sat_converse.py`.
- **links:** builds on **B133** (the off-diagonal block counts the mixed channels); sharpened by
  **B209**; contrasted with **B210**.
