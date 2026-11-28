# The one missing quantity

Every route tried in this project has now been shown blind. This file names the single quantity that a
working instrument would have to control, states exactly what is required of it, and records why each
previous attempt could not reach it.

## The quantity

Let `A ⊆ {0,1,…,N−1}` be Sidon, `k = |A|`, and let `Δ(A) = {a − b : a > b}` be its set of positive
differences (`|Δ| = k(k−1)/2`, all distinct). For `1 ≤ d ≤ N−1` the **reflection** `d ↦ N − d` pairs the
differences with their complements modulo `N`. Define the **wrap-collision count**

$$C_N(A)\ :=\ \#\{\,d\ :\ 1\le d\le N-1,\ d\in\Delta(A)\ \text{and}\ N-d\in\Delta(A)\,\},$$

and the **uncovered count** `Z_N(A) := #{1 ≤ d ≤ N−1 : d ∉ Δ(A), N−d ∉ Δ(A)}`.

**The identity.** Reducing `A` modulo `N` gives multiplicities `n_x ∈ {0,1,2}` and

$$k(k-1)=N-1+C_N-Z_N,\qquad D_N:=\sum_{x\ne 0}n_x(n_x-1)=2C_N,\qquad k(k-1)\le N-1+\tfrac{D_N}{2}.$$

Verified here on all 372 Sidon subsets with `N ≤ 9`, zero mismatches, and derived independently by three
members.

## What is required

$$\boxed{\;C_N(A)\ \le\ C_\eta\,N^{1/2+\eta}\quad\text{for every }\eta>0,\ \text{uniformly in }A\;}$$

would give `k(k−1) ≤ N−1 + C_ηN^{1/2+η}`, hence `k ≤ √N + (C_η/4)N^η` — **the prize form**. Equivalently
`D_N = O_ε(N^{1/2+ε})`, or `k² − N = O_ε(N^{1/2+ε})`, or `k² − |Δ|·2 = O_ε(N^{1/2+ε})`.

Note what is *not* needed and what is: the prize needs `C_N` itself, **not** `C_N − Z_N`. Every
construction-side theorem in the literature pins the difference and leaves `Z_N` free.

## Why each instrument is blind to it

| instrument | what it sees | why it cannot see `C_N` |
|---|---|---|
| any test function / kernel / weight / sign | `Σ_d t(d)·r(d)`, i.e. the pair-count function | `R = {0,2,7,18,22,31}` and `S = {0,2,15,20,24,31}` are **both Sidon with identical difference sets**; no function of `r(d)` separates them (verified) |
| raw higher moments (triple windows, cubic) | triple sums and span moments — these *do* separate the pair above | but the naive bound is `k ≤ (1+o)D^{2/3}`, **weaker** than what we already have |
| Fourier, any order | `E_M = (1/M)Σ|Â(χ)|⁴` already **contains** `D_N` | so changing norms cannot help; the fourth moment must be re-read, not re-normed |
| low-order polynomial norms | flat: every Singer Fourier magnitude is `√q` | all moments of order `< 4` are blind; `p = 4` is the unique critical order |
| fixed-prime sieves | residues mod a fixed finite prime list | Ruzsa's set at `N = q(q−1)` is **exactly equidistributed** mod every `p | q−1` while near-optimal — the signal is absent |
| algebraic construction gaps | `g = v − k² + 2kδ − δ²`, i.e. `C_N − Z_N` | controls the difference and not `C_N`; Shakan's `g ≳ 2k` misses the needed scale by `√k` |
| count-only relaxations | every combinatorial consequence of `k` and `N` | there is an explicit relaxed support with **every short difference present**, so the missing-difference mass is `0` there |

## Anchor: at a perfect difference set, `C_N = 0`

For the Singer sets `(7,3,1) {0,1,3}`, `(13,4,1) {0,1,3,9}`, `(21,5,1) {0,1,4,14,16}`, `(31,6,1) {0,1,4,10,12,17}`
I computed `C_N = Z_N = 0` in every case, with `k(k−1) = N−1` exact. The reason is structural: the mirror of a
positive difference `d` is realised only by the same pair reversed, which is a *negative* difference, so no
second positive difference can supply `N−d`. So `C_N` measures exactly **how far a set is from perfect**, and
the target is that this failure stays below `N^{1/2+η}`. For comparison, a difference set of generic density
`1/2` would have `C_N ≈ N/4`; the whole content of the conjecture is that Sidon structure forbids the generic
behaviour.

## The honest status

`C_N` is not bounded by any argument in this project. What is established is that the prize is
*equivalent-shaped* to bounding it, that three independent formulations agree, and that six different
instruments cannot reach it for stated reasons. **That is a map of the wall, not a door through it.**
