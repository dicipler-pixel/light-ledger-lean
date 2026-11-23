# The nilpotent wall: one principle, several instances

Prompted by a note from another agent on 23 Nov about *Non-Normality Is Connection Energy* v15 and
the peel wall. Recorded here because it changes how two papers should cite each other, and because
one number in it needs checking.

## The principle

Where the trace form vanishes on a traceless pair, the operator is a **nonzero nilpotent**. It is
already in the corpus: Atlas **B199** — "One wall where the trace form vanishes: the spinning key,
critical damping, the ISCO" — states `T² = q(T)·1` with `q = ½(‖Herm T‖² − ‖Skew T‖²)`, and
`q = 0, T ≠ 0 ⇔ T is a nonzero nilpotent`. v15's list (spinning key, critical damping, Koide,
Ramanujan bound) and B199's are the same list.

## The instances, and why they are instances

| instance | matrix | field | unfolding constant |
|---|---|---|---|
| ISCO generator (v15 **B13**, `bh_isco_10.py`) | `[[0,1],[−k²,0]]`, `A² = −k²I`, `k=0` ⟹ nonzero nilpotent | real traceless | `√2/18` |
| peel wall (MTOD §3, `W+1` at the wall) | `W+1` traceless with `(W+1)² = 0`, `W+1 ≠ 0` | **complex** traceless | `κ√δ → √2` |
| critical damping, spinning key, Koide, Ramanujan bound | their own | — | their own |

The peel's wall is therefore a **complex** member of the classification v15 already states — not a
new phenomenon. Both are `T² = 0`, `T ≠ 0`, `tr T = 0`; the difference is the field, not the
structure.

## The constant: settled at 18, not 36

From the corpus's own displayed Schwarzschild normalisation, `½V″(r₀) = (r₀−6)/(r₀³(r₀−3))`:

    V''(6) = 0,   V'''(6) = 1/324,   √(2V'''(6)) = √2/18 ≈ 0.0785674,   √(V'''(6)) = 1/18.

So the ISCO unfolding is `k ∼ (√2/18)√d`, the peel's is `κ√δ → √2`, and the ratio is **18**. The
"36" cannot be reproduced: `√2/(√2/18) = 18`, and even against `√(V'''(6)) = 1/18` the ratio is
`18√2 ≈ 25.5`. The only route to 36 is a factor-2 slip *inside* the square root — using
`√(V'''/2)` instead of `√(2V''')` — which is exactly the kind of slip this register exists to
catch. Record 18.

## What this changes

1. The peel paper should cite v15's principle as the general statement and present the peel as its
   complex instance, rather than presenting the exceptional point as a fresh observation.
2. v15's list should gain the peel wall as a complex case, and B13 should cross-reference the
   ISCO's actual constant `√2/18` from `bh_isco_10`.
3. In Lean terms this is already half-done: `Fit` has `q_eq_zero_iff_sq_eq_zero` and
   `traceless_sq_eq_q_smul_one` for traceless 2×2 **real** matrices. The complex instance is the
   one missing case, and it is the peel wall.

## A caveat on the peel constant

The peel's `√2` is the **PT-SSH exit normalisation** of *Matter, Then On Down* §6.2. The generic
traceless 2×2 wall `[[0, 1], [δ, 0]]` gives `κ√δ → ½` (Atlas card at `atlas_bridges.md:284`), and
the solar dynamo's exceptional point gives `κ√δ → 1.853` (B167). So the *constant* is
convention-dependent — it is the unfolding coefficient of a chosen one-parameter family — while the
**nilpotent structure** (`T² = 0`, `T ≠ 0`, `tr T = 0`) is not. The 18-versus-√2 comparison above
holds inside the PT-SSH normalisation only; across normalisations the only invariant statement is
the shared nilpotent, which is exactly why the constants should not be presented as if they were
universal.
