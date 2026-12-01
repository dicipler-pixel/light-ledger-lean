# Does polyDB bear on the two specified parts of this tree?

**Skill:** `polydb-query`  
**Run:** 2026-11-30T18:45:01Z, Python 3.12.14, project commit `7c7e7c628371b47215b734a02f9322525b2cf6a7`.  
**Database endpoint:** polyDB REST `/rest/current`, through `python3 .skill/polydb-query/scripts/polydb.py ...` from the project root. The endpoint did not expose a more specific release identifier through this skill.  
**Evidence:** every command and full output cited below is in `polydb_queries.log`. The independent finite enumeration is `check_grid.py`, with output in `check_grid.out`.

## Verdict

* **Q1 — no operative polyDB check of the grid/rank statement.** Ordinary matroid language can restate complementarity of two 2-spaces as skewness of two projective lines. It does not encode the decisive determinant-rank labelling of the nine rank-1 and six full-rank nonzero matrices. In addition, the full ground set has 16 elements, beyond `Matroids.Small`'s stated maximum of 12. Thus polyDB adds no verification or useful new formulation of the tree's assertion.
* **Q2 — no polyDB collection answers the moment-body question.** Elementary convex geometry answers it. A moment image of a *fixed finite* probability simplex is always a polytope; the actual unrestricted `m=4` mixture domain is instead a curved, nonpolytopal convex hull of a parabola arc. It is not an object in the 0/1, reflexive, or smooth-reflexive classifications.

These are conclusions about the two assigned contacts only, not a claim that polytope or matroid databases can never be useful elsewhere in the repository.

## Q1: the sixteen matrices and complementary 2-subspaces

### What the collections contain

`collections matroid` listed two actual `Matroids.*` collections (and two other collections merely mentioning oriented matroids).

* **`Matroids.Small`**, 32,401,446 objects. Its `info` says one representative per isomorphism class on at most 12 elements and rank at most half the ground-set size, with a `DUAL` object. It explicitly says data are missing for `(n,r)=(10,4),(10,5),(11,4),(11,5),(12,4),(12,5),(12,6)`. Its sample fields include `BINARY`, `N_ELEMENTS`, `RANK`, and `REVLEX_BASIS_ENCODING`.
* **`Matroids.SelfDual`**, 1,058 objects. Its `info` restricts it to identically self-dual matroids on at most 10 elements, rank half the ground-set size. Its realization-space metadata are for characteristic zero and some of those properties are explicitly incomplete.

The query set included both positive controls and the sizes required here:

```text
count Matroids.Small N_ELEMENTS=16 RANK=4 BINARY=true  -> 0
count Matroids.Small N_ELEMENTS=15 RANK=4 BINARY=true  -> 0
count Matroids.Small N_ELEMENTS=12 RANK=3 BINARY=true  -> 507
count Matroids.Small N_ELEMENTS=8  RANK=4 BINARY=true  -> 106
count Matroids.SelfDual N_ELEMENTS=16 RANK=4 BINARY=true -> 0
```

The first three IDs in the 507-object positive control are `n12r3_31815020`, `n12r3_31815022`, and `n12r3_31849873`. This confirms that small binary (hence `F_2`-representable) matroids are present; it does not put the required 16-element object in the collection. The zero counts are **coverage statements, not nonexistence proofs**.

### What is and is not matroidal

Identify `M_2(F_2)` with `V=F_2^4`. Its ordinary binary linear matroid has rank 4 on 16 elements, with the zero matrix as a loop. Deleting the loop gives the 15-point projective geometry `PG(3,2)`. Both are outside `Matroids.Small`'s ground-set cap.

There is a partial, purely matroidal formulation:

* a 2-dimensional vector subspace is a three-point projective line (together with the zero loop in the affine/vector model);
* for two such subspaces `U,V`, the conditions `dim U=dim V=2` and `U intersect V=0` say that the two lines are skew, equivalently `r(U union V)=4`.

But the note's `rank(A-B)` is the determinant rank of a 2 by 2 matrix, not the matroid rank of a set of flattened 4-vectors. The ordinary matroid does not carry the quadric/Segre labelling separating the nine nonzero rank-1 matrices from the six full-rank ones. Consequently it cannot express the final condition `(U union V)\{0}=GL_2(F_2)` without additional data.

As a direct check of how much is lost, I independently enumerated all subspaces and pairs in integer arithmetic (`check_grid.py`):

```text
2-dimensional F_2-subspaces:                         35
unordered complementary/skew pairs:                 280
pairs whose six nonzero vectors are exactly GL_2:     1
witness: {0,6,11,13}, {0,7,9,14}
nonzero rank-1 / full-rank matrices:                  9 / 6
```

So complementarity alone leaves 280 pairs; the extra determinant-rank condition selects the unique pair. A small matroid record cannot reproduce the tree's finite uniqueness check. The direct enumeration does reproduce that check, independently of both polyDB and the tree's verifier.

**Q1 response:** a routine matroid-language rephrasing of *complementarity* is available, but no current polyDB matroid collection checks or usefully reframes the *full rank-difference/unique-pair statement*.

## Q2: simplex moment images

### Collection scope and concrete probes

The collection descriptions and queries give the following scope.

| Collection | What `info` says | Probe result |
|---|---|---|
| `Polytopes.Combinatorial.01Polytopes` (1,050,339 objects) | 0/1-polytopes up to combinatorial equivalence | `distinct ... DIM` returned 1,2,3,4,5; `DIM=2,N_VERTICES=4` returned the single object `2d.4v.4f.C0`, the square |
| `Polytopes.Geometric.01Polytopes` (1,226,887 objects) | 0/1-polytopes up to rotation and reflection | Same restricted 0/1 setting |
| `Polytopes.Lattice.01Polytopes` (1,054,164 objects) | 0/1-polytopes up to lattice equivalence | Same restricted 0/1 setting |
| `Polytopes.Lattice.Reflexive` (473,800,776 objects) | Reflexive polytopes in dimension 4 | `count ... DIM=2` returned 0 |
| `Polytopes.Lattice.SmoothReflexive` (9,060,506 objects) | Smooth reflexive lattice polytopes through dimension 9, up to lattice equivalence | `DIM=2` returned five objects, IDs `F.2D.0` through `F.2D.4` |

The three 0/1 descriptions do **not** state a general completeness theorem in their `info`; the observed dimension values are query output, not a completeness claim. The reflexive and smooth-reflexive records are lattice polytopes with additional restrictive hypotheses. None of these descriptions claims to classify arbitrary real semialgebraic moment bodies. The zero-dimensional mismatch in `Reflexive` is again just collection scope, not a mathematical refutation.

### The two different moment problems

**Fixed finite support.** If

```text
Delta = {p >= 0 : sum_i p_i = 1},     L(p)=(sum_i p_i x_i, sum_i p_i x_i^2),
```

then linearity gives

```text
L(Delta) = conv { (x_i,x_i^2) : i=1,...,k }.
```

This is a finite convex hull and therefore a polytope (a polygon or a lower-dimensional degenerate case). No database lookup is needed. This statement covers the moment image after a fixed finite list of kernels has been chosen.

**Unrestricted `m=4` mixture domain used by the tree.** All symmetric 4-kernels are `p(s)=(s,1/2-s,1/2-s,s)`, `0<=s<=1/2`. Arbitrary mixtures and weights give finitely supported probability measures on this parameter interval, with moments `mu=E[s]`, `nu=E[s^2]`. Carathéodory's theorem makes the achievable set exactly

```text
D = conv { (s,s^2) : 0 <= s <= 1/2 }.
```

Writing the inequalities explicitly,

```text
D = { (mu,nu) : 0 <= mu <= 1/2,  mu^2 <= nu <= mu/2 }.
```

Indeed, `nu-mu^2=Var(s)>=0` and `s^2<=s/2` prove every moment pair lies on the right. Conversely, at fixed `mu`, linearly interpolate between the arc point `(mu,mu^2)` and the chord point `(mu,mu/2)`; the latter is obtained by mixing `s=0` and `s=1/2`. This realizes every displayed pair with at most three parameter values.

The domain is **not a polytope**. For every `t` in `[0,1/2]`, the supporting inequality

```text
2t mu - nu <= t^2
```

holds on `D`, because `t^2-2ts+s^2=(t-s)^2>=0`; on the generating arc equality holds only at `s=t`. Thus every arc point is an exposed extreme point. There are infinitely many, whereas a polytope has finitely many extreme points.

**Q2 response:** the finite-simplex moment image is polytopal by direct linearity; the actual unrestricted `m=4` moment domain is a nonpolytopal semialgebraic parabola hull. The tree's use of rectangles to cover a curved domain is therefore geometrically consistent. The listed polyDB collections neither decide nor simplify these facts.

## References supplied by collection `info`

* Matsumoto, Moriyama, Imai, and Bremner, *Matroid enumeration for incidence geometry*, Discrete & Computational Geometry 47(1), 17–43 (2012); and the earlier reverse-search enumeration works named in `Matroids.Small`.
* Geiger, Hashimoto, Sturmfels, and Vlad, *Self-dual matroids from canonical curves*, arXiv:2212.05910, for `Matroids.SelfDual`.
* Aichholzer, *Extremal Properties of 0/1-Polytopes of Dimension 5* (2000), for the 0/1 collections.
* Kreuzer and Skarke, *Complete classification of reflexive polyhedra in four dimensions* (2000), for `Reflexive`.
* Øbro, *An algorithm for the classification of smooth Fano polytopes*, arXiv:0704.0049, for `SmoothReflexive`.
* Paffenholz, *polyDB: A Database for Polytopes and Related Objects*, doi:10.1007/978-3-319-70566-8_23.

## Not settled

This audit does not prove or refute the floor, the tree-metric conjecture, or any numerical bound. It does not claim that absence of a database row refutes a mathematical object. It establishes the two coverage/applicability verdicts above and independently recomputes the small finite `35 / 280 / 1` grid counts.
