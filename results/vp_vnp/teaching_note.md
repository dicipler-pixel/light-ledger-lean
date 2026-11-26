# Two things this problem's runs were missing

Written up from an external rebuild of the test. The rebuild matches ours exactly — weight `10` on
rank-1 differences, `−9` on rank-2, `Q = Σ c·d²` over unordered pairs — reproducing row sums `36`,
spectrum `36 / 28^{×9} / −48^{×6}`, and the star with `Q = 0`, `S1 = 81`, `S2 = 90`, `R = 5/3`.
Both points below were checked here; the second is strengthened from numerical to exact.

## 1. What the star is

Write each matrix as `u + v`, with `u` in a copy of `𝔽₄` inside `M₂(𝔽₂)` and `v` in a second
plane. The 16 matrices become a 4×4 grid in which a rank-2 difference means *same row or same
column*. The star is

```
. . . .
. a b c
. b c a
. c a b
```

The seven cells of one row together with one column sit at the hub; the remaining nine form a 3×3
Latin square, and each symbol `a`, `b`, `c` sits at the tip of its own leg at distance 1. By
contrast a full 4×4 Latin square on a **four**-leg star gives only `3/2` — the Euclidean value,
consistent with `S1 = S2 = 192` recorded earlier.

## 2. "Look near the star" is a finite check, and it passes — exactly

Any tree metric close to the star is the star plus small weights on splits still compatible with
it. With the star's weights set to 1 and a new weight `ε`:

    Q(ε) = Q(star) + ε·(first variation) + ε²·G(S,S).

There are **1037** compatible splits (subsets inside a leg; unions of legs with any subset of the
seven hub cells). Over all of them:

* **no** first variation is negative;
* exactly **21** are zero: the 18 splits inside a leg (`Φ = 36` or `52`) and the three legs
  themselves, which appear as the complements of a leg (`Φ = 48`);
* the smallest strictly positive value is **22**.

A split with positive first variation cannot make `Q` negative for small `ε`, since the linear
term dominates. So only the 21 zero directions matter, and on them the `21×21` Gram matrix
`G(S,T) = 10n₁ − 9n₂` (integer entries) decides: it is **not** positive semidefinite (four
negative eigenvalues, minimum `−6`), but it **is copositive**, with minimum `0` attained by equal
weights on the three legs — which is just scaling the whole tree. On those three legs the block is
`48I − 24(J − I) = 24Σ_{i<j}(lᵢ − lⱼ)²`.

So the star is a strict local minimum modulo scaling, and this is **exact integer arithmetic** —
the earlier version of this argument reached its second-order step with a numerical optimiser
(`SLSQP`, "at least 15.5"), which is unnecessary. Reproject: [`star_neighbourhood.py`](star_neighbourhood.py).

**Consequence.** No counterexample exists near the star. Any counterexample must be global. That
closes the "search near the star" proposal: it is a check, and the check passes.

## 3. Why random sampling was blind, and the fix

A random laminar family gives every point its own pendant edge, hence 16 distinct points, and each
pendant edge adds `+36ℓ²`. The tight case is the opposite: seven points coincide at the hub and
three triples at the tips. This is why 200,000 random families produced nothing — recorded here
already as "`E₆` was never negative in 200 random laminar families, smallest `+16.0`", i.e. the
bound was never tested.

The fix: fix a **map** from the 16 matrices onto the vertices of a small tree (points may share a
vertex) and then *solve* for the weights — for a fixed map, `G` is a small integer matrix and the
best weights come from a copositive quadratic programme `min wᵀGw` subject to `Σ d² = 1`. This
reaches the boundary (`R = 5/3` exactly) instead of missing it. It is still not a proof.

## 3a. What that theorem reduces to (the sharpest available handle)

A tree with at most 4 vertices has at most 3 edges, so the whole question is copositivity of a
`3×3` Gram matrix. Three kinds of check: the **vertices** of the simplex (`G(S,S) = Φ(S) ≥ 24`,
known exactly), the **edges** (every `2×2` principal form — that is the two-cut condition, and
`|Ψ|/√(ΦΦ) ≤ 11/(8√2) < 1`, known), and the **interior** (`Gw = λ1`, `Σw = 1`, `w > 0`).

So the theorem is *entirely about the interior*, and on the simplex every interior critical point
has the **same** value: if `G(w₁−w₂) = (λ₁−λ₂)1` with `1'(w₁−w₂) = 0` then
`(w₁−w₂)'G(w₁−w₂) = 0` and `λ₁−λ₂ = 2(λ₁−λ₂)`, so `λ₁ = λ₂`. Hence

    the theorem ⇔ λ ≥ 0 whenever a positive critical point exists.

The interior check is **not vacuous**: the vertex and edge conditions would allow
`Φᵢ = 24` with `Ψᵢⱼ = −21` (ratio `0.875 < 0.9723`), and
`[[24,−21,−21],[−21,24,−21],[−21,−21,24]]` is `−54` at `w = (1,1,1)`. So it is real content.
Exact sympy KKT checks, singular cases included, over 289 random four-part partitions for each of
the two three-edge shapes give no negative interior value, the smallest being `7.31` (star) and
`11.21` (path) — consistent with the star at `k = 3` being the only tight case.
[`small_trees.py`](small_trees.py).

## 3b. The star shape is now settled unconditionally

`k = 3` for the three-legged star with four vertices is **proved**, with a certificate that
compiles and runs in 1.7 s: [`star_certificate/`](star_certificate/). The reduction is the one
above (vertices `Φ ≥ 24`, edges the two-cut condition, interior via `λ = Δ/σ`, `w = v/σ` with
`v = adj(G)𝟏`), the case split on the number of negative off-diagonals is valid because two
negatives always share a leg and leg permutation preserves copositivity, and the only singular
Gram occurring is `G₀ = 48I − 24(J−I)` with kernel spanned by `𝟏`, where `wᵀG₀w = 24Σ(wᵢ−wⱼ)²`
is an explicit sum of squares.

Counts, reproduced from a clean compile:

    3^16 - 2·2^16 + 1 = 42,915,650 ordered nonempty disjoint pairs
    1,779,744 of them negative;  0 bad two-cut forms;  0 tight negatives
    11,304,752 interior tests = 483,360 no-interior + 10,821,200 positive + 192 zero-SOS
    negative = 0, unknown = 0, PASS

Independent checks: `min Φ = 24` over proper nonempty splits, and the negative-pair fraction in a
uniformly sampled 20,000 ordered disjoint pairs is `0.04315` against `1,779,744/42,915,650 =
0.04147` (s.d. `0.0014`, `z = 1.19`). **Scope:** this settles the star shape only.

## 3c. The path shape is one line — a correction to my own record

**The path case needs no enumeration at all.** On a path all splits are nested, so the metric is
`d(x,y) = |p_x − p_y|` for the arc-length position `p`. Therefore

    Q = Σ_{x<y} c_xy (p_x − p_y)² = ⟨p, Lp⟩,      L = 36I − C ⪰ 0 (spectrum 0, 8^{×9}, 84^{×6}),

so `Q ≥ 0` for **every** real vector `p` — not merely for monotone increments from positive edge
lengths. This is the line-metric case, and the fact that makes it work (`Σ c_xy(z_x−z_y)² = ⟨z,Lz⟩ ≥ 0`)
had been in this note for several rounds before I connected it to the path. Credit: contributed by
a swarm member and verified here (identity to `10⁻⁹`; minimum over 20 000 random path placements
`+13.03`, over 20 000 arbitrary real `p` `+443.8`).

**Correction.** Everything below in 3c describing a patched `4^16` enumeration of the path is
therefore unnecessary work. The enumeration is correct and its result agrees, but the one-line
argument supersedes it. What the star case needs is a genuine certificate, and that is unchanged.

## 3d. The enumeration route, kept for the record

The path of length 3 (splits `A ⊆ B ⊆ C`) was claimed settled by another member, but the
submitted proof rested on a lemma that is **false**: "nonnegative diagonal + copositive `2×2`
faces + `det ≥ 0` ⟹ copositive". It fails — `[[0,1,−2],[1,0,−2],[−2,−2,4]]` has `det = 4 > 0`,
all three faces copositive, and value `−0.2353` at `w = (0.3529, 0.3529, 0.2941)`; I found 228
such matrices in a small box. And in the supplied enumerator the stationary test sat *inside*
`if (det < 0)`, while the run reported no negative determinants — so the interior was never
checked.

Patched (the stationary test run on every chain) and re-run over all `4^16 = 4,294,967,296`
chains: `diagonal_failures = 0`, `edge_failures = 0`, `det ≥ 0` always, `1,607,680,408` chains
with a positive interior critical point, and **zero** with a negative one, including zero for
`det > 0`. The singular residue: `171,793,672` chains with `det = 0`, of which those with
`adj(G)𝟏 ≠ 0` have no interior critical point (the kernel vector is not orthogonal to `𝟏`, so
`𝟏 ∉ range G`), `393,208` are of rank `≤ 1` hence PSD, and the rest reduce to **13,278 distinct
Grams**, each solved exactly (`Gz = 𝟏`, `λ = 1/Σz`): all have `λ > 0`.

**So: `Q ≥ 0` for every map of the 16 matrices onto every tree with at most 4 vertices, and every
choice of nonnegative edge lengths.** That is the first unconditional `k ≤ 3` theorem of this
problem, and it is now a theorem rather than a claim.

[`path_certificate/`](path_certificate/) holds the patched enumerator, its output, the 13,278
singular Grams and the exact analysis of them.

## 4. A reachable theorem

Every map of the 16 cells onto a tree with **at most 4 vertices** — the star is one — is a finite
list, each case an exact small copositivity check, cut down by the symmetries of the grid. That
would give an unconditional `k ≤ 3` result, replacing the false "`Φ ≤ 48`" restriction (false
because the extreme negative two-cut correlation, `−3/4`, needs a cut with `Φ = 144`). A run is
working on it: `smwx1glqr`.

## 5. The self-contained first-order check

[`star_neighbourhood.py`](star_neighbourhood.py) reproduces it: `Q 0 S1 81 S2 90 R 5/3`, `1037`
directions, `0` negative, `21` zero, smallest positive `22`, and then the exact critical-cone
analysis. It agrees with the script supplied with the rebuild line for line.
