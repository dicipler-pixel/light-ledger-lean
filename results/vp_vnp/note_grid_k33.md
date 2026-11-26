# The sixteen-matrix test: a ratio bound for tree metrics

**Abstract.** Let `S = M₂(F₂)` and `d(A,B) = rank(A−B)`. For a placement of the sixteen matrices into
a metric space let `R` be the mean of `d²` over the 48 pairs of rank 2 divided by its mean over the 72
pairs of rank 1. We conjecture `R ≤ 5/3` for every **tree** metric, with equality at a three-legged
star, and prove it for **every tree with at most six vertices** — all paths, all trees with at most
five vertices, and all six shapes a tree on six vertices can have. What remains open is the
conjecture in general. The machinery is a grid
structure on `M₂(F₂)` — one complementary pair of 2-dimensional subspaces — which turns the problem
into a statement about a 4×4 array, a cut functional `Φ ≥ 24`, a folding identity that reduces the
conjecture to a choice of signs, a matching lemma, and an exact bordered-KKT criterion for what is
left. The same ratio is exactly `3/2` for Euclidean space, `5/2` for three segment coordinates and `4`
for all metric spaces, so the tree value, if the conjecture holds, lies strictly between the first two.

**Status.** The bound is a **conjecture**. It is proved for every path and for every tree with at
most five vertices. At six vertices, all six shapes are proved: P₆ by the path argument, the double
star and arms `(1,1,3)` by folding plus the matching lemma, and `K_{1,5}`, arms `(1,1,1,2)` and arms
`(1,2,2)` by folding plus an exact bordered-KKT certificate — the last over an enumeration that
places no restriction on the fibres. So the theorem holds for **every tree with at most six
vertices**, and what remains open is the conjecture in general. Nothing
here closes the general case, and this note says at each step which kind of evidence a statement has:
*proved*, *exhaustively enumerated* (a finite check, with the counts and the script), or
*verified at this revision* (recomputed by [`verify_paper_claims.py`](verify_paper_claims.py), whose
output is cited as ✓).

The working record — the order things were found in, the errors and their corrections — is
[`check.md`](check.md). This note states; that one narrates.

## 1. The test

Let `S = M₂(F₂)`, the sixteen 2×2 matrices over `F₂`, indexed by their bits:

    x = 8·a₁₁ + 4·a₁₂ + 2·a₂₁ + a₂₂        (so bit 3 is a₁₁ and bit 0 is a₂₂).

This is the convention of [`results/formal/VpVnp.lean`](../formal/VpVnp.lean), which machine-checks
(§9). For `A, B ∈ S` let `d(A,B) = rank(A−B)` over `F₂`, in `{0,1,2}`. There are **72** unordered
pairs of rank 1 and **48** of rank 2 ✓ (nine matrices of rank 1 and six of rank 2 ✓).

For any map `x: S → X` into a metric space, put

    R(x) = [ mean over rank-2 pairs of d(x_A,x_B)² ] / [ mean over rank-1 pairs of d(x_A,x_B)² ]
         = (S₂/48) / (S₁/72),      S_k = sum of d² over the rank-k pairs,

and for a tree-shaped `X` with edge lengths `w ≥ 0` write `Q = 10·S₁ − 9·S₂`, so that

    R ≤ 5/3   ⟺   Q ≥ 0.

**Conjecture.** For every finite tree `T` with nonnegative edge lengths and every map `x: S → T`,

    R(x) ≤ 5/3,

with equality exactly at the equal-legged three-legged star of §3.

Equivalently, in any of the forms used below: `10S₁ ≥ 9S₂`; `R + C ≤ (10/19)T` in the grid of §2;
or, on the edges of `K_{4,4}`, the total of `d²` over disjoint edge pairs is at least `9/10` of the
total over adjacent pairs.

The statement needs two side conditions, which earlier drafts omitted: `S₁ > 0` (if every rank-1
pair is at distance zero then every pair is, since each matrix has nine rank-1 partners and the
rank-1 graph is connected, so `R` is `0/0` rather than infinite), and "a nonnegative combination of
cuts from a laminar family" means a **rooted** family of sets — a tree together with a choice of
root, not an unrooted tree.

## 2. The grid, and the test without matrices

**Proved.** Of the 35 two-dimensional subspaces of `M₂(F₂)` there is exactly **one** unordered pair
`U, V` with `U ∩ V = 0` and `(U ∪ V) ∖ {0} = GL₂(F₂)` ✓:

    U = {0, 6, 11, 13},      V = {0, 7, 9, 14}.

Every matrix is uniquely `u + v` with `u ∈ U, v ∈ V`, so the sixteen matrices sit in a **4×4 grid**,
and in that grid

    rank(A−B) = 1   ⟺   A and B differ in both row and column      (checked on all 120 pairs ✓)
    rank(A−B) = 2   ⟺   A and B share a row or a column.

So the rank-2 relation is the **rook graph** `L(K_{4,4})`: the sixteen matrices are the edges of
`K_{4,4}`, rank-2 pairs are adjacent edges (48) and rank-1 pairs are disjoint edges (72).

The notebook lists `bit layout i//4, i%4` as a trap: that encoding is **not** this grid, and a check
written against it silently proves nothing.

**Consequence (proved).** With `T` the total of `d²` over all 120 pairs and `R`, `C` the same-row and
same-column totals (all sums over unordered pairs, so `T = S₁ + S₂` and `R + C = S₂`),

    Q = 10S₁ − 9S₂ = 10T − 19(R + C)      (checked on 40 random rational trees ✓)

so `R ≤ 5/3 ⟺ Q ≥ 0 ⟺ R + C ≤ (10/19)T`. The test is a statement about a 4×4 array and carries no
matrices at all. Every earlier route used the splits one or two at a time; this uses the array.

## 3. The extremiser

**Exact** ✓. Put the seven matrices of rank ≠ 1 at one centre and, for each nonzero *column* vector,
the three rank-1 matrices `uvᵀ` with that column at one point at distance `L` from the centre. Then

    S₁ = 81L²,  S₂ = 90L²,  Q = 0,  R = 5/3,

and the configuration sits **on** the boundary: `R + C = 90 = (10/19)·171` exactly.

In grid language the three legs are the three colour classes of a **1-factorisation of a `K_{3,3}`**
inside the grid, and the centre is the complementary seven cells. The `K_{4,4}` analogue is not
extremal: four legs of size 4 give `S₁ = S₂ = 192`, hence `R = 3/2` and `Q = 192 > 0`. Leg size 3 is
what puts the bound on its boundary.

Two independent descriptions of why the equality is exact:

* *Cut form.* For a split `S` put `Φ(S) = 10n₁(S) − 9n₂(S)`, the rank-1 minus rank-2 pairs crossing
  `S` (§5.1). A leg split has `Φ = 48`, two distinct legs have `G = −24`, and the star's Gram is
  `48I − 24(J − I) = 72I − 24J`, so

      Q = Σ_{i,j} w_i w_j G_ij = 48Σw_i² − 48Σ_{i<j} w_iw_j = 24Σ_{i<j}(w_i − w_j)²,

  zero exactly at equal legs. Eliminating one leg gives `48 → 1728(w₂ − w₃)² → 0`, the last pivot
  being the kernel.
* *Coarea form.* Let `P, P'` be independent uniform points of the tree, `A_P` the component of
  `T ∖ P` not containing `P'` and `C_{P'}` likewise. Then `Q = L²·E[σ(A_P,C_{P'})]` with
  `σ(A,C) = Σ_{x∈A,y∈C} c_xy`, `c = 10[rank 1] − 9[rank 2]`. At the star `σ = −24` when `P, P'`
  fall in different legs (probability `2/3`) and `σ = +48` in the same leg (`1/3`): the expectation
  vanishes because the good event carries twice the magnitude at half the probability.

## 4. What is proved: every tree with at most five vertices

Throughout, `n` is the number of **vertices** of the tree. (The working record counts **edges** and
calls that `k`, so its `k = 4` is this note's `n = 5`; the two differ by one.)

### 4.1 Paths, with any number of vertices

**Theorem.** `Q ≥ 0` for every map of the sixteen matrices onto the vertices of a path, with any
nonnegative edge lengths.

*Proof.* All splits of a path are nested, so `d(x,y) = |p_x − p_y|` with `p` the arc-length
coordinate, and

    Q = Σ_{x<y} c_xy (p_x − p_y)² = ⟨p, Lp⟩,     L = 36I − C.

Every row of `C` sums to `10·9 − 9·6 = 36` ✓, so `L·1 = 0`, and

    charpoly(L) = t·(t − 84)⁶·(t − 8)⁹ ✓,     spectrum 0, 8^{×9}, 84^{×6},

so `L ⪰ 0` and `Q ≥ 0` for **every** real `p`, with equality exactly on the constants. One line, no
enumeration. ∎

### 4.2 Four vertices

There are two shapes, `P₄` and the three-legged star `K_{1,3}`; the path is §4.1.

**The three-legged star.** `Q` is a quadratic form in three variables, and copositivity is decided on
the faces of the simplex.

* *Boundary* (a leg of length zero): `Φ(S) ≥ 24` on every nontrivial split ✓, in particular positive.
* *Edges* (two legs): the two-cut bound `|Ψ| ≤ 0.9723·√(ΦΦ') < √(ΦΦ')`, §5.2.
* *Interior*: `∇Q = 0` with `Gw = λ𝟏` forces `w = v/σ`, `λ = Δ/σ` with `v = adj(G)𝟏`,
  `σ = Σv`. Enumerated exhaustively over the `42,915,650` ordered disjoint leg pairs and
  `11,304,752` interior tests: no negative value, the only singular Gram being
  `48I − 24(J − I) = 72I − 24J = 24Σ(w_i − w_j)²`, which is positive semidefinite outright.
  Certificate in [`star_certificate/`](star_certificate/).

### 4.3 Five vertices

A tree with five vertices is a path, `K_{1,4}`, or the `T` (arms `1,1,2`).

* **`K_{1,4}`.** Compare with the path energy at positions `s_iwᵢ`: `Q = Q_line + 4Σ_{s_i=s_j} g_ij
  w_iw_j`. If the graph of negative `g_ij` is bipartite, take its two parts as the signs and every
  surviving term is `≥ 0`; if it is disconnected, its components are face instances; if it is
  connected and non-bipartite it is a paw, a diamond or a `K₄`, enumerated exhaustively
  (`1,571,432` configurations, `677,240` interior stationary points, all positive).
* **The `T`.** Line positions `a+b, b, 0, −c, −d` reproduce every distance except `C–D`, giving
  `Q_T = ⟨p,Lp⟩ + 4cd·H(C,D)` and a second identity that between them leave three finite kinds,
  enumerated over `92,668,704` configurations with `17,155,536` interior stationary points, all
  positive. The `576` singular cases are two rank-3 Grams whose adjugate has a zero entry, so no
  interior stationary point exists; the Grams are positive semidefinite outright, with eigenvalues
  `0, 72, 54 ± 2√177`, which closes the face rather than merely excluding an interior point.

**Theorem.** `Q ≥ 0` for every tree with at most five vertices, unconditionally. Hence any
counterexample to the conjecture needs **at least six vertices** — five edges.

One case needs a word, because it is the trap that costs submissions at six vertices (§6.4): an empty
fibre at a vertex of degree `≥ 3` does not contract. In these two shapes that means the centre of
`K_{1,4}` (degree 4) and the centre of the `T` (degree 3), and both enumerations must include it. They
do — the independent audit records "every centre block, including the empty one" for `K_{1,4}`, and
enumerates "every subset `A` of `B`, including `0`" for the `T`
([`audit_k5/`](audit_k5/k5_audit.md)) — but an enumeration that quietly required all five fibres
nonempty would be a proof of a strictly weaker statement.

**An independent exact rerun.** [`audit_k5/`](audit_k5/k5_audit.md) re-derives this from scratch with
integer and rational arithmetic only: the four-vertex star certificate re-run (42,915,650 ordered cut
pairs, 1,779,744 negative pairs, 11,304,752 three-cut interior tests, 192 singular cases, no negative
value, `PASS`), and fresh enumerations of `K_{1,4}` and the `T` in which every candidate's bordered
KKT system is solved by 64-bit Bareiss determinants, so no float enters a decision. Its counts are not
directly comparable with the ones above — it keeps triangle multiplicities rather than quotienting by
graph isomorphism — which is exactly the convention warning repeated below. It also records a defect
in `small_trees.py`, an early sampling script: a binary face was tested only at equal weights, whereas
unequal diagonal entries need `G_ij² ≤ G_iiG_jj` when `G_ij < 0`. The certificate above uses the
correct test, so the theorem is unaffected; the sampling script should not be cited.

*On the counts.* Six independent runs confirm the five-vertex case and quote different numbers,
which is a counting convention and not a disagreement: the star is `1,571,432` residual
configurations with `677,240` interior tests and no singular Gram in every run; the `T` is
`92,668,704` configurations and `17,155,536` interior tests when duplicates across the three kinds
are removed, `93,093,408` when empty centres are included, and `109,864,368` incidences with
duplicates retained; the singular records are `576` (two rank-3 Grams, 288 each) or `2,304` when
counted per ordered triple. Anyone comparing these figures should compare the conventions first.

## 5. The machinery

### 5.1 The cut form, and `Φ`

For a split `A | Aᶜ` put

    Φ(A) = 10·#{rank-1 pairs crossing} − 9·#{rank-2 pairs crossing}.

Writing `m = |A|`, `n₁`, `n₂` for the crossing counts (so `n₁ + n₂ = m(16−m)`), these exact forms
hold on every split ✓:

    Φ(A) = 10m(16−m) − 19n₂(A) = 10n₁(A) − 9m(16−m) = 19n₁(A) − 9n₂(A)
         = 9m(m+3) − 38e₁(A) = 640 − (5/2)(16−2m)² − (19/2)·Σ_{v rank 2} |A △ (A+v)|,

where `e₁(A)` is the number of rank-1 pairs **inside** `A` (the fourth form follows from
`n₁ = 9m − 2e₁`, since every matrix has nine rank-1 partners).

Over the `65,534` nontrivial splits `Φ` takes **40** distinct values (41 if the trivial split `A = S`
is counted, its `Φ` being 0), with minimum **24** attained on 48 splits — 24 up to complementation —
and maximum **336** ✓.

For two splits, `G(S,T)` counts the pairs separated by both, and

    2G(S,T) = Φ(S) + Φ(T) − Φ(S△T),        Q = Σ_{e,f} w_e w_f G(S_e, S_f).

### 5.2 The two-cut bound

For disjoint splits the form is `w_S²Φ(S) + 2w_Sw_TΨ(S,T) + w_T²Φ(T)`, so copositivity is the single
inequality `|Ψ| ≤ √(ΦΦ')`, and the sharp constant is

    max |Ψ|/√(Φ(A)Φ(B)) = 11/(8√2) = 0.9722718…  ✓

at `A = {0,3,4,6,8,9,13,14,15}`, `B = {1,2,5,7,10,11}`, where `Ψ = 198`, `Φ(A) = 288`, `Φ(B) = 144`
and `Ψ²/(ΦΦ') = 121/128`; the margin at that pair is `144√2 − 198 = 5.6468`. This is now an
exhaustive computation rather than an asserted one: [`two_cut_exhaustive.py`](two_cut_exhaustive.py)
searches all `3^16 = 43,046,721` assignments of each matrix to `A`, to `B`, or to the rest, using the
identity `2Ψ(A,B) = Φ(A) + Φ(B) − Φ(A∪B)`, and finds the maximum `121/128` exactly, attained at that
pair (masks `0xe359`, `0x0ca6`) and at its images under the grid's symmetries — no pair reaches 1.
The signed minimum is
`−3/4`, at `A = {5}`, `B = {2,3,8,11,12,14}` — a pair that **needs `Φ(B) = 144`**, which is what
retires the "`Φ ≤ 48`" route. [`two_cut.py`](two_cut.py) is the earlier hill-climb, which once
reported the wrong constant `0.9455` from a bad seed.

**The side that matters is sharper.** `|Ψ|` attains `0.9723` only with `Ψ > 0` (`Ψ = +198` at the
witness above), and a positive cross term never endangers copositivity. Restricting to `Ψ < 0` — the
only case a certificate has to handle — the sharp constant is **`3/4`**, not `0.9723`:

    max (−Ψ)/√(Φ(A)Φ(B)) = 3/4,   attained at Φ(A) = 36, Φ(B) = 144, Ψ = −54,

and `3/4` is also the sharp constant for **nested** pairs, where `G(S,T) = Φ(S) − G(S,T∖S)` puts a
nested pair in bijection with a disjoint one. Both regimes are checked exhaustively over all `3^16`
assignments by [`two_cut_exhaustive.py`](two_cut_exhaustive.py). This is the bound the matching
lemma (§5.8) consumes, and it is comfortably below 1.

### 5.3 Folding: the conjecture becomes a sign choice

Root the tree, put a sign `s_e ∈ {±1}` on each edge and let `p_x` be the signed walk from the root.
Then for **every** tree, signing, length vector and map,

    Q = ⟨p, Lp⟩ + 4·Σ_{active {e,f}} G(S_e,S_f) w_e w_f,

where `{e,f}` is **active** exactly when the splits are nested and `s_e ≠ s_f`, or disjoint and
`s_e = s_f`, with no diagonal terms. Since `L ⪰ 0`:

> `Q ≥ 0` whenever the active part `Σ_{active} G(S_e,S_f) w_ew_f` is nonnegative on the orthant.

Verified to `1.5×10⁻¹⁵` on 200 random cases each for trees with 4, 5, 6 and 7 vertices. An earlier
draft of this lemma, with a sign free on every edge, is **false** — [`folding_lemma.py`](folding_lemma.py)
exhibits the failure.

A negative entry `G(S_e,S_f) < 0` is made inactive under exactly one condition: nested needs an
**equality** `s_e = s_f`; disjoint needs an **inequality** `s_e ≠ s_f`. So the system is satisfiable
iff the resulting signed graph has no contradictory cycle — a union-find with parity, linear time.
**If it is satisfiable, every negative entry is inactive, the active part is a sum of nonnegative
terms, and `Q ≥ 0` outright.** The entire remaining difficulty is the unsatisfiable case.

And the folding bound is exactly as strong as satisfiability, no stronger: the correction has **no
diagonal terms**, and a symmetric form with zero diagonal is copositive iff every off-diagonal entry
is nonnegative. Hence

    folding proves Q ≥ 0  ⟺  some signing makes every active entry nonnegative
                           ⟺  every negative entry is made inactive  ⟺  satisfiable.

Frustration is therefore not one obstruction among several but the **exact boundary of the method**.
Measured on the five-legged star over 20,000 random maps: 17,490 have a negative pair and `374`
(2.1% of those, 1.9% of all) are frustrated — folding disposes of 98% of the space cheaply, and the
whole difficulty is that residue.

### 5.4 The vertex-slide lemma

Let `U` be a degree-2 vertex with neighbours `R` (edge `d`) and `V` (edge `e`), `t = d+e`, `s = e/t`,
and let `A`, `B` be the values of `Q` when `U` is contracted onto `R`, respectively `V`. Then

    Q(s) = (1−s)A + sB − t²H(U)·s(1−s),      H(U) = Φ(rest) − 2G(rest,S_V) + Φ(S_V),

and, with `A, B ≥ 0`,

    Q ≥ 0 for every slide  ⟺  t²H(U) ≤ A + B + 2√(AB),

with the exact certificate `t²Q = (d√A − e√B)² + de(A + B + 2√(AB) − C)`. Note `H(U)` is the Gram
of the **difference** of the two splits at `U`; taking it as the single entry `G(S_V, rest)` fails by
40%. Verified to `6.5×10⁻¹⁶` on 300 random maps, and the criterion and certificate with zero
mismatches in 4,000 random trials ([`vertex_slide.py`](vertex_slide.py)). Since the five-vertex
theorem gives `A, B ≥ 0` unconditionally, any six-vertex shape with a degree-2 vertex reduces to one
scalar inequality: that covers arms `(1,1,1,2)`, `(1,1,3)` and `(1,2,2)`.

### 5.5 Almost-additivity: the bound as one inequality for one function

With `W = Σ_e w_e` and `A_e` the split of edge `e`, the symmetric-difference identity gives

    Q = W·Σ_e w_e Φ(A_e) − Σ_{e<f} w_e w_f Φ(A_e △ A_f),

so the conjecture is **exactly**

    Σ_{e<f} w_e w_f Φ(A_e △ A_f) ≤ W · Σ_e w_e Φ(A_e)   for every laminar family and every w ≥ 0,

an almost-additivity inequality for one explicit integer function on the `2^15` splits. Verified to
`9.4×10⁻¹⁶` on 400 random trees ([`almost_additivity.py`](almost_additivity.py)). The smallest slack
per shape, exact, smallest first: double star `24/187`, arms `(1,2,2)` `40/33`, arms `(1,1,3)`
`622605/296372`, arms `(1,1,1,2)` `2585/971`, `K_{1,5}` `24/7`, `P₆` `672/107`. The double star is
the tightest configuration in the family with all weights and fibres nonzero, so any proof must have
slack there.

### 5.6 Two cones, and the shortcut that fails

Write `C` for the 16×16 weight matrix `c_xy`, `W` for the total length, `D = (d_xy)` and
`K := W·J − 2D`. Then

1. `K = Σ_e w_e σ_eσ_eᵀ ⪰ 0`, a sum of positive semidefinite rank-one terms — the classical
   statement that tree metrics are of negative type, in one line;
2. `Q = ¼[ W²A − W·tr(CK) + ½⟨C, K∘K⟩ ]` with `A = Σ_{x<y} c_xy = 288`, checked to `10⁻¹⁵` on 200
   random families and exactly at the star;
3. substituting `C = 36I − L`, `tr K = 16W`, `tr(K∘K) = 16W²`, the `W²` terms cancel
   (`288 − 576 + 288 = 0`) and

       Q = ⅛ ⟨ L , 2WK − K∘K ⟩ .

So the conjecture can be stated with no reference to trees: `⟨L, 2WK − K∘K⟩ ≥ 0` for every
`K = Σ_e w_eσ_eσ_eᵀ` with `w ≥ 0` on a laminar family, where `L ⪰ 0` has spectrum `0, 8^{×9}, 84^{×6}`
and `K ⪰ 0`.

**The shortcut that fails.** If `2WK − K∘K` were positive semidefinite the bound would be one line.
It is not: at the star its minimum eigenvalue is `−31.6`, and over 3,000 random laminar families it
was negative in 2,998, as low as `−287.1`. So no argument from `K ⪰ 0` alone can work, and a proof
must show the negative directions of `2WK − K∘K` are carried by the *small* eigenvalues of `L`.

### 5.7 The Walsh form: the sharpest statement

`C` is a Cayley matrix on the group `F₂⁴`, so the characters `χ_M(x) = (−1)^{M·x}` diagonalise it,
with `M·x` the trace pairing (bit `k` of `M` against bit `k` of `x`). Its eigenvalues are `36` on the
constants, `28` on the nine directions of rank 1 and `−48` on the six of rank 2 ✓ — which is the
spectrum of `L` in §4.1 read backwards. Applying that decomposition to `Q = ⅛⟨L, N⟩` of §5.6,

    Q = E₉ + (21/2)·E₆,      E_r = (1/16)·Σ_{rank M = r} χ_Mᵀ N χ_M,    N = 2WK − K∘K,

since `8/8 = 1` and `84/8 = 21/2`. Checked exactly on 40 random rational trees ✓ and at the star,
where `E₉ = 189/2 = 94.5`, `E₆ = −9`, so `E₉ = 10.5·|E₆|` and `Q = 0` ✓. The conjecture is therefore

    E₉ ≥ −(21/2)·E₆ ,

i.e. the rank-2 Walsh energy of a laminar kernel is at most `1/10.5` of its rank-1 Walsh energy when
it is negative. This is the sharpest form of the statement in this note, and it is where the
obstruction is visible: a proof has to bound `E₉` against `−E₆`, that is, show the negative rank-2
Fourier mass of `2WK − K∘K` is carried by the nine rank-1 directions.

Practical consequence: over random laminar families `E₆` was **never negative** — smallest `+16.0`
in the earlier run, `242` in this revision's 40 trials; the scale depends on the tree, the sign does
not — so the inequality is never actually tested by random sampling, the tight case living near the
star. Two runs totalling some 200,000 families found nothing for that reason and not because the
bound is easy. Absence of counterexamples in random search here is **no evidence at all**.

### 5.8 The matching lemma: a class strictly larger than "satisfiable"

Folding (§5.3) closes the satisfiable case and nothing more. There is a cheap extension that closes
more, and it only needs the *negative* side of the two-cut bound:

> **Lemma.** Fix a tree, a map, weights `w ≥ 0` and a signing. If the set of **active negative** pairs
> is a **matching** — no two of them sharing an edge — then `Q ≥ 0`.

*Proof.* The active part of the folding identity is `Σ_e Φ_e w_e² + 2Σ_{active} G_ef w_e w_f`. Dropping
the positive active pairs can only lower it, so

    active part ≥ Σ_e Φ_e w_e² − 2 Σ_{active negative} |G_ef| w_e w_f.

The active negatives being a matching, this splits over the matched pairs and the unmatched edges;
an unmatched edge contributes `Φ_e w_e² ≥ 0`, and a matched pair contributes
`Φ_e w_e² + Φ_f w_f² − 2|G_ef|w_e w_f ≥ 0` because `|G_ef| ≤ √(Φ_eΦ_f)` for laminar pairs — in fact
`|G_ef| ≤ (3/4)√(Φ_eΦ_f)` on the negative side (§5.2). ∎

So a configuration is closed if *some* signing makes its active negatives a matching. Call a negative
set **residual** when it is neither satisfiable nor matching-activatable; residual is the honest name
for "this method says nothing". The classification is purely combinatorial — it depends only on which
pairs of edges are nested, i.e. on the rooted tree shape — and
[`verify_matching_lemma.py`](verify_matching_lemma.py) enumerates it for every labelled tree with at
most six vertices and every rooting:

* the paths `P₂ … P₆`, `K_{1,3}`, `K_{1,4}`, the `T` and the **double star** have **zero** residuals,
  for every rooting — those shapes are closed by folding and this lemma alone, with no enumeration
  over placements at all;
* `K_{1,5}` has 26 residual negative sets, and **every one of them has at least 8 of the 10 pairs**;
* arms `(1,1,1,2)` and arms `(1,2,2)` have residuals too (smallest also 8 pairs), and for those two
  the residuals are *realizable*, so the lemma cannot close them.

That last bullet is why the matching lemma alone does not settle six vertices: for those two shapes a
placement exists whose negative set is residual, so the active part itself has to be shown copositive,
the criterion being copositivity of the `Z`-matrix `diag(Φ) − |G_H|` on the active negative graph `H`
rather than `H` being a matching. `K_{1,5}` and arms `(1,1,1,2)` were then closed by testing precisely
that criterion exhaustively (§6.1, §6.2); arms `(1,2,2)` has not been (§6.3).

## 6. Six vertices: all six shapes proved

A tree on six vertices is one of six shapes. Three of them are settled **without enumerating
placements** — P₆ by §4.1, and the double star and arms `(1,1,3)` by folding plus the matching lemma
(§5.8), whose residual classification comes out empty for those two shapes at every rooting.
`K_{1,5}` is proved by folding plus an exact bordered-KKT certificate over its two residual sectors
(§6.1), arms `(1,1,1,2)` by the same instrument applied to its two families (§6.2), and arms
`(1,2,2)` by it as well, over an enumeration that places no restriction on the fibres (§6.3). So
every tree on six vertices is settled, and with §4 the theorem holds for every tree with at most six
vertices.

| shape | status |
|---|---|
| `P₆` | **proved** — the path argument, §4.1 |
| double star `(3,3,1,1,1,1)` | **proved** — folding + matching lemma: zero residuals for every rooting ✓ |
| arms `(1,1,3)` | **proved** — the same: zero residuals for every rooting ✓ |
| `K_{1,5}` | **proved** — folding + an exact triangle/`C₅` KKT certificate, §6.1 |
| arms `(1,1,1,2)` | **proved** — folding + bordered-KKT certificate on both families, §6.2 |
| arms `(1,2,2)` | **proved** — folding + bordered-KKT over all placements, §6.3 |

The double-star and arms `(1,1,3)` entries replace what an earlier draft recorded as closed by
enumerating `10⁹`–`10¹⁰` representatives: those enumerations were run by swarm members and never
re-run here, and they are no longer needed. They are kept in §6.3 as an independent confirmation, not
as the proof.

### 6.1 `K_{1,5}`: closed

For `K_{1,5}` the five splits are the five leaf blocks, pairwise disjoint, so

    Q = Σ_i Φ(A_i) w_i² + 2 Σ_{i<j} G(A_i,A_j) w_i w_j,

and `G(A_i,A_j)` need not be negative. Let `Γ` be the graph on the five leaves with an edge `ij`
exactly when `G(A_i,A_j) < 0`. Then:

* `Γ` with no edges: every term of the form is nonnegative.
* `Γ` **disconnected**: cross-component entries are nonnegative, so it suffices to make each
  component-restricted form nonnegative, and setting all other weights to zero leaves a star with
  at most four legs — a tree with at most five vertices, §4.3.
* `Γ` **connected bipartite**: give opposite signs to its two colour classes. Every negative entry is
  a disjoint-pair entry, so all of them become inactive, and folding (§5.3) gives `Q ≥ 0`.
* `Γ` **connected non-bipartite**: it contains an odd cycle, which on five vertices is a triangle or
  a 5-cycle; in the triangle-free case any chord would create a triangle, so `Γ` is exactly `C₅`.

So only two sectors remain, and only in their interior: if some length is zero the tree contracts to
at most five vertices (§4.3), so a negative minimum would be attained at an interior point of the
simplex, where `Gw = λ𝟏` and `λ = Q < 0`. It is therefore enough that no Gram of either sector admits
a solution of the bordered system `B(G)(w,λ) = (0,𝟏)` with `w > 0` and `λ < 0`.

That is checked exhaustively ([`certificates/k15/`](certificates/k15/): `run_certificate.sh`,
`triangle_exact.cpp`, `c5_exact.cpp`, exact Bareiss elimination, no floating point; the same result
was reached independently by a second implementation, `run_k15_certificate.sh`, in the same folder):

    triangle sector:   141,568 triangles, 478,493,088 assignments, 28,503,536 with Γ connected,
                       every bordered system nonsingular, 0 with w > 0 and λ < 0
    C₅ sector:         4,955,328 placements, 4,955,328 systems, 0 with w > 0 and λ < 0

`33,458,864` nonsingular bordered systems in total, none with `w > 0` and `λ < 0`. The enumeration
takes all five leaf blocks nonempty — an empty leaf fibre is a contracted tree, §4.3 — and leaves the
**centre fibre free to be empty**, so an unlabelled centre is covered, which is what makes the
statement "every map onto `K_{1,5}`" rather than "every surjective map".

Re-run here: `FULL K_{1,5} CERTIFICATE: PASS` in 2 m 16 s, reproducing the counts above line for
line — and again from the archived copy in [`certificates/k15/`](certificates/k15/) in 1 m 21 s,
which compiles both programs from source, so the citation reproduces from `results/` alone.

**A second, independent route — and a much simpler one.** The 26 residuals of this pattern all have at
least 8 negative pairs (§5.8), so the shape closes as soon as no placement puts 8 negatives among the
five blocks. That count uses nothing but `19e₁(X,Y) < 9|X||Y|`: enumerate every 5-tuple of disjoint
nonempty blocks, with the remaining points free to occupy the centre or not. Re-run here:

    1,267,923,109 five-tuples (145,152 of them with an empty centre)
    k = 5: 1,026,077,928   k = 6: 222,762,301   k = 7: 19,082,880   k >= 8: 0     max = 7

so no residual is realizable and `Q ≥ 0` for every map, empty centre included. This agrees with the
certificate above and needs no rational arithmetic at all — a five-minute single-threaded count
against 33 million bordered systems. The two proofs are independent: one counts negative pairs and
uses the residual classification, the other tests the interior stationary system directly.

### 6.2 arms `(1,1,1,2)`: closed

This tree has a degree-2 vertex `U` on its long arm and a degree-4 centre `R`, and its placements fall
into three families, each closed separately. The program and its audits are in
[`certificates/arms1112/`](certificates/arms1112/); the arithmetic is exact throughout (128-bit
rational elimination, with the shared-`λ` lemma of §6.1 covering consistent families).

* **All six fibres nonempty.** Modulo the grid symmetries and the six permutations of the three equal
  arms — `432` transformations with the cell at the centre fixed — there are `762,737,095` canonical
  placements (independently confirmed by a Burnside count over the same actions). Folding closes
  `750,818,561` of them; of the remaining `11,918,534` the bordered system is inconsistent for 2 and
  uniquely solvable for the rest, and **no Gram has a solution with all five weights positive and
  `λ < 0`**. Re-run here: 4 m 45 s, same numbers.
* **Centre empty.** The centre has degree 4, so it does not contract (§6.4) — this is a genuine
  six-vertex family, not a five-vertex one. Forbidding the centre label, normalising cell 0 to a leaf
  (144 residual symmetries) and requiring the other five labels to be present gives `184,267,304`
  canonical placements; folding closes `183,370,453`, and of the remaining `896,851` bordered systems
  none is singular and **none has `w > 0` with `λ < 0`**. Re-run here from source in 28.8 s with the
  same numbers, and confirmed a third time by the same program with a Cramer-rule solver in place of
  Gauss-Jordan (`b1112_empty_cramer_audit.out`, digit-identical).
* **Any other fibre empty** — a leaf, or the degree-2 vertex `U` — contracts the tree to at most five
  vertices, which §4.3 covers.

So `Q ≥ 0` for every placement into arms `(1,1,1,2)` and every weight vector.

**A second, independent proof of the same shape.** A different decomposition — by disjoint-triangle,
mixed-path and `C₅`-path sectors rather than by orbits — with its own separate census for the
empty-centre family, reaches the same conclusion over a different system count:
`391,446,016` full-face systems in total (`386,599,952` with six nonempty fibres, made of
`340,163,696` triangle-sector and `46,436,256` path-sector systems, plus `4,846,064` with the centre
empty), and none with `w > 0` and `λ < 0`. It reproduces here too, 2 m 05 s
([`certificates/arms1112_second/`](certificates/arms1112_second/)). The two proofs differ in how the
placements are partitioned, in how the empty-centre family is enumerated, and in every count, which is
what makes the agreement meaningful.

Note what this does *not* say: folding alone fails on this shape, and not marginally. There are
placements whose negative set is a *residual* — neither satisfiable nor matching-activatable — and
`8` of the `1024` possible negative sets are residual for some rooting, with explicit strictly nested
witnesses (§6.3). The certificate succeeds because the bordered-KKT test is stronger than folding, not
because frustration is absent.

### 6.3 arms `(1,2,2)`: closed, and with it every tree on six vertices

This is the shape where both cheap instruments fail: `12` residual negative sets per rooting, realizable
(§5.8), so neither folding nor the matching lemma decides it. The certificate
([`certificates/arms122/`](certificates/arms122/)) enumerates **every** placement — with no
restriction that the six fibres be nonempty, so an empty centre, a required Steiner vertex of degree 3
(§6.4), is enumerated rather than argued away — up to the `1152` rank-preserving affine permutations,
with no tree-automorphism quotient. Boundary faces contract every edge to at most five vertices, so
§4.3 covers them; the interior is the bordered test. Of `22,781,583,457` candidates:

    closed by folding                                 22,706,476,973
    positive definite (exact Sylvester)                   54,938,987
    nonsingular bordered system, no negative solution     10,404,655
    zero row (so λ = 0 forced)                             4,910,985
    singular, sent to the exact follow-up                  4,851,857
    negative nonsingular solutions                                 0

and the five categories sum to the total exactly. The `4,851,857` singular occurrences deduplicate to
`134,605` distinct Grams; recomputed independently from their vertex labels and solved by rational
Gauss–Jordan, they give 1 inconsistent, `116,863` with `λ > 0`, 5 with `λ = 0` and `17,736` with
`λ < 0` — and for each of those last, exact rational Fourier–Motzkin elimination proves the affine
family has **no strictly positive member**. That is the check the shared-`λ` lemma cannot supply on its
own, and it is what makes the singular case closed rather than deferred.

Re-run here end to end: all four job counts, the reconciliation, the `134,605` Grams and the
`17,736`-family Fourier–Motzkin pass reproduce exactly, in about 20 minutes on four cores.

**A second, independent proof of the same shape**, by a different decomposition: instead of one
unrestricted enumeration, split by whether the centre is occupied — `2,286,045,003` canonical orbits
with it occupied and `184,186,477` with it empty, each equal to an independent Burnside count over the
`144` actions — then folding, then `11,219,284` bordered systems of which `11,219,271` are unique
(each solution back-substituted into `Bw = λ𝟏`, `𝟏'w = 1` row by row) and 13 inconsistent, with no
consistent singular family at all. Re-run here: 3 m 04 s, `FULL arms (1,2,2) CERTIFICATE: PASS`
([`certificates/arms122_second/`](certificates/arms122_second/)). The two proofs share no count:
`2.47 × 10⁹` canonical orbits against `2.28 × 10¹⁰` unrestricted candidates.

**Theorem.** `Q ≥ 0` for every tree with at most six vertices, unconditionally — every path, every tree
with at most five vertices (§4), and all six shapes on six vertices (§6.1–§6.3).


### 6.4 The trap, and an earlier route to two of the shapes

**The trap.** An unlabelled vertex can be suppressed only when its degree is 2. A vertex of degree
`≥ 3` carrying no matrix is **not** a contraction: the minimal subtree still has it, the instance is
still a tree with that many vertices, and an "at most five vertices" theorem does not apply. Both
shapes above have such a vertex — `K_{1,5}` its centre of degree 5, arms `(1,1,1,2)` its centre of
degree 4 — and in both cases the fix is the same: let the enumeration leave that fibre free (`K_{1,5}`)
or enumerate it as a separate family (arms `(1,1,1,2)`, §6.2). Two submissions in this project's
record asserted the reduction without it and were rejected for exactly that gap.

**An earlier route to two of the shapes.** Before the matching lemma, the double star and arms `(1,1,3)` were closed by exhaustive copositivity
enumeration over the `6^16` placements with exact KKT, including singular bordered systems: `15,053,
984,033` representatives for arms `(1,1,3)` whose class counts sum exactly, and a separate *singular
Gram* analysis of the **1,269** distinct singular Grams (15 from arms `(1,1,3)`, 1,254 from the double
star). A face's bordered system can be inconsistent, uniquely solvable, or an affine family; the
family case is handled by a lemma — any two bordered solutions on a face share `λ`, since `Gw₁ = λ₁𝟏`,
`Gw₂ = λ₂𝟏`, `𝟏'w₁ = 𝟏'w₂ = 1` gives `(w₁−w₂)'G(w₁−w₂) = 0` and `λ₁−λ₂ = 2(λ₁−λ₂)`. Over all 31 faces
of all 1,269 Grams:

    inconsistent 30,  unique with w>0 and λ ≥ 0: 6,596,  families 10,014,
    minimum λ over families 0, maximum 174,  unique with λ < 0: 0,  vertices with Φ < 0: 0.

So no negative critical value exists on any face of any singular Gram, and the family cases need no
positive member to be found — `λ ≥ 0` there regardless, which is what makes that PASS rigorous rather
than a grid artefact ([`singular_kkt_audit.py`](singular_kkt_audit.py)). The 1,269 Grams are archived
in [`singular_grams/`](singular_grams/); `singular_kkt_run.py` gives `TOTAL negative critical values:
0` / `PASS` and the audit reproduces the table exactly from those durable copies
([`singular_kkt_recheck.out`](singular_kkt_recheck.out)). §5.8 supersedes this for the two shapes it closes, but it
is an independent confirmation of them.

## 7. Where 5/3 sits

| class of spaces | exact value of `sup R` | status |
|---|---|---|
| Euclidean `(ℝⁿ, ℓ²)`, rank-2 numerator | **3/2** | exact for `n = 2,3,4` by the character formula; the formula is general but its evaluation for arbitrary `n` is recorded, not done symbolically |
| Euclidean, full-rank numerator | `2 − 2^{1−n}` | exact, matching `3/2, 7/4, 15/8` at `n = 2,3,4` |
| **tree metrics** | **5/3, conjectured** | open |
| `ℓ¹`, two trees | ≥ **2101/1219** | exact example ✓ |
| `ℓ¹`, three segments (character coordinates) | **= 5/2** | proved over all 455 triples |
| all metric spaces | **= 4** | attained by `rank(A−B)` ✓ |

So the tree value, if the conjecture holds, is strictly between the Euclidean `3/2` and the `ℓ¹`
`5/2`. Products do not help: an `ℓ²` product is a weighted average of its factors. The four exact
values in this table are the ones `VpVnp.lean` machine-checks (§9).

## 8. What is ruled out, and why

Each entry was refuted with a specific witness; the list exists so that the next attempt does not
repeat them.

* **Per-edge certificates.** A laminar pair gives `G` as low as `−68`, exactly, at
  `{9,11,13,15} ⊂ {0,2,4,6}ᶜ`, so no termwise certificate exists.
* **The signing-cone cover.** The hope that the cones `{w : C_σ(w) ≥ 0}` of the 32 signings cover the
  orthant. They do not: put three singleton legs at `0`, `I` and `A = [[1,1],[1,0]]`; every pair of
  them has rank 2, so all three Gram entries are `−9`, and at `w = (1,1,1,0,0)` the correction is
  `−108` or `−36` for every signing, never nonnegative ([`cone_cover_refuted.py`](cone_cover_refuted.py);
  with `10⁻³` in place of the two zeros the best over all `8192` placements is `−35.316`). That
  instance has `Q = 54 > 0`, so this kills the route, not the bound; and since three mutually rank-2
  singletons exist in any star with at least three legs, folding cannot close a frustrated star by
  any signing.
* **One-point (pendant) induction.** Open, not closed: it needs `Q₀ ≥ T²/36` when `T < 0`, and that
  survived `49,402` exact tests, so this route is **live**.
* **Per-rectangle and per-row inequalities.** Fail at the star: of the 36 sub-rectangles of the grid,
  each rank-1 pair is the diagonal of exactly one and each rank-2 pair is a side of exactly three, so
  `Σ_rect(four sides) = 3S₂` and `Σ_rect(two diagonals) = S₁`; the conjecture is equivalent to
  `Σ_rect(sides − 3·diagonals) ≤ S₁/3`, an equality at the star (left side 27, `S₁/3 = 27`), but over
  all four-point tree metrics the per-rectangle ratio is unbounded.
* **Starification** (can increase `Q`); **the tangent cone at the star** (every direction
  non-negative); **a Delsarte/spectral argument on the rook graph** (the graph carries only two
  classes, so such an argument returns nothing beyond `S₁` and `S₂`); **subset induction** (fails at
  every size 2–10); **Cauchy–Schwarz on `ρ_ef = −σ_ef/√(Φ_eΦ_f)`** (tight at the star at
  `1/2 = 1/(k−1)`, false for `k ≥ 4` at `3/4`); **Schur elimination** (the correct condition is
  piecewise, and `Φ_kG' − ggᵀ` is not PSD); **row dominance / Perron `ρ`** (sharp for `K_{1,5}` at
  `ρ = 1`, but `ρ = 1.127` on arms `(1,2,2)`); **size-only bounds** (fail 4,357 of 4,368 star size
  vectors); **the "`Φ ≤ 48`" route** (§5.2).
* **No pairwise-only argument can work**: the star saturates all three pairwise bounds at once, so
  the inequality needed is genuinely `k`-wise. And every local certificate is tight at the star and
  fails away from `k = 3`, so a proof has to couple the whole laminar family.
* **Random search is blind here** — `E₆` was never negative in any random family, so the inequality
  is never actually tested by sampling (§5.7).
* **Evidence that exists.** Exact search: every one of the `32767` splits has `10S₁ − 9S₂ ≥ 24`, the
  best single-cut ratio being exactly `3/2`; two-split trees satisfy the copositivity test with
  slack; `4,000` random trees reach only `1.5164`; `179,912` random disjoint-block placements reach
  `1.6073`; hill-climbing over laminar families from the star returns the star, never above `5/3`;
  and exact per-topology optimisation over thousands of topologies found no value above `5/3`, the
  star being the only case where the minimum is `0`.

## 9. Machine-checked

[`results/formal/VpVnp.lean`](../formal/VpVnp.lean) — `21` theorems, compiled by
[`results/formal/build.sh`](../formal/build.sh), axioms `[propext, Classical.choice, Quot.sound]`
only — checks the finite content by kernel computation (`decide`), with no `sorry`: the pair counts
72 and 48 and the matrix counts 9 and 6; `S₁ = 81`, `S₂ = 90` and `R = 5/3` for the three-legged star;
`R = 3/2` for the same star drawn flat at 120°; `R = 5/2` for the code `A ↦ (ΣA, a₁₁, a₂₂)` in the
3-cube; `R = 4` for the rank metric; `R = 2101/1219` for the `ℓ¹` product, with
`5/3 < 2101/1219`; and the ladder `1 < 3/2 < 5/3 < 2101/1219`. The conjecture itself is of course
not in that file.

Every number in this note marked ✓ is recomputed, exactly, by
[`verify_paper_claims.py`](verify_paper_claims.py) at this revision: the pair and matrix counts; the
uniqueness of the grid; the grid/rank equivalence on all 120 pairs; the three closed forms of `Φ` and
its range on all 65,534 splits; the spectrum of `L`; the identity `Q = 10T − 19(R+C)` on random
rational trees; the five ratio instances; and the two-cut witness.

## 10. What is open

1. **The conjecture for seven or more vertices.** Every tree with at most six is settled (§6.3), by an
   enumerative method that does not extend to larger trees, so a general proof is a different problem.
   §8's `k`-wise obstruction says it cannot be pairwise: the extremal star saturates all three
   pairwise bounds at once, so a proof has to couple the whole laminar family.
2. **Two named obstructions.** Folding cannot pass a frustrated signing (§5.3), and the matching
   lemma stops at the residual sets (§5.8); `2WK − K∘K` is not positive semidefinite (§5.6), so a
   proof must use the small eigenvalues of `L` on the nine rank-1 character directions.
3. **The one-point induction** (§8) is live: it needs `Q₀ ≥ T²/36` when `T < 0`, verified in 49,402
   exact tests and unproved.
4. **The Walsh inequality** `E₉ ≥ −(21/2)E₆` of §5.7: the identity is proved, the inequality is the
   conjecture, and it is the form in which the obstacles above become a statement about Fourier
   coefficients — the negative rank-2 mass of `2WK − K∘K` must be carried by the nine rank-1
   directions, which are exactly the small eigenvalues `8` of `L`.
