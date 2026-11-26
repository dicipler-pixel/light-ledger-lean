# The sixteen-matrix test: a grid, a `K_{3,3}`, and one open inequality

Draft note. Everything labelled **proved** or **exact** has been checked as stated; the tree bound
is stated as a **conjecture** and nothing here closes it.

## 1. The test

Let `S = M₂(F₂)`, 16 matrices. For a placement `x: S → X` into a metric space, let

    R(x) = [ mean over pairs with rank(A−B) = 2 of d(x_A,x_B)² ]
         / [ mean over pairs with rank(A−B) = 1 of d(x_A,x_B)² ].

There are 9 rank-1 matrices, 6 invertible ones and the zero matrix, hence **72 rank-1 pairs and
48 rank-2 pairs**, and `R = (S₂/48)/(S₁/72)` for the sums `S_k` over the class `k`. `R` is
scale-invariant.

## 2. The grid

**Proved.** There is exactly one unordered pair of 2-dimensional subspaces `U, V ⊂ M₂(F₂)` with
`U ∩ V = 0` and `(U ∪ V)∖{0} = GL₂(F₂)`, namely

    U = {0, 6, 11, 13},   V = {0, 7, 9, 14}

(matrices indexed by their four entries as bits). Every matrix is uniquely `u + v` with `u ∈ U`,
`v ∈ V`, so the 16 matrices sit in a **4×4 grid**. In that grid

    rank(A−B) = 1   ⟺   A and B differ in both row and column,
    rank(A−B) = 2   ⟺   A and B share a row or a column.

Checked over all 120 pairs, no exceptions. Equivalently the rank-2 relation is the **rook graph**
`L(K_{4,4})`: the 16 matrices are the edges of `K_{4,4}`, rank-2 pairs are *adjacent* edges (48)
and rank-1 pairs are *disjoint* edges (72).

**Consequence (proved from the grid).** With `T` the total of `d²` over all pairs and `R, C` the
same-row and same-column totals (all sums over unordered pairs, so `T = S₁ + S₂` and `R + C = S₂`),

    Q := 10S₁ − 9S₂ = 10T − 19(R + C).

So `R ≤ 5/3 ⟺ Q ≥ 0 ⟺ R + C ≤ (10/19)T`. The test is a statement about a 4×4 array and carries no
matrices at all.

## 3. The extremiser

**Exact.** Put the seven matrices of rank ≠ 1 at one centre and, for each of the three nonzero
column vectors, the three rank-1 matrices `uvᵀ` at one point at distance `L` from the centre. Then

    S₁ = 81L²,  S₂ = 90L²,  T = 171L²,  R + C = 90L²,  R = 5/3,

and `R + C = 90 = (10/19)·171` exactly: the configuration sits **on** the boundary.

In grid language the three legs are the three colour classes of a **1-factorisation of a `K_{3,3}`**
inside the grid, and the centre is the complementary seven cells. The `K_{4,4}` analogue is not
extremal: four legs of size 4 give `S₁ = S₂ = 192`, hence `R = 3/2` and `Q = 192 > 0`. Leg size 3 is
what puts the bound on its boundary.

Two independent descriptions of why the equality is exact:

* *Cut form.* For splits `S, T` let `G(S,T) = 10n₁ − 9n₂` with `n_k` the rank-`k` pairs separated by
  both (this can be as low as `−68`). Then `Q = Σ_{e,f} l_e l_f G(S_e,S_f)`, `G(L_i,L_i) = 48`, `G(L_i,L_j) = −24`, so
  `Q = 24Σ_{i<j}(l_i − l_j)²`, zero exactly at equal legs. Eliminating one leg gives
  `48 → 1728(w₂ − w₃)² → 0`, the last pivot being the kernel.
* *Coarea form.* Let `P, P'` be independent uniform points of the tree, `A_P` the component of
  `T∖P` not containing `P'` and `C_{P'}` likewise. Then `Q = L²·E[σ(A_P,C_{P'})]` with
  `σ(A,C) = Σ_{x∈A,y∈C} c_xy`, `c = 10[rank 1] − 9[rank 2]`. At the star `σ = −24` when `P, P'`
  fall in different legs (probability 2/3) and `σ = +48` in the same leg (1/3): the expectation
  vanishes because the good event carries twice the magnitude at half the probability.

Two standing hypotheses, which the statement needs and an earlier draft omitted: the ratio requires
`S₁ > 0` (if every rank-1 pair has distance zero then every pair does, since each matrix has nine
rank-1 partners and the rank-1 graph is connected, so `R` is `0/0` rather than infinite); and
"a nonnegative combination of cuts from a laminar family" means a **rooted** family of sets, i.e. a
tree together with a choice of root, not an unrooted tree.

**The sharpest form, in one line.** With `χ_M(x) = (−1)^{⟨M,x⟩}` the Walsh characters and
`E₉`, `E₆` the Walsh energies of `M := 2WK − K∘K` on the nine rank-1 and six rank-2 character
directions, exactly

    Q = E₉ + (21/2)·E₆,      (84/8 = 21/2)

and the star attains `E₉ = 10.5|E₆|` (`E₉ = 94.5`, `E₆ = −9`). So the tree bound is:

    the rank-2 Walsh energy of a laminar kernel is at most 1/10.5 of its rank-1 Walsh energy.

Practical consequence, and it is the most useful thing in this note: over 200 random laminar
families `E₆` was **never negative** (smallest value `+16.0`), so the inequality is never actually
tested by random sampling — the tight case lives near the star. Two runs of search, some 200,000
families in total, found nothing for that reason and not because the bound is easy. Absence of
counterexamples in random search here is **no evidence at all**; a search aimed at the tight case
must start from the star's neighbourhood.

## 3e. A theorem inside this picture: trees with at most four vertices

Before the conjecture, one unconditional result, because it bounds how the problem must be attacked.

> **Theorem.** `Q ≥ 0` for every map of the 16 matrices onto the vertices of any tree with at most
> 4 vertices, and every choice of nonnegative edge lengths.

A tree with at most 4 vertices has at most 3 edges, so `Q` is a quadratic form in at most three
variables and copositivity is decided on the faces of the simplex. Two cases:

* **Path.** All splits are nested, so `d(x,y) = |p_x − p_y|` where `p` is the arc-length
  coordinate. Hence
  `Q = Σ_{x<y} c_xy (p_x − p_y)² = ⟨p, Lp⟩` with `L = 36I − C`,
  and `L` is positive semidefinite (spectrum `0, 8^{×9}, 84^{×6}`), so `Q ≥ 0` for **every** real
  `p`, with equality exactly on the constants. One line, no enumeration.
* **Three-legged star.** Boundary: `Φ(S) ≥ 24` on every nontrivial split, exact. Edges: the two-cut
  bound `|Ψ| ≤ 0.9723√(ΦΦ) < √(ΦΦ)`. Interior: `Gw = λ1` forces `w = v/σ`, `λ = Δ/σ` with
  `v = adj(G)𝟏`, `σ = Σv`. Enumerated exhaustively over the `42,915,650` ordered disjoint leg pairs
  and `11,304,752` interior tests: no negative value, the only singular Gram being
  `48I − 24(J−I) = 24Σ(wᵢ−wⱼ)²`. Certificate in [`star_certificate/`](star_certificate/).

**Extension: five vertices, `k = 4`, is also done.** A tree with 5 vertices is a path, `K_{1,4}`, or
the T. Path: the one-line argument. `K_{1,4}`: compare with the path energy at positions `s_iwᵢ`,
`Q = Q_line + 4Σ_{s_i=s_j} g_ij w_iw_j`; if the graph of negative `g_ij` is bipartite, take its two
parts as the signs and every survivor is `≥ 0`; if it is disconnected, the components are face
instances; if it is connected non-bipartite it is a paw, a diamond or `K₄`, enumerated exhaustively
(1,571,432 configurations, 677,240 interior stationary points, all positive). The T: line
positions `a+b, b, 0, −c, −d` reproduce every distance except `C–D`, giving
`Q_T = ⟨p,Lp⟩ + 4cd H(C,D)` and a second identity that between them leave three finite kinds,
enumerated over 92,668,704 configurations with 17,155,536 interior stationary points all positive;
the 576 singular cases are two rank-3 Grams whose adjugate has a zero entry, so no interior
stationary point exists. Both identities verified here to `2×10⁻¹⁵`.

So: **`Q ≥ 0` for every tree with at most 5 vertices**, unconditionally, and any counterexample to the
conjecture needs **at least five edges**.

*On the counts.* Six independent runs confirm the five-vertex case, and they quote different
numbers, which is a counting convention and not a disagreement: the star is 1,571,432 residual
configurations with 677,240 interior tests and no singular Gram in every run; the T is 92,668,704
configurations and 17,155,536 interior tests when duplicates across the three kinds are removed,
93,093,408 when empty centres are included, and 109,864,368 incidences with duplicates retained;
the singular records are 576 (two rank-3 Grams, 288 each) or 2,304 when counted per ordered
triple. The singular Grams are positive semidefinite outright — eigenvalues `0, 72, 54 ± 2√177` —
which closes the face rather than merely excluding an interior stationary point. Anyone comparing
these figures should compare the conventions first. It also retires the `Φ ≤ 48` route, which was an
attempt to make exactly this range unconditional by another means.

## 3f. The folding theorem: the conjecture becomes a sign choice

Root a tree, put a sign `s_e ∈ {±1}` on each edge, and let `p_x` be the signed walk from the root.
Then for **every** tree, every sign assignment, every nonnegative length vector and every map,

    Q = ⟨p, Lp⟩ + 4 · Σ_{active {e,f}} G(S_e,S_f) w_e w_f,

where `{e,f}` is **active** exactly when the two splits are nested and `s_e ≠ s_f`, or the two
splits are disjoint and `s_e = s_f` — and there are no diagonal terms. Since `L ⪰ 0`,

> **`Q ≥ 0` whenever the active part `Σ_{active} G(S_e,S_f)w_ew_f` is nonnegative on the orthant.**

So the conjecture reduces, for every tree and not merely small ones, to a **sign-selection
statement**: find signs making the active part of the Gram copositive. With 5 edges that is 32
assignments, 16 modulo global reversal. This is a sufficient condition; nothing asserts that such
signs always exist.

Specialisations, all exact: a path has every pair nested, so equal signs make the correction vanish
and the case is `Q = ⟨p,Lp⟩` outright; a star has every pair disjoint, so "active" means equal
signs — the bipartition rule; the T with signs `(+,+,+,−,−)` leaves only `C–D` active, giving
`4cd G(C,D)`, and moving `C` to `+` gives the second identity `4c(aG(A,C)+bG(B,C))`.

Stated and proved by a swarm member (`smwx4tgh4` d1); verified independently here on 200 random
cases each for 4, 5, 6 and 7 vertex trees, to `1.5×10⁻¹⁵`. An earlier draft of mine, with a sign
free on every edge, is **false** — `folding_lemma.py` exhibits the failure.

## 3g. The vertex-slide lemma

Let `U` be a degree-2 vertex with neighbours `R` (edge `d`) and `V` (edge `e`), `t = d+e`, `s = e/t`,
and let `A`, `B` be the values of `Q` when `U` is contracted onto `R`, respectively `V`. Then

    Q(s) = (1−s)A + sB − t² H(U) s(1−s),    H(U) = Φ(rest) − 2G(rest, S_V) + Φ(S_V),

and with `A, B ≥ 0`,

    Q ≥ 0 for every slide  ⟺  t²H(U) ≤ A + B + 2√(AB),

with the exact certificate `t²Q = (d√A − e√B)² + de(A + B + 2√(AB) − C)`. Note `H(U)` is the Gram of
the **difference** of the two splits at `U`; taking it as the single entry `G(S_V, rest)` fails by
40%. Since the five-vertex theorem gives `A, B ≥ 0` unconditionally, any six-vertex shape with a
degree-2 vertex reduces to one scalar inequality — that covers arms `(1,1,1,2)`, `(1,1,3)` and
`(1,2,2)`. The double star `(3,3,1,1,1,1)` and `K_{1,5}` have no degree-2 vertex and this lemma says
nothing about them.

Verified here: identity to `6.5×10⁻¹⁶` on 300 random maps; criterion and certificate with zero
mismatches in 4000 random trials. [`vertex_slide.py`](vertex_slide.py).

## 3h. Where six vertices stands: two shapes done, three open with named obstructions

A tree on 6 vertices is one of six shapes. The path is settled. Of the other five, after a run on
them:

| shape | status |
|---|---|
| `K_{1,5}` | **open**. Reduced by folding to the residual case where the negative `g_ij` graph is *connected and non-bipartite on all five legs*; the bipartite and disconnected cases close by folding and by smaller-tree faces. This is the same obstruction as the four-vertex star, which was closed only because there are few such graphs on four vertices. |
| arms `(1,1,1,2)` | **open**, reduced two ways: `Q = Q_{K_{1,5}}(A,B,C,U,V; a,b,c,d,d+e) − 4d(d+e)F(U,V)`, so a nonpositive `F(U,V)` settles it, plus the slide identity below. |
| double star `(3,3,1,1,1,1)` | **done** by enumeration over the full `6^16` space with folding and exact KKT, including singular bordered systems; independently sampled here — 400 random maps, exact copositivity on every simplex face, no violation. |
| arms `(1,1,3)` | **done** the same way: 15,053,984,033 representatives whose class counts sum exactly, singular KKT systems proved inconsistent; independently sampled here — 300 random maps, no violation. |
| arms `(1,2,2)` | **open**. Reduces to sign patterns with a *frustrated cycle* — a negative-cross structure no bipartition resolves and folding cannot remove. |

**The singular bordered KKT gap is now closed independently.** The complete test is in
[`singular_kkt.py`](singular_kkt.py): a face's bordered system may be inconsistent (no critical
point), uniquely solvable, or an affine family, and the family case is handled by a lemma — any two
bordered solutions on a face share `λ`, since `Gw₁ = λ₁𝟏`, `Gw₂ = λ₂𝟏` with `𝟏'w₁ = 𝟏'w₂ = 1` gives
`(w₁−w₂)'G(w₁−w₂) = 0` and `λ₁−λ₂ = 2(λ₁−λ₂)`. Applied to the **1,269 distinct singular Grams**
of the two shapes (15 from shape 5, 1,254 from the double star), all 31 faces each:

    inconsistent 30,  unique with w>0 and λ ≥ 0: 6,596,  families 10,014,
    minimum λ over families 0, maximum 174,  unique with λ < 0: 0,  vertices with Φ < 0: 0.

So no negative critical value exists on any face of any singular Gram, and the family cases need no
positive member to be found — `λ ≥ 0` there regardless, which is what makes the PASS rigorous rather
than a grid artefact ([`singular_kkt_audit.py`](singular_kkt_audit.py)).

The 1,269 Grams are archived in [`singular_grams/`](singular_grams/) (`shape5.txt`, `double_star.txt`),
so the sweep no longer depends on a `.ultramath/` directory that is cleaned between sessions. Re-run
here against those copies: `singular_kkt_run.py` gives `TOTAL negative critical values: 0` / `PASS`
in 43 s, and `singular_kkt_audit.py` reproduces the table above exactly (`inconsistent 30`,
`unique_pos 6596`, `family 10014`, `min λ 0`, `max λ 174`, `VERDICT: sound`) in 32 s; output in
[`singular_kkt_recheck.out`](singular_kkt_recheck.out).

What remains un-re-run here is only the *enumeration* itself (10⁹–10¹⁰ representatives).

### Frustration, stated exactly

A negative entry `G(S_e,S_f) < 0` is made **inactive** by a signing under one condition only:

| pair | active when | so a negative entry needs |
|---|---|---|
| nested | `s_e ≠ s_f` | `s_e = s_f`  — an **equality** |
| disjoint | `s_e = s_f` | `s_e ≠ s_f` — an **inequality** |

So each negative off-diagonal contributes one equality or one inequality, and the system is
satisfiable iff the resulting signed graph has no contradictory cycle — a union-find with parity,
linear time. **If it is satisfiable, every negative entry is inactive, the active part is a sum of
nonnegative terms, and `Q ≥ 0` outright.** Hence:

> the entire remaining difficulty is the **unsatisfiable** case, and only there does a negative
> active entry survive.

**And the folding bound is exactly as strong as satisfiability — no stronger.** The correction
`4Σ_{active}G(S_e,S_f)w_ew_f` has **no diagonal terms**. A symmetric form with zero diagonal is
copositive iff every off-diagonal entry is nonnegative: if some `G_ij < 0`, take `w = e_i + e_j` and
the value is `2G_ij < 0`; if all are `≥ 0`, every term is. So

    the folding bound proves Q ≥ 0  ⟺  some signing makes every active entry nonnegative
                                     ⟺  every negative entry is made inactive
                                     ⟺  the constraint system is SATISFIABLE.

Frustration is therefore not one obstruction among several: it is the **exact boundary of the
folding method**. Measured on the five-legged star, over 20,000 random maps: 17,490 have a negative
pair and **374 (2.1% of those, 1.9% of all) are frustrated**. So folding disposes of 98% of the space
cheaply and the whole difficulty is a 2% residue — which is why the two closed six-vertex shapes
needed enumeration and KKT on top of folding rather than folding alone.

This also says what a fix must look like. The identity `Q = ⟨p,Lp⟩ + Σ c_xy[d² − (p_x−p_y)²]` holds
for **any** real `p`, not only signed walks; folding takes `p` from a signing, which forces the
zero diagonal. The useful reformulation is therefore: find `p` with `⟨p,Lp⟩ ≤ Q(d)`. A signed walk
achieves that exactly when the constraint system is satisfiable, and beating the frustrated cases
means finding a better `p` — a placement that approximates the tree metric well in the `L`-norm,
not a better signing of the same one.

This is what "sign frustration" means, and it is now a graph condition rather than a slogan. For a
star every pair is disjoint, so all constraints are inequalities and satisfaction is exactly
bipartiteness of the negative graph; a triangle of negative `G` is the minimal frustration. The three
open six-vertex shapes are precisely those where frustration occurs, and the open question is
whether a frustrated configuration still admits a signing — not necessarily the maximal one — whose
active part is copositive. That is the single obstruction standing between this method and the
conjecture.

## 3i. Almost-additivity: the bound as one inequality for one scalar function

Writing `W = Σ_e w_e` and `A_e` for the split of edge `e`, the symmetric-difference identity
`2G(S,T) = Φ(S)+Φ(T)−Φ(S△T)` gives

    Q = W·Σ_e w_e Φ(A_e) − Σ_{e<f} w_e w_f Φ(A_e △ A_f),

so the tree bound is **exactly**

    Σ_{e<f} w_e w_f Φ(A_e △ A_f)  ≤  W · Σ_e w_e Φ(A_e)      for every laminar family and every w ≥ 0,

an almost-additivity inequality for one explicit integer function on the `2^15` splits. `Φ` has
three closed forms, verified on all 65,535 nontrivial cuts:

    Φ(U) = 10m(16−m) − 19r(U) = 19n₁(U) − 9m(16−m)
         = 640 − (5/2)(16−2m)² − (19/2) Σ_{v rank 2} |U △ (U+v)|,

with `m = |U|`, `r` the rank-2 and `n₁` the rank-1 pairs crossing `U`, and `Φ ≥ 24` on splits with
41 distinct values (min 24 on 24 split classes, max 336).

Evidence for the inequality, exact per shape (smallest first): double star `24/187`, arms `(1,2,2)`
`40/33`, arms `(1,1,3)` `622605/296372`, arms `(1,1,1,2)` `2585/971`, `K_{1,5}` `24/7`, `P₆`
`672/107`. The double star is the tightest configuration in the family with all weights and fibres
nonzero, so any proof must have slack there. The reformulation verified to `9.4×10⁻¹⁶` on 400
random trees ([`almost_additivity.py`](almost_additivity.py)).

## 4. The conjecture

**Conjecture.** For every finite tree with nonnegative edge lengths and every map of the 16
matrices to its points,

    R ≤ 5/3,

with equality exactly at the equal-legged three-line star above.

Equivalently, in any of the equivalent forms: `10S₁ ≥ 9S₂`; `R + C ≤ (10/19)T`; or, on the edges of
`K_{4,4}`, the total of `d²` over disjoint edge pairs is at least `9/10` of the total over adjacent
pairs.

**Why the four-point level cannot settle it.** Of the 36 sub-rectangles of the grid, each
rank-1 pair is the diagonal of exactly one and each rank-2 pair is a side of exactly three, so
the sums of squared distances over all rectangles satisfy

    Σ_rect (four sides) = 3S₂,     Σ_rect (two diagonals) = S₁

exactly. The conjecture is therefore equivalent to `Σ_rect (sides − 3·diagonals) ≤ S₁/3`, and at
the star this is an **equality**: the left side is 27 and `S₁/3 = 27`. But no per-rectangle
inequality can deliver it: at the star the rectangle ratios are 2, 3 and 4, and over all
four-point tree metrics the ratio is unbounded (two points coincident on one side of a long
internal edge). The difficulty is genuinely that the rectangles cannot all be bad at once — it
does not live at the four-point level.

## 5. Where 5/3 sits

| class of spaces | exact value of `sup R` | status |
|---|---|---|
| Euclidean, any dimension | **3/2** (rank-2 numerator) | proved |
| Euclidean, full-rank numerator | `2 − 2^{1−n}` | proved; checked exactly at `n = 2,3,4` |
| **tree metrics** | **5/3, conjectured** | open |
| `ℓ¹`, two trees | ≥ **2101/1219** | exact example |
| `ℓ¹`, three segments (character coordinates) | **= 5/2** | proved over all 455 triples |
| all metric spaces | **= 4** | proved, attained by `rank(A−B)` |

So the tree value, if the conjecture holds, is strictly between the Euclidean 3/2 and the `ℓ¹` 5/2.
Products do not help: an `ℓ²` product is a weighted average of its factors.

**Two positivity facts, and an exact closed form.** Write `C` for the 16×16 weight matrix
`c_xy`, `W` for the total length of the tree, `D = (d_xy)`, and `K := W·J − 2D`. Then

1. every row of `C` sums to `10·9 − 9·6 = 36`, so `L := 36I − C` is **positive semidefinite**
   (eigenvalues `0, 8^{×9}, 84^{×6}`). Hence `Σ_{x<y} c_xy (z_x − z_y)² = ⟨z, Lz⟩ ≥ 0` for
   **every** real `z`, even though `C` has entries `−9`. The weight matrix defines a positive
   semidefinite difference form;
2. `K = Σ_e w_e σ_eσ_eᵀ` is a sum of positive semidefinite rank-one terms, hence **positive
   semidefinite** — which is the classical statement that tree metrics are of negative type, in
   one line;
3. with `A := Σ_{x<y} c_xy = 288`, `Q = ¼[ W²A − W·tr(CK) + ½⟨C, K∘K⟩ ]`, where `∘` is the
   Hadamard product (checked to `10⁻¹⁵` on 200 random laminar families, and exactly at the star);
4. substituting `C = 36I − L`, `tr K = 16W` and `tr(K∘K) = 16W²` (as `K_xx = W`), the `W²` terms
   cancel — `288 − 576 + 288 = 0` — and

        Q = ⅛ ⟨ L , 2WK − K∘K ⟩ .

So the conjecture can be stated with no reference to trees at all:

    ⟨ L , 2WK − K∘K ⟩  ≥  0    for every K = Σ_e w_e σ_eσ_eᵀ with w ≥ 0 on a laminar family,

where `L = 36I − C ⪰ 0` has spectrum `0, 8^{×9}, 84^{×6}` and `K ⪰ 0`. Every earlier route used
the splits one or two at a time; this uses only the two cones.

**The shortcut that fails.** If `2WK − K∘K` were positive semidefinite, `L ⪰ 0` would give the
bound in one line. It is not: at the star its minimum eigenvalue is `−31.6`, and over 3000 random
laminar families it was negative in 2998, as low as `−287.1`. So no argument from `K ⪰ 0` alone can
work, and a proof must show that the negative directions of `2WK − K∘K` are carried by the *small*
eigenvalues of `L` — the `8`s on the nine rank-1 character directions. That is the precise
remaining demand.

## 6. Evidence, and what has been ruled out

Exact search: every one of the 32767 splits has `10S₁ − 9S₂ ≥ 24`, with the best single-cut ratio
exactly 3/2; two-split trees satisfy the copositivity test with slack; 4000 random trees reach only
1.5164; 179,912 random disjoint-block placements reach 1.6073; hill-climbing over laminar families
from the star returns the star, never above 5/3; and exact per-topology optimisation over thousands
of topologies found no value above 5/3, the star being the only case where the minimum `m*` is 0.

Ruled out, each for a specific reason: per-edge certificates (a laminar pair gives `G` as low as `−68`, exactly, at `{9,11,13,15} ⊂ {0,2,4,6}ᶜ`, so no termwise certificate exists);
the **signing-cone cover** — the hope that the cones `{w : C_σ(w) ≥ 0}` of the 32 signings cover the orthant. They do not: put the three singleton legs at `0`, `I` and `A = [[1,1],[1,0]]`; every pair of them has rank 2, so all three Gram entries are `−9`, and at `w = (1,1,1,0,0)` the correction is `−108` or `−36` for every signing, never nonnegative ([`cone_cover_refuted.py`](cone_cover_refuted.py); the same shape with `10⁻³` in place of the two zeros gives `−35.316` at best over all 8192 placements). That instance has `Q = 54 > 0`, so this kills the route, not the bound; and since three mutually rank-2 singletons exist in any star with at least three legs, folding cannot close a frustrated star by any signing;
the one-point induction (open, not closed: it needs `Q₀ ≥ T²/36` when `T < 0`, and that survived 49,402 exact tests, so this route is live); per-rectangle and
per-row inequalities (fail at the star); starification (can increase `Q`); the tangent cone at the
star (every direction non-negative); a Delsarte/spectral argument on the rook graph (the graph carries only two classes, so such an
argument returns nothing beyond `S₁` and `S₂`);
subset induction (fails at every size 2–10); Cauchy–Schwarz on
`ρ_ef = −σ_ef/√(Φ_eΦ_f)` (tight at the star at `1/2 = 1/(k−1)`, false for `k ≥ 4` at `3/4`); and
Schur elimination (the correct condition is piecewise, and `Φ_k G' − ggᵀ` is not PSD).

The last two say what a proof must do. The star saturates the pairwise bound on all three pairs at
once, so **no pairwise-only argument can work**: the inequality needed is genuinely `k`-wise. And
every local certificate is tight at the star and fails away from `k = 3`, so the proof has to
couple the whole laminar family.

## 7. Machine-checked

`results/formal/VpVnp.lean` (21 theorems, compiled by `results/formal/build.sh`, axioms
`[propext, Classical.choice, Quot.sound]` only) checks the finite content: 72/48 pairs, `S₁ = 81`,
`S₂ = 90` and `R = 5/3` for the star, `R = 3/2` for the flat 120° star, `R = 5/2` for the cube
`A ↦ (ΣA, a₁₁, a₂₂)`, `R = 4` for the rank metric, and `R = 2101/1219` for the `ℓ¹` product. The
conjecture itself is of course not in that file.
