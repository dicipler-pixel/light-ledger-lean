# vp-vnp-links: the sixteen-matrix ratio, checked

**Status.** The note's own directory (`research/vp-vnp-links/push/` on a `votkp-lean` branch) is
not in this workspace — no such path, no such string, and the connected GitHub repository
(`light-ledger-lean`, `main` = `5c92e0d`) has no `research/` in its history. So the *scripts*,
the free search, the Poincaré run and the out-of-memory run could not be inspected. Everything
below is a check of the **numbers**, from the definitions as the note states them.

Reproduce all of it with

    python3 results/vp_vnp/vp_check.py

which prints every value quoted here (about 2 s, no data files). Throughout,
`S = M_n(F_2)`, and

    R(x) = mean{ d(x_A,x_B)^2 : rank(A-B) = 2 } / mean{ d(x_A,x_B)^2 : rank(A-B) = 1 },

over unordered pairs of distinct matrices. For `n = 2`: 9 rank-1 matrices, 6 invertible, 1 zero,
so 72 rank-1 pairs and 48 rank-2 pairs.

## What reproduces exactly

| claim in the note | check |
|---|---|
| flat maximum 3/2 at size 2 | exact, two ways: dense pencil `L2 v = λ L1 v` on the 16 points gives λ_max = 1 and `R = (72/48)·1`; and the character formula below gives 3/2 in closed form |
| the 3-legged star gives 5/3 | exact, for **every** leg length `L > 0`: `s1 = 81L²`, `s2 = 90L²`, `R = (90/48)/(81/72) = 5/3` |
| the same star drawn flat at 120° gives exactly 3/2 | exact, for every `L`; the Euclidean star realises the flat optimum |
| the ball sequence 1.536, 1.583, 1.623, 1.645, 1.656, 1.662 | exact sequence: `R(L)` in the hyperbolic plane at `L = 1, 2, 4, 8, 16, 32` gives 1.535876, 1.582804, 1.623491, 1.645209, 1.655975, 1.661330 — the note's six numbers are `L` doubling |
| "leg end to leg end is twice the leg minus ln(4/3)" | exact: `cosh d = cosh²L + ½sinh²L`, so `d = 2L + ln(3/4) + O(e^{-2L})` |

The star's exact pair breakdown (n=2, leg length 1): rank-1 — 45 pairs at 1, 9 at 2, 18 at 0
(9 of them inside a leg, 9 centre-to-centre); rank-2 — 18 at 1, 18 at 2, 12 at 0. That is where
5/3 comes from, and it is stable in `L` because every distance scales.

## What does not reproduce

**The formula `2 − 2^{1−μ}` is not the flat maximum for the class the note names.** It is exact
for a different numerator:

| n | flat max, numerator "rank 2" | flat max, numerator "full rank" |
|---|---|---|
| 2 | 3/2 | 3/2 |
| 3 | **3/2** | 7/4 |
| 4 | **3/2** | 15/8 |

The right-hand column is `2 − 2^{1−n}` exactly, and matches the note's 3/2, 7/4, 15/8. At `n = 2`
"rank 2" and "invertible" are the same class, so the coincidence is invisible at the size the note
started from. Both columns are computed from one formula and cross-checked against a dense
512×512 generalised eigenproblem at `n = 3` (which returns 1.5, not 1.75).

Method, for the record: `Σ_{class r} |x_A − x_B|² = xᵀ L_r x` with `L_r` the Laplacian of the
Cayley graph on `(F_2)^{n²}` with connection set `{rank r}`; both `L_r` are diagonalised by the
characters `χ_M(X) = (−1)^{tr(MᵀX)}`, so

    sup = (C_1/C_r) · max_{M≠0} (|S_r| − N_r(M)) / (|S_1| − N_1(M)),  N_r(M) = #{X ∈ S_r : tr(MᵀX)=0},

depending only on `rank M`. For `r = 2` every `n` I computed gives 3/2 at `M` of rank 1.

**Consequences for the note's text.** "Flat space falls short at every size, by an exact formula"
does not hold: for the rank-2 class flat space sits at exactly 3/2 at sizes 2, 3 and 4 — it does
not grow. The size-3 remark ("no tree placement beat the flat 7/4") compares against the wrong
number: the flat value at size 3 is 3/2. And "the ceiling grows with the size" cannot refer to
their cap, which is 2 for every price by the note's own statement; it is `2 − 2^{1−n}` that grows.

## Two results that move the open question

1. **An `l2` product cannot beat its better factor.** If `d² = d₁² + d2²`, then
   `S_r = S_r¹ + S_r²`, so `R = (w₁R₁ + w₂R₂)/(w₁+w₂)` with `w_i = S_1^i`: a weighted average.
   So no product of balls or trees with the `l2` metric can exceed the best factor, and the free
   search's "nothing above 5/3 in products of balls" is a theorem, not a search result.
2. **Nonpositively curved spaces are not capped at 2.** The map
   `A ↦ (ΣA, a₁₁, a₂₂) ∈ F₂³` with the Hamming metric (three independent functionals, kernel
   `{0, [[0,1],[1,0]]}`) is a placement in `(R³, l1)`, which is CAT(0). Distances are 0–3:
   rank-1 pairs 48 at 1 and 24 at 2 (mean 2), rank-2 pairs 8 at 0, 24 at 2, 16 at 3 (mean 5), so
   **R = 5/2 exactly**. Its three cuts pairwise cross, so it is neither a tree nor a product of
   two trees. Adding `ε·a₁₂` separates the eight collisions and gives `R = 2.49777` at `ε = 0.01`,
   so the supremum, not just the limit, is at least 5/2.
   An `l1` product of the star with a segment does better than a tree already at 5/3:
   exact **R = 2101/1219** at segment length 4/5 (verified independently; the optimum of that
   one-parameter family is `t* = 3(√53−3)/16`, `R = 1.7235442`).

## Machine-checked now

`results/formal/VpVnp.lean` (21 theorems, compiled by `results/formal/build.sh`, no `sorry`, axiom
list `[propext, Classical.choice, Quot.sound]` only) makes the finite content permanent:

* `card_rank1`, `card_rank2` — 72 and 48 pairs;
* `star_ratio` — 5/3; `star_flat_ratio` — 3/2;
* `cube_ratio` — 5/2 for the code `A ↦ (ΣA, a₁₁, a₂₂)`;
* `rank_ratio` — 4 for `d(A,B) = rank(A−B)`;
* `prod_ratio` — 2101/1219 for the `ℓ¹` product of the star with a segment of length 4/5.

Source fidelity and proof status are separate: the kernels are literal transcriptions of the
definitions in the note, and the pair classes are computed from the rank function on `M₂(F₂)`;
*not* formalised are the Euclidean **upper** bound 3/2 (the character/Laplacian argument), the
CAT(0) geometry of `(ℝ³, ℓ¹)`, and anything about "prices".

## What is not a curvature bound at all

`d(A,B) = rank(A−B)` is a metric (rank is subadditive), and there rank-1 pairs are all at
distance 1 and rank-2 pairs all at distance 2, so **R = 4**. The unrestricted supremum is exactly
4, with a proof: every rank-2 pair has exactly 6 rank-1 "midpoints" and every rank-1 pair is a
side exactly 8 times (`2kC₂ = IC₁ = 576`), so `d²_AB ≤ 2(d²_AC + d²_CB)` summed over midpoints
gives `R ≤ 4`. So 2 is a property of prices, not of metric spaces, not of CAT(0) spaces, and not
of nonpositive curvature.

## Could not be checked, and one diagnostic

* The Poincaré constants 0.50, 1.71, 3.44, 4.99, 6.40, 7.58 — the definition they use is not in
  the note. Nothing here bears on them.
* The free search, its "7 clusters", and "tree condition met to 0.0009" — no files. Note that the
  exact 5/3 star has **4** clusters (one centre holding 7 matrices, three leg ends holding 3
  each), so "7 clusters" describes a different configuration or a different cluster rule.
* **Diagnostic.** A search over *Euclidean* placements cannot return 5/3: the exact maximum is
  3/2. So if the "3, 6 and 15 dimensions" runs were Euclidean, the 5/3 they returned is a bug;
  if they were hyperbolic balls, there is no contradiction. This is worth settling first, because
  it decides whether the search code can be trusted at all.

## Where it stands

| class of spaces | best known | source |
|---|---|---|
| Euclidean, any n | 3/2 (exact) | character formula, dense check at n=2,3 |
| tree | ≥ 5/3 at n=2, ≥ **85/54** at n=3; **no upper bound** | this check; m4; m3 (open) |
| product of trees, l2 | = best factor (exact) | weighted-average identity |
| product of trees, l1 | ≥ 2101/1219 (two trees); **= 5/2** for three segments with character coordinates | swarm m2; m7, verified below |
| CAT(0) | ≥ 5/2 (cube), < 4 | this check |
| all metric spaces | = 4 (exact, attained) | swarm m5, verified |

The note's framing "somewhere from 5/3 to 2" is therefore wrong on both ends: the lower end is at
least 5/2, and 2 is not a bound for any of these classes.

**The tree bound is open, but the star is maximal in its own family.** For the canonical
three-legged star with independent leg lengths `l₁, l₂, l₃`,

    S₁ = 21Σlᵢ² + 6Σ_{i<j} lᵢlⱼ,   S₂ = 18Σlᵢ² + 12Σ_{i<j} lᵢlⱼ,   9S₂ − 10S₁ = −24Σ_{i<j}(lᵢ−lⱼ)² ≤ 0,

so `R ≤ 5/3` with equality exactly at equal positive legs (I re-derived both forms symbolically).
Every one of the 32767 nontrivial cuts satisfies `10S₁ − 9S₂ ≥ 24`, and the best single-cut ratio
is exactly **3/2**, so no single split reaches 5/3. The minimum 24 is attained by 24 splits (12
partitions), each with `a = b = 24` rank-1/rank-2 crossing pairs; the smallest have five elements,
e.g. `{0,2,3,6,7}`. For two-split trees the copositivity test reduces to a single scalar inequality
`|Ψ(A,B)| ≤ √(Φ(A)Φ(B))` on disjoint sets, and the largest ratio found is **`√(121/128) = 11/(8√2) = 0.9722718…`**
(at `A = {0,3,4,6,8,9,13,14,15}`, `B = {1,2,5,7,10,11}`, where `Ψ = 198`, `Ψ²/(Φ_AΦ_B) = 121/128`):
the two-cut form is copositive, and its **margin is only** `√(288·144) − 198 = 144√2 − 198 =
5.6468…`, i.e. the ratio sits at `0.9723` of the bound. Equality occurs only when the two splits
are the same partition. So the two-cut case is nearly tight — consistent with the star lying
exactly on the boundary at `k = 3`. The most negative *signed* ratio is exactly `−3/4`:
`A = {5}` (a singleton, `Φ = 36`) against `B = {2,3,8,11,12,14}`, where `Ψ = −54` and
`Φ(B) = 144`, so `−54/72 = −3/4`. Note `Φ(B) = 144 ≫ 48`: **the extreme negative correlation
needs a cut with large `Φ`**, which undercuts the idea that a violating family must consist of
low-`Φ` cuts, and therefore blocks upgrading the `k = 4,5` enumerations to unconditional ones by
that route. (An earlier entry said `0.9455 = 52/55`; that was a hill-climb artefact —
seeding from the grid's rows and columns finds `11/(8√2)` immediately. Two independent exhaustive
runs over the `3¹⁶` disjoint pairs report this as the exact maximum; I have reproduced it as a
lower bound only.) So no two-split tree is a counterexample — see [`two_cut.py`](two_cut.py).
This is hill-climb evidence, not an exhausted enumeration.
The cross terms can be *negative* — as low as **−68**, and that is exact: the minimum of
`10n₁ − 9n₂` over all laminar pairs (equivalently over all disjoint pairs, by the nested-pair
reduction) is −68, attained at `{9,11,13,15} ⊂ {0,2,4,6}ᶜ` with `n₁ = 4`, `n₂ = 12`. So the bound
cannot be proved as a sum of termwise nonnegative pieces; that route is closed. (An earlier draft
said −40; that was only the worst of a random sample.)
Heuristic cluster-star and cluster-tree searches found nothing above 5/3, and a four-point
inequality LP certificate is infeasible. My own independent search: 4000 random
hierarchical clusterings with optimally chosen weights reach only 1.5164
([`tree_random_search.py`](tree_random_search.py)), and a hill-climb over laminar families seeded
at the star — 8 restarts, 900 moves each, weights re-optimised exactly at every step — never
improves on exactly 5/3 and returns the star ([`tree_hillclimb.py`](tree_hillclimb.py)). So no
general tree bound exists. Treat "sup over trees = 5/3" as conjectural at n=2.

**The grid form (swarm m2, verified here).** There is exactly one unordered pair of
2-dimensional subspaces `U, V` of `M₂(F₂)` with `U ∩ V = 0` and `(U ∪ V)∖{0} = GL₂`; writing
`A = u + v` gives a bijection of the 16 matrices with a `4×4` grid, under which

    rank(A−B) = 1  ⟺  A and B differ in both row and column,
    rank(A−B) = 2  ⟺  A and B share a row or a column.

(Checked over all 120 pairs, 0 mismatches; my first count of "nine such pairs" was wrong — my
subspace list counted each subspace three times. There are 35 subspaces and one pair.) Hence, with
`T` the total of `d²` over all pairs and `R, C` the same-row and same-column totals,

    Q := 10S₁ − 9S₂ = 10T − 19(R + C),

so the tree bound is exactly `R + C ≤ (10/19)T`. The star sits on the boundary: `S₁ = 81`,
`S₂ = 90`, `T = 171`, and `R + C = 90 = (10/19)·171` exactly.

*Correction (found by two independent breakers in an adversarial run, and confirmed).* An earlier
draft of this file carried `2(10S₁ − 9S₂) = 10T − 19(R + C)`, with a factor 2 too many. The error
survived my own check because I verified it **at the star, where both sides are 0** — a check that
cannot detect a scale error. The identity above is the correct one and is verified on a random
metric with both sides equal to `251.4077…` and `2Q = 502.8…`.

In grid terms the extremiser is decoded: its three legs are the three colour classes of a
1-factorisation of a `K_{3,3}` inside the grid, and the other 7 cells are the centre. The
`K_{4,4}` analogue — four legs of size 4 — gives exactly `S₁ = S₂ = 192`, hence `R = 3/2`, and
`10S₁ − 9S₂ = 192 > 0`. So size 3 is special: it is the only leg size that puts the bound on its
boundary in this family.

**Two clean facts from the second run, both verified.**

1. *The weight matrix has three eigenvalues.* `c_xy = 10[rank 1] − 9[rank 2]` (zero diagonal) has
   spectrum **36 once, 28 nine times, −48 six times**, trace 0. So the entire negative part of the
   quadratic form lives in the 6-dimensional space of the `GL₂` characters — any obstruction is
   confined there.
2. *The Cauchy–Schwarz test, and exactly where it fails.* With `σ_ef = G(S_e,S_f)`,
   `ρ_ef = −σ_ef/√(Φ_eΦ_f)` and `u_e = λ_e√Φ_e`, Cauchy–Schwarz gives
   `Q ≥ Σ u_e²(1 − ρ_max(k−1))`. So `ρ_ef ≤ 1/(k−1)` for all pairs would prove the bound. It is
   **exactly tight at the star** (`ρ = 24/48 = 1/2`, `k = 3`), and it **fails for `k ≥ 4`**
   (`ρ = 0.75` on a 7-split family). The remaining difficulty is therefore precise: a proof must
   show that pairs with large `ρ` cannot all carry weight at once.

**Routes now excluded** (second run, 8 members; each checked by its author and, where cheap, by me):

| route | why it fails |
|---|---|
| per-edge / per-split certificates | a laminar pair gives `G(S,T)` as low as **−68** (exactly; exhaustively, at the nested pair `T = {9,11,13,15} ⊂ S = {0,2,4,6}ᶜ`, where `n₁ = 4`, `n₂ = 12`), so no sum of nonnegative per-edge terms exists — see [`cross_term.py`](cross_term.py) |
| pendant-edge induction | **not excluded — an earlier entry here was wrong.** The step needs `Q₀ ≥ T²/36` only when `T < 0`; the old number came from trees built on subsets of the points and from applying the test without that restriction. Corrected: over 3000 trees on all 16 points there are 49,402 collapses with `T < 0`, and the minimum of `36Q₀ − T²` among them is **+75,719** — the condition held in every case that bites. So this route is **open** and is the most classical of those left — see [`pendant_condition.py`](pendant_condition.py) |
| per-rectangle inequality in the grid | no constant works: at the star the rectangle ratios are 2, 3, 4, and over all four-point tree metrics the ratio is **unbounded** (two points coincident on one side of a long internal edge). The exact bookkeeping is `Σ_rect sides = 3S₂`, `Σ_rect diagonals = S₁`, so the bound is `Σ_rect(sides − 3·diagonals) ≤ S₁/3`, with equality at the star — see [`rectangles.py`](rectangles.py) |
| per-row, per-point forms | already fail **at the star itself** |
| starification of a branching tree | can increase `10S₁ − 9S₂` (by 20/261), so "flatten the tree" is not a reduction. **Disputed:** a second run reported "star ≤ original" over 200 tests, i.e. that starification *decreases* `Q`. The two cannot both hold; the difference must be in the operation (which splits are kept, which merged, how weights move), which neither submission defined precisely. Until one is given and matched against the 20/261 instance, neither claim is usable |
| tangent cone at the star | every direction is nonnegative: `10T₁ − 9T₂ ≥ 0` pointwise, second-order form `36I + W` copositive, all 1058 laminar 4th cuts give `≥ 0`, gradient 0 |
| Delsarte / rook-graph spectral | vacuous: a 2-class association scheme carries only `S₁` and `S₂`, so `tr(CZ) = 2(10S₁ − 9S₂)` is the trivial identity |
| point-set induction on subsets | the restricted inequality fails for subsets at every size 2–10 |
| Cauchy–Schwarz on `ρ_ef` | tight at the star (`1/2`, `k=3`) but false for `k ≥ 4` (`3/4`) |
| Schur / variable elimination | the correct condition is *piecewise* (`b·w' ≥ 0 ⟹ C ≥ 0`, `b·w' < 0 ⟹ AC ≥ (b·w')²`), not `AC − (b·w')² ≥ 0`; exact counterexample with pivots `90, 6804, −816480` and `m* = 26.03 > 0`. And `Φ_k G' − ggᵀ` is not PSD (`−8596.47`) |
| any pairwise-only argument | the star saturates `ρ_ef = 1/2 = 1/(k−1)` on **all three pairs at once**, so no argument built from two-split estimates can prove the bound — a `k`-wise inequality is required |

**The sharpest form: an eigenspace ratio.** Splitting `tr(LM)` over the character eigenspaces of
`L` and writing `E₉`, `E₆` for the traces of `M := 2WK − K∘K` on the nine rank-1 and six rank-2
character directions (`L` has eigenvalues `0, 8^{×9}, 84^{×6}` on them),

    Q = E₉ + (21/2)·E₆      (since 84/8 = 21/2),

so the tree bound is `E₉ ≥ (21/2)|E₆|` whenever `E₆ < 0`. **The star sits exactly at equality**:
`E₉ = 94.5`, `E₆ = −9`, ratio `10.5 = 21/2`, `Q = 0`. Verified as an identity on random laminar
families and at the star ([`eigenspace_split.py`](eigenspace_split.py)). This is the cleanest
statement of the problem: a laminar kernel may carry at most `1/10.5` as much rank-2 character
energy as rank-1 character energy, and the constant is attained. Every earlier form — cuts,
rectangles, coarea, the pendant step — is a route to that one ratio.

**A closed form for star (disjoint) families.** The characters `χ_M(x) = (−1)^{⟨M,x⟩}` diagonalise
`C` with eigenvalues `36` (trivial), `28` (nine of rank 1) and `−48` (six of rank 2), so
`c_xy = (1/16)Σ_M λ_Mχ_M(x)χ_M(y)`. With `α_S(M) = Σ_{x∈S}χ_M(x)`, any two sets satisfy
`Ψ(S,T) = (1/16)Σ_Mλ_Mα_S(M)α_T(M)`, and for a **disjoint** family (a star) collecting terms gives

    Q = Σ_e w_e²[ (9/2)|S_e|(8−|S_e|) − (1/8)Σ_{M≠0}λ_Mα_e(M)² ]
        + (1/16)Σ_M λ_M ( Σ_e w_eα_e(M) )².

Verified exactly at the star (`Q = 0, 144, 156` for three weight vectors) and against direct
computation on 500 random disjoint families with **zero** mismatches
([`star_closed_form.py`](star_closed_form.py)). Note the baseline `(9/2)|S|(8−|S|)`: positive
exactly when every block has at most 8 points, and at the three-line star it is exactly cancelled
by the six rank-2 characters. This is the analytic handle for the star case; for **nested**
families the corresponding character sums do not add, which is precisely where the difficulty
sits.

**The coarea identity (verified).** Let `P, P'` be independent uniform points of the tree, `L` its
total length, `A_P` the component of `T∖P` not containing `P'`, `C_P'` likewise, and
`σ(A,C) = Σ_{x∈A, y∈C} c_xy` with `c = 10[rank 1] − 9[rank 2]`. Then

    Q = L² · E[σ(A_P, C_P')],

with the exact expectation `E[σ] = (1/L²)[Σ_e w_e²Φ_e + Σ_{e≠f} w_e w_f σ(A_e, A_f)]` — which is
the cut identity in probabilistic dress: for `e = f` the two orders of the two points give
`σ = Φ_e`, and for `e ≠ f` the side of `e` holding `f` is fixed, so `σ` is constant on the
rectangle. At the star this reads: `σ = −24` when `P, P'` are in different legs (probability 2/3)
and `σ = +48` in the same leg (1/3), so `E[σ] = 0 = Q/L²`. **A proof has to reproduce that
compensation: the good event carries twice the magnitude at half the probability.** (An earlier
Monte Carlo of mine reported a ratio of 1.07–1.26 here; the bug was mine, in the same-edge case,
and I withdraw it.)

At the star the elimination runs `48 → 1728(w₂−w₃)² → 0`: the second pivot is zero, the kernel, so
the star is on the boundary of the piecewise criterion too.

**The cleanest remaining formulation.** The 16 matrices are the edges of `K_{4,4}` (the grid is the
line graph `L(K_{4,4})`): rank-2 pairs are **adjacent** edges (48), rank-1 pairs are **disjoint**
edges (72). So the question is

    Σ_{disjoint edge pairs} d² ≥ (9/10) · Σ_{adjacent edge pairs} d²   for every tree metric on E(K_{4,4}),

an edge-isoperimetric statement, extremal at the 1-factorisation of a `K_{3,3}` inside `K_{4,4}`.
That is the framing I would give a third run.

**Summary of the two runs.** Thirteen directions registered, none accepted, no proof and no
counterexample. What is settled: the extremiser (the `K_{3,3}` 1-factorisation, exactly on the
boundary, with the `2:1` coarea balance and the elimination `48 → 1728 → 0`); the reformulations
(grid, rook graph, `K_{4,4}` edges, cuts, coarea); the spectrum; and eleven routes excluded for
specific, checked reasons. What is not: the inequality itself. The evidence that (Q) is true is
now very strong and completely non-deductive.

**Claimed proofs that fail.** Three submissions claimed to settle the bound; each is a correct
reformulation followed by a step that assumes it is closer to an inequality than it is. See
[`claimed_proofs.md`](claimed_proofs.md) for the claims and the exact failing step. One by-product
is worth keeping: over laminar families of size 6–20 the Gram matrix had at most **3** negative
eigenvalues, against **14** for 40 arbitrary splits, so a sparse-certificate lemma for laminar
families may be the natural repair of the "$k\le5$" attempt.

**Where a proof has to go, and where the two obvious routes die.**

1. *No per-edge certificate.* With `G(S,T) = 10 n₁(S,T) − 9 n₂(S,T)` (`n_r` = rank-`r` pairs
   separated by both splits), a tree gives `10S₁ − 9S₂ = Σ_{e,f} l_e l_f G(S_e,S_f)`. Single
   splits have `G(S,S) ≥ 24`, but the cross terms are genuinely negative: one nested pair gives
   `10n₁ − 9n₂ = −40`. So the form is not a sum of nonnegative per-edge pieces, and no
   termwise sum-of-squares certificate can exist. Any proof must use the laminar family globally.
2. *The one-point induction is OPEN, not closed — and this entry was wrong once already.* Fix a matrix `A` at
   distance `l` from an attachment point `p` of a tree on the other 15. Then exactly
   `10S₁ − 9S₂ = Q₀ + 2Tl + 36l²`, with `Q₀` the value when `A` is collapsed onto `p`,
   `T = Σ_B w(A,B) d(p,B)`, `w = +10` on rank-1 and `−9` on rank-2 pairs, and `36 = 10·9 − 9·6`
   (every matrix has exactly 9 rank-1 and 6 rank-2 partners). So `Q ≥ 0` for all `l ≥ 0` iff
   `Q₀ ≥ T²/36`, but **only when `T < 0`** (for `T ≥ 0` the quadratic opens upwards and the
   condition is automatic). A first version of this entry claimed the condition fails in 2343 of
   6000 tests; both the trees and the test were wrong — the trees were built on random *subsets*
   of the 16 matrices, and cases with `T > 0` were counted as failures (the star's unrestricted
   minimum of `36Q₀ − T²` is `−8100` at `T = +90`, which is harmless). Corrected
   ([`pendant_condition.py`](pendant_condition.py)): over 3000 trees on all 16 points, of the
   49,402 collapses with `T < 0` the minimum of `36Q₀ − T²` is **+75,719**. No failure. So the
   induction is a live route, needing the statement

       for every tree, every matrix `A` and every point `p` of it,  `Q(A moved onto p) ≥ T(A,p)²/36` whenever `T(A,p) < 0`,

   a strict strengthening of the conjecture which implies it by induction on the number of
   distinct locations. Nothing here proves that strengthening.
3. *Dead ends, now excluded* (m2, checked where cheap): a per-rectangle inequality
   `3·(four sides) ≤ 10·(two diagonals)` fails on 3984 of 43200 rectangles; the per-point and
   per-row forms fail at the star itself; and starifying a branching tree can *increase*
   `10S₁ − 9S₂` (by 20/261), so "flatten the tree" is not a valid reduction.
4. *Wider searches.* 180k random disjoint-block (star) placements with weights optimised:
   best **1.6073** ([`tree_partition_search.py`](tree_partition_search.py)). Together with the
   random-tree and hill-climb results, every search lands at or below 5/3 with the star the
   only maximiser found.

**5/2 is exact for three-segment character products.** A placement whose three coordinates
are nonzero linear functionals `φ₁, φ₂, φ₃` of the matrix, with arbitrary nonnegative segment
lengths `w`, has `R ≤ 5/2`, and 5/2 is attained. With `G_r` the Gram matrix of the cut
indicators over the rank-`r` pairs, `R ≤ 5/2 ⟺ 5G₁ − 3G₂` copositive on the nonnegative
orthant. Checked exactly for all `C(15,3) = 455` triples: all copositive (vertices, edges and
interior stationary points handled exactly with `sympy`). For the maximising triple
`(ΣA, a₁₁, a₂₂)` at equal lengths,

    5G₁ − 3G₂ = 32·[[2,−1,−1],[−1,2,−1],[−1,−1,2]] = 32[(a−b)² + (b−c)² + (c−a)²],

an explicit sum-of-squares certificate, so `5/2` is the supremum in this class, not just a value.

**Size 3 is not what the note says either.** The flat value there is 3/2 (exact, above), and a
*tree* already beats it: pull the n=2 star back along the projection to the upper-left 2×2 minor
(cluster sizes 224, 96, 96, 96). Exact enumeration gives 12544 rank-1 pairs with squared-distance
sum 10368 and 75264 rank-2 pairs with sum 97920, so the means are 81/98 and 255/196 and

    R = 85/54 = 1.574074…  >  3/2.

So "no tree placement beat the flat 7/4" fails twice: the flat value is 3/2, and a tree exceeds it.

## Round: the paper restructured, and two more six-vertex shapes closed

**Every number in the note is now recomputed by one entry point.** `verify_paper_claims.py` checks,
exactly: the pair and matrix counts; the uniqueness of the grid `U = {0,6,11,13}`, `V = {0,7,9,14}`;
the grid/rank equivalence on all 120 pairs; the four closed forms of `Φ` and its range on all 65,534
nontrivial splits; `charpoly(L) = t(t−84)⁶(t−8)⁹`; `Q = 10T − 19(R+C)` on random rational trees; the
five ratio instances; the two-cut witness; the Walsh form. First run found **one defect in the note**
and four bugs in the checker itself (a `Fraction` truncated by `int()`, a list-of-lists indexed as
`D[i,j]`, the trivial split included in the `Φ` range, and the star's centre indexed as block 3).

**`Φ` has 40 distinct values on the nontrivial splits, not 41.** The 41st is the trivial split, whose
`Φ` is 0 — so the old sentence contradicted itself twice over, since it also claimed `min Φ = 24`.
`Φ ≥ 24` itself is right: minimum 24, on 48 splits (24 up to complementation), maximum 336.

**The two-cut constant on the side that matters is 3/4, not 0.9723.** The exhaustive search over all
`3^16` assignments gives `max (|Ψ|/√(ΦΦ'))² = 121/128`, i.e. the ratio `11/(8√2) = 0.97227`, and that
maximum is attained with `Ψ = +198`; a positive cross term never endangers copositivity. Restricted to `Ψ < 0` the maximum is exactly `3/4`
(`Φ = 36, 144`, `Ψ = −54`), and `3/4` is also the sharp constant for nested pairs, where
`G(S,T) = Φ(S) − G(S,T∖S)`.

**The matching lemma, and what it closes.** If some signing leaves the *active negative* pairs a
matching, then `Q ≥ 0`: the active part dominates `ΣΦ_e w_e² − 2Σ|G_ef|w_ew_f`, which splits over the
matching, and every matched pair is nonnegative by the `3/4` bound. Classifying all 1024 negative sets
for every rooted tree shape with at most six vertices: the paths, `K_{1,3}`, `K_{1,4}`, the `T`, the
**double star** and **arms (1,1,3)** have **zero** residuals; `K_{1,5}` has 26 (15 of size 8, 10 of
size 9, one of size 10); arms (1,2,2) has 12; arms (1,1,1,2) has 8. So the double star and arms
(1,1,3) are **proved** — folding plus the lemma, no enumeration over placements — which retires the
two `6^16` enumerations that nobody had re-run.

**`K_{1,5}` is closed.** The negative graph on the five leaves is settled by: disconnected (components
have at most four legs); connected bipartite (folding); connected non-bipartite (an odd cycle is a
triangle, or a `C₅`, and triangle-free forces exactly `C₅`). Boundary faces contract to at most five
vertices, so only the interior remains, where a negative minimum needs `Gw = λ𝟏`, `λ = Q < 0`. Two
independent implementations enumerated the two sectors — 28,503,536 triangle-sector and 4,955,328
`C₅` bordered systems, `33,458,864` in total, all nonsingular, none with `w > 0` and `λ < 0` — and
both were re-run here to identical counts (`certificates/k15/`). The enumeration leaves the **centre
fibre free to be empty**, which is what makes it "every map" and not "every surjective map".

**The trap: an unlabelled vertex of degree ≥ 3 does not contract.** Only a degree-2 vertex can be
suppressed. Two independent submissions closed arms (1,1,1,2) by enumerating surjective placements
and dismissing the rest as "at most five image points"; that is wrong for its degree-4 centre, where
the minimal subtree still has six vertices — and no 4-legged star realises the empty-centre metric.

**arms (1,1,1,2): surjective placements closed, empty centre open.** `762,737,095` canonical
surjective placements modulo 432 symmetries (Burnside-confirmed independently); `750,818,561` closed
by folding; of the `11,918,534` left, 2 bordered systems are inconsistent and none of the rest has a
solution with all five weights positive and `λ < 0` (`certificates/arms1112/`, re-run here to the same
numbers). The empty-centre case is not covered by that certificate and has no proof: sampling 3,000
such placements, minimising `Q` exactly over every face of the simplex, gives a smallest value of
`1168/195 ≈ 5.99` — no counterexample, no proof.

**Both open shapes do resist the matching lemma, with witnesses.** arms (1,1,1,2): `a = {5,6,7}`,
`b = {3,11,14}`, `c = {13}`, `x = {0,8,10}`, `y = {0}`, `Φ = (48,86,36,48,36)`, 8 negatives, the set
itself residual. arms (1,2,2): `a = {5,8,9,11,13}`, `u·b = {4,6,14}`, `b = {14}`, `u·c = {0,2,3}`,
`c = {0,3}`, `Φ = (94,48,36,48,52)`, also residual. A printed witness for arms (1,1,1,2) in one swarm
report does **not** reproduce: its remainder overlaps its own `a`-block and recomputing gives five
negatives, not eight — its `Φ` vector is the one above, so the conclusion was right and the
transcription wrong.

**The Walsh form is a theorem, not a caveat.** `C` is a Cayley matrix on `F₂⁴`, with eigenvalues 36 on
constants, 28 on the nine rank-1 characters and −48 on the six rank-2 ones; so
`Q = E₉ + (21/2)E₆` with `E_r = (1/16)Σ_{rank M = r} χ_Mᵀ(2WK − K∘K)χ_M`, checked exactly on 40 random
rational trees and at the star, where `E₉ = 189/2`, `E₆ = −9`, hence `E₉ = 10.5|E₆|` and `Q = 0`.

**A fourth closed form for `Φ`:** `Φ(U) = 9m(m+3) − 38e₁(U)` with `e₁` the rank-1 pairs *inside* `U`,
from `n₁ = 9m − 2e₁`. Checked on all splits.

**arms (1,1,1,2) is closed too — its empty centre is a separate family, enumerated.** After the
rejection for that exact gap, the empty-centre case was enumerated with the same bordered-KKT test,
the centre label forbidden and cell 0 normalised to a leaf (144 residual symmetries): `15,636`
canonical first blocks, `184,267,304` canonical placements, `183,370,453` closed by folding, `896,851`
bordered systems, **none singular and none with `w > 0` and `λ < 0`**. Re-run here from source in
28.8 s with identical counts. With the surjective family (`762,737,095` placements, `11,918,534`
systems, none negative) and the contractible cases, `Q ≥ 0` for every placement into arms (1,1,1,2).
So five of the six six-vertex shapes are proved, and arms (1,2,2) is the last one open.

**K_{1,5} now has a second and simpler proof — a count.** The 26 residuals of that pattern all need at
least 8 negative pairs, so it suffices that no placement puts 8 among the five blocks. The count is
elementary (`19e₁(X,Y) < 9|X||Y|`) and, with the empty centre included in the budgets, covers every
map: `1,267,923,109` five-tuples, `145,152` of them with an empty centre, histogram `k = 5:
1,026,077,928`, `k = 6: 222,762,301`, `k = 7: 19,082,880`, none with 8 or more, maximum exactly 7.
Re-run here single-threaded in 5 m 14 s. So the shape has two independent proofs: this one and the
bordered-KKT certificate, and the count is by far the shorter to check.

**arms (1,2,2) is closed. Every tree with at most six vertices is now proved.** The last shape is the
one where both cheap instruments fail — 12 residual negative sets per rooting, realizable — so it took
the full bordered-KKT treatment over an enumeration that places **no** restriction on the fibres:
`22,781,583,457` candidates up to the 1152 rank-preserving affine permutations, of which folding closes
`22,706,476,973`, positive definiteness `54,938,987`, a nonsingular bordered system with no negative
solution `10,404,655`, a zero row `4,910,985`, and `4,851,857` go to the singular follow-up; the five
categories sum to the total exactly and there are **0** negative nonsingular solutions. The singular
occurrences deduplicate to `134,605` Grams: 1 inconsistent, `116,863` with `λ > 0`, 5 with `λ = 0`, and
`17,736` with `λ < 0`, each of which exact rational Fourier–Motzkin elimination proves has **no**
strictly positive member. Re-run here end to end: every count and the Fourier–Motzkin pass reproduce.

The reason this shape closed after three earlier submissions on other shapes were rejected is the same
reason in each case: **no nonemptiness restriction**, so an empty centre is enumerated rather than
argued away. With boundary faces contracting every edge to at most five vertices, the theorem now reads
`Q ≥ 0` for every tree with at most six vertices, unconditionally.

**arms (1,2,2) has a second proof, and the two share no count.** Where the first enumerates all
`22,781,583,457` candidates for the price of a coarser orbit reduction, the second splits on whether
the centre is occupied — `2,286,045,003` canonical orbits with it occupied, `184,186,477` with it
empty, both equal to independent Burnside counts over the `144` actions — and then runs folding and
`11,219,284` bordered systems (`11,219,271` unique, each back-substituted row by row into
`Bw = λ𝟏, 𝟏'w = 1`; 13 inconsistent; no consistent singular family). Re-run here in 3 m 04 s. That
proof also states the degree-3 trap in its own words before enumerating the case, which is the right
order to do it in.
