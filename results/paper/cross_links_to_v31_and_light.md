# Cross-links to *The Offset Belongs to the Boundary* (v31) and *Light Keeps the Ledger* 7.2

A review comment proposing to add self-citations to *The Weight Between and the Exit Line* v4 was
forwarded from another agent. Every item was checked here against the two papers' own text and against the
exit paper's own machinery. **Six claims hold, two do not, and the two that do not would have put false
statements into the paper.** This file records the checked version.

## What holds, with the check

**1. The model is v31's Rice–Mele chain with an imaginary staggered potential.** v31 §7 is the
half-filled Rice–Mele chain (`offset_boundary_v31.txt` line 19). The exit paper's
`h(k) = [[iu, v+we^{-ik}],[v+we^{+ik}, −iu]]` is that chain with `t₁ = v`, `t₂ = w`, staggered potential
`v → iu`. Add the citation in §4 and §5.

**2. The exit paper cites nothing of his own**: nine `\bibitem`s, all outside work, and "Beasley" occurs
once, in `\author`.

**3. The exit polynomial is v31's Proposition 10, Eq. (37), at `v² = −u²`.** Exact:
`(E_min E_max)² − v⁴ = (t₁²−t₂²)² + 2v²(t₁²+t₂²)` becomes `(E₀E_π)² − u⁴ = (w²−v²)² − 2u²(w²+v²)`.
And Prop 10's *content* is `E_min E_max > v²`, i.e. `γ := |v|/√(E_min E_max) < 1`; under `v → iu` that is
`u² < E₀E_π`, so **the exit line is exactly where v31's strict endpoint bound reaches equality**. One
sentence and one citation.

**4. The spacing is v31's Eq. (92)/(94), in the same modulus, and this is not a numerical coincidence.**
v31 §7.4 sets `k = E_min/E_max` and `h = (1−k)/(1+k)`, with `K(1−h²) = (1+k)K(k²)` and
`K(h²) = ((1+k)/2)K(1−k²)` (Eq. 93), so `Δ* = 2π K(1−h²)/K(h²)`. The exit paper's modulus is
`k_exit = (E₀−E_π)/(E₀+E_π) = (1−k)/(1+k) = h` — *the exit paper's `k` is v31's `h`*. Hence
`Δ_exit = 2πK(1−k_exit²)/K(k_exit²) = Δ*` identically. Checked to `8e-18…9e-17` relative at four
parameter points. Cite Eq. (92)–(94) and state the modulus dictionary in one line.

**5. The whole-cell block offset is exactly zero, and the argument needs no Hermiticity.** For any `2×2`
`M`, `σ_y Mᵀ σ_y = (Tr M)I − M` (checked by hand); with `U = J ⊗ σ_y` the whole-cell block satisfies
`U Cᵀ U† = I − C` to `1e-14`, so `det(I−C) = det C` and `τ = 0`. **But v31's Theorem 5 is stated for a
Hermitian covariance** — the exit paper's block is not Hermitian, so do not cite Thm 5 for it; give the
determinant argument, which is the same mechanism without the hypothesis.

**6. Light 7.2, Theorem 5.1 is the exit paper's Theorem 3.1 for orthogonal projectors**, and it already
carries `[L: block identity (5.2)]`: `C_A − C_A² = BB†`, `N_ε(A) = #{s_j(B)² ≥ ε(1−ε)}`,
`N_ε(A) ≤ ‖B‖²_F/(ε(1−ε))` — with the sentence "A generic finite-temperature correlation matrix, or an
oblique Riesz projector, needs a modified statement", which is exactly the scope the exit paper's §3 takes.
Light §8.5 is `H(γ) = σ_x + iγσ_z` with Petermann factor `(1−γ²)^{-1}` — the exit paper's dimer limit at
`v = 0`, `γ = u/w`, exit at `γ² = ½`. Both citations are accurate.

## What does not hold

**7. The quarter-turn continuation is *not* the large-block limit of the total offset.** Measured on the
exit paper's own blocks (endpoint filter `1e-9`, as its scripts use):

| point | `2 arctan(u/√(E₀E_π))` | odd-block total `Im τ` (17→29 sites) | `θ` from Statement 5.3 |
|---|---|---|---|
| `v=0.3, u=0.3` | `0.647237` | `0.661366 → 0.661482` | **`0.661482`** (`9e-7`) |
| `v=0.4, u=0.45` | `1.110563` | `−1.131315 → −1.143240` | **`1.143387`** (`1.5e-4`) |
| `v=0.3, u=0.62` (past the exit) | `1.588118` | `−1.587200 → −1.586625` | **`1.586616`** (`9e-6`) |

So the total offset of an odd block converges to **`±θ`**, the shared ladder phase up to sign (the sign is
set by the parameters: `+θ` at `(0.3,0.3)`, `−θ` at the other two points), purely imaginary with
real part at the floor — and it differs from the continuation by 2–3% away from `v = 0` and the exit line.
Whole-cell blocks give `τ = 0`, not the continuation either. This is a *stronger* statement in the paper's
favour (the whole phase sits in the total offset), and it is consistent with §5.5 item 2 and with the
`s11` KILLED verdict — whereas the forwarded claim contradicts them.

**8. v31's Eq. (95) does not reproduce `iθ`.** The formula is
`α* = ¼ + F(φ|m)/(4K(m))`, `sin φ = u_dimer/k_e`, `m = k_e²`, graded **R/V** in v31 itself ("its
identification with the measured Rice–Mele phase remains R/V"). With the exit paper's parameters the
dimerization is `u_dimer = (v−w)/(v+w)` and `|u_dimer| > k_e` at the tested points, outside v31's own
amplitude hypothesis `|u| ≤ k_e`; and evaluating it both with the correct symbol mapping and with the
staggering substituted for the dimerization gives `0.307i` against `iθ/π = 0.211i` at `(0.3,0.3)`
(factor `1.46`), and with the dimerization reading (v31's own `u`) it gives `0.0673i` — neither is `iθ/π`.
The `0.307i` figure is this audit's own mis-mapped evaluation and is quoted only to show the factor; the
`0.0673i` was computed independently by the check swarm. **The spacing half of the correspondence is solid; the phase half is not.**
Until someone produces a script where it holds, do not claim that Statement 5.3 *is* Eq. (95).

**9. Two numbers in the forwarded message: one reproduces, one does not.** `‖I−2P(k)‖` at the symbol
level is `(|q|+u)/√(|q|²−u²)`, so at `|q| = w−v = 0.7`, `u = 0.01` it is `1.0144` ✓ — the forwarded
`1.014` is exactly this, and the point it makes is right: every eigenvalue has `|1−2ν| = 1` while the
operator norm exceeds 1 for every `u > 0`. But at the exit line the same formula gives `3.97`, not the
forwarded `3.68`.

## What could not be checked here

The forwarded message's `30 digits at 40 points`, `1e-62 sine law` and `all 200 points` rest on scripts in
`/home/claude/work/openmath_bob2/`, which is not on this machine. What is above was reconstructed from the
two papers' own text and the exit paper's own scripts; where I could not reconstruct it, I say so rather
than repeat it.

## The version worth adding

> **Cross-references to the author's earlier work.** The opened chain of §4 is the Rice–Mele chain of
> *The Offset Belongs to the Boundary* (v31) with `t₁ = v`, `t₂ = w` and staggered potential `iu`; cite it
> in §4–5. The spacing of Statement 5.3 is that paper's Eq. (92)/(94): its §7.4 sets
> `k = E_min/E_max`, `h = (1−k)/(1+k)` with the Landen identities Eq. (93), and the modulus used here,
> `(E₀−E_π)/(E₀+E_π)`, **is** that `h`, so the two expressions are identical, not merely equal numerically.
> The exit polynomial is that paper's Proposition 10, Eq. (37), continued to `v = iu`, and the exit line is
> where its strict bound `E_min E_max > v²` reaches equality. The whole-cell blocks have `τ = 0` exactly:
> `σ_y Mᵀ σ_y = (Tr M)I − M` gives `U Cᵀ U† = I − C`, hence `det(I−C) = det C`. Finally, the coupling
> census of Theorem 3.1 is Theorem 5.1 of *Light Keeps the Ledger* 7.2 in the orthogonal case, already
> carried as `[L: block identity]` there, and §8.5 of that paper is the dimer limit `γ = u/w` with
> Petermann factor `(1−γ²)^{-1}`. The analytic derivation of the ladder remains open in both papers, and
> is one problem.
