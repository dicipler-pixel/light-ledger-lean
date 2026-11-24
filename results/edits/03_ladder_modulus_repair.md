# Edit 3 — the ladder modulus: MTOD's `ũ` gets its definition

**Where:** *Matter, Then On Down* v1, §1 (the sentence citing *The Angle Between the Rails*), and
*The Angle Between the Rails* wherever `4πK(ũ)/K'(ũ)` appears.

**Current text:** "the spacing `Δ = 4πK(ũ)/K'(ũ)` of the entanglement ladder" — `ũ` is never
defined.

**Replace with:**

> the spacing `Δ = 4πK(ũ)/K'(ũ)` of the entanglement ladder, where `ũ = (1 − k)/(1 + k)` is the
> **Landen image** of the band modulus `k`. Equivalently `Δ = 2πK'(k)/K(k)`, which is the form
> *The Weight Between and the Exit Line* uses. (DLMF 19.8.11a is `k₁ = (1−k′)/(1+k′)`, which at
> modulus `k′` gives `ũ`; 19.8.12a then gives `K′(k) = (1+ũ)K(ũ)`.) The naive
> complementary modulus `k' = √(1−k²)` is **not** the right substitution: it gives exactly twice
> the spacing, and the data exclude it.

**Evidence for the two halves.**

| claim | check |
|---|---|
| `4πK(k')/K'(k') = 2 · 2πK'(k)/K(k)` | 200 moduli, max deviation `2e-12`; at `k = 1/√2` they are `4π` and `2π` |
| `4πK(ũ)/K'(ũ) = 2πK'(k)/K(k)` for `ũ = (1−k)/(1+k)` | max deviation `2.5e-13` over the same grid |
| the data follow the `k`-form | residuals `≤3.3e-10` (PT-SSH) and `≤2.8e-7` (corpus Ising); `old(k')/measured = 2` exactly |

**Why it matters beyond bookkeeping:** with `ũ` undefined, a reader who takes the complementary
modulus — the obvious reading — gets a spacing twice the measured one and concludes the two papers
disagree. With the Landen dictionary the two formulas are one, and the corpus's Ising ladder is
quantitatively consistent with the opened chain's.
