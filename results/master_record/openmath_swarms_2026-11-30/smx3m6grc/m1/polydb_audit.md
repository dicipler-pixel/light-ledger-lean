# polyDB audit: the grid matroid and the moment image

**Conclusion.** The named polyDB collections do not currently supply either requested check/classification. This is a scope result, not a proof that no matroidal or polyhedral reformulation exists elsewhere. There are two useful mathematical qualifications: complementarity is matroidal, but the matrix-rank labels are extra data; and a *finite* simplex moment image is manifestly a polytope, whereas the unrestricted $m=4$ **mixture** moment body used by the floor proof is curved and is not a polytope.

Queries were run from the project root on 2026-11-30 using
`python3 .skill/polydb-query/scripts/polydb.py` (script SHA-256 `972c93c190469d56da8e09ea45e1c1ccc5e33aae60d5d48909ab4cafd2ccdd18`). Full stdout, including commands, is in `polydb/collection_info.txt`, `polydb/queries.txt`, and `polydb/polytope_queries.txt`.

## Q1. The sixteen-matrix grid

### The exact matroid and its limits as a reframe

Vectorizing $M_2(\mathbb F_2)$ gives a binary rank-4 matroid on the 16 column vectors. The zero matrix is a loop; deleting it leaves all 15 points of $PG(3,2)$. A two-dimensional subspace $U$ and a candidate complement $V$ are genuinely matroidal data: $U\cap V=0$ and $U+V=M_2(\mathbb F_2)$.

The rank metric is additional structure. Matrix rank is the rank of a $2\times2$ determinant form, not rank in this vector matroid (every nonzero matrix is a rank-one projective point). More sharply, swapping input bits 0 and 1 is an invertible linear coordinate permutation, hence an automorphism of the full binary vector matroid. It sends the matrix `9` (identity, matrix rank 2) to `10` (matrix rank 1). Thus no property of the bare matroid alone can retain the rank-1/rank-2 partition. One can add the determinant quadric (the nine rank-1 nonzero matrices are its singular projective points), but that is extra quadratic-form data not stored by these matroid collections.

As a separate exact check, `polydb/check_grid_independent.py` recomputed:

```text
35 subspaces; 280 unordered complementary pairs; unique GL pair
U = [0, 6, 11, 13] V = [0, 7, 9, 14]
all 120 pairs: matrix rank 2 iff same row or column
matroid automorphism 9 -> 10 sends matrix rank 2 -> 1: rank labels are extra data
PASS
```

This independently confirms the finite enumeration in `results/vp_vnp/note_grid_k33.md`; it says nothing about the note's general tree-metric conjecture.

### Collections, exact queries, and completeness

`collections matroid` returned `Matroids.SelfDual`, `Matroids.Small`, `Polytopes.Combinatorial.CombinatorialTypes`, and `Tropical.TOM`. The latter two are respectively small combinatorial polytope types (arising from oriented-matroid enumeration) and the 71 known non-realisable tropical oriented matroids with $n=6,d=3$ or $n=d=4$; neither is a binary rank-4 census on 15/16 elements.

`info Matroids.Small` reports **32,401,446 objects**, one representative per isomorphism class for $n\le12$ and rank at most $n/2$, with a stored `DUAL`. It explicitly lists missing $(n,r)=(10,4),(10,5),(11,4),(11,5),(12,4),(12,5),(12,6)$, and says that $(10,4)$ properties are incomplete in the collection. Thus $n=15,16$ is outside scope, not merely absent after a search.

Commands and results:

```text
python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=16 RANK=4 BINARY=true
  0 objects
python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=16 RANK=4 BINARY=true N_LOOPS=1
  0 objects
python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=15 RANK=4
  0 objects
python3 .skill/polydb-query/scripts/polydb.py count Matroids.SelfDual N_ELEMENTS=16 RANK=4
  0 objects
```

Positive controls show that the query interface and in-range binary data are usable:

```text
... count Matroids.Small N_ELEMENTS=12 RANK=3 BINARY=true
  507 objects
... find Matroids.Small N_ELEMENTS=7 RANK=3 BINARY=true N_LOOPS=0 N_BASES=28 \
    --fields N_ELEMENTS,RANK,BINARY,N_LOOPS,N_BASES --limit 5
  n7r3_00000013   (1 matching object; the Fano matroid's 28 bases)
... find Matroids.Small N_ELEMENTS=4 RANK=2 BINARY=true N_LOOPS=1 N_BASES=3 \
    --fields N_ELEMENTS,RANK,BINARY,N_LOOPS,N_BASES --limit 5
  n4r2_00000003   (1 matching object)
```

The last control is the local type of either four-element 2-subspace, including its zero-vector loop. So polyDB can identify small local blocks, but not their assembled rank-4, 16-element object or the extra determinant labels.

`info Matroids.SelfDual` reports **1,058 objects**, at most 10 elements and rank equal to half the ground-set size; its realization-space fields concern characteristic zero, notwithstanding the sample's separate `BINARY` flag. It cannot supply the requested object either.

**Q1 answer: no current collection checks the full grid statement.** Complementarity admits a matroidal reframe, and small local binary blocks are retrievable; the full ground set is out of scope and the matrix-rank relation requires additional non-matroid data.

## Q2. Moment images of kernel simplices

### What follows directly, without a database

If $x_1,\ldots,x_m$ are fixed real numbers and $p$ ranges over the ordinary simplex, then
$$p\mapsto \left(\sum_i p_ix_i,\sum_i p_ix_i^2\right)$$
is linear. Its image is exactly $\operatorname{conv}\{(x_i,x_i^2):i=1,\ldots,m\}$, a finite-vertex polygon (allowing coincidences if the $x_i$ repeat). **In this literal finite-simplex interpretation the image is always a polytope**, whether or not a polygon is catalogued in polyDB.

This is not the whole unrestricted $m=4$ mixture domain. All symmetric length-4 kernels are $p(s)=(s,1/2-s,1/2-s,s)$, $0\le s\le1/2$. Arbitrary finite mixtures have moments $\mu=\mathbb E[s]$ and $\nu=\mathbb E[s^2]$, hence
$$\mathcal D=\operatorname{conv}\{(s,s^2):0\le s\le1/2\}
=\{0\le\mu\le1/2,\ \mu^2\le\nu\le\mu/2\}.$$
The upper inequality follows from $s^2\le s/2$ and the lower is Jensen; endpoint mixtures plus vertical convexity prove the displayed equality. For each $t\in[0,1/2]$, every point of $\mathcal D$ satisfies
$$\nu-2t\mu+t^2\ge0,$$
because $\mathbb E[(s-t)^2]\ge0$; equality at $(t,t^2)$ exposes that arc point around the moment curve. Infinitely many distinct exposed points make $\mathcal D$ a curved, non-polyhedral convex semialgebraic set. The exact-rectangle cover used by the $m=4$ proof is therefore consistent with the geometry; polyDB is not needed to decide polyhedralness here.

### Collection probes

The three 0/1 collections' `info` pages describe 0/1 polytopes up to combinatorial, geometric (rotation/reflection), or lattice equivalence. They do not describe a classification of arbitrary real semialgebraic moment bodies. A dimension query on the lattice collection returned observed values `1,2,3,4,5`.

```text
... count Polytopes.Lattice.01Polytopes DIM=2
  2 objects
... count Polytopes.Combinatorial.01Polytopes DIM=2
  2 objects
... count Polytopes.Geometric.01Polytopes DIM=2
  2 objects
... count [each of those three collections] DIM=2 N_VERTICES=5
  0 objects in each
... count Polytopes.Lattice.01Polytopes DIM=2 N_VERTICES=4
  1 object (positive control)
```

For five distinct $x_i$, strict convexity makes all five parabola points extreme, so the finite moment polygon is a pentagon. The zero counts illustrate why one cannot look up that realization in the 0/1 collections. They do not contradict the direct proof that it is a polytope.

`info Polytopes.Lattice.Reflexive` says **dimension 4 only** and reports 473,800,776 objects. `count ... DIM=2` returned 0. A broad `count ... DIM=4` was not used as a result: polyDB returned **HTTP 504**; no retry or numerical claim is based on that timed-out command.

`info Polytopes.Lattice.SmoothReflexive` describes smooth reflexive lattice polytopes through dimension 9. The two-dimensional query returned exactly five records:

```text
F.2D.0: N_VERTICES=3, F_VECTOR=[3,3]
F.2D.1: N_VERTICES=4, F_VECTOR=[4,4]
F.2D.2: N_VERTICES=4, F_VECTOR=[4,4]
F.2D.3: N_VERTICES=5, F_VECTOR=[5,5]
F.2D.4: N_VERTICES=6, F_VECTOR=[6,6]
```

`F.2D.3` is saved in `polydb/F.2D.3.json`; its record is `REFLEXIVE=true`, `SMOOTH=true`. Such a pentagon record does not test whether a prescribed real convex body is a moment image, and it cannot contain the infinitely-exposed curved domain $\mathcal D$. Neither Reflexive collection supplies a general moment-realization criterion.

**Q2 answer: no named collection answers the requested moment-body classification.** The finite-simplex case is settled more simply by convexity, and the actual unrestricted $m=4$ moment body is proved non-polyhedral above. The database is consequently unnecessary for the former and inapplicable to the latter.

## Sources named by the collection metadata

* Yoshitake Matsumoto, Sonoko Moriyama, Hiroshi Imai, David Bremner, the small-matroid census; including *Matroid enumeration for incidence geometry*, Discrete & Computational Geometry 47 (2012), 17–43.
* Geiger, Hashimoto, Sturmfels, Vlad, *Self-dual matroids from canonical curves*, arXiv:2212.05910.
* Oswin Aichholzer, *Extremal Properties of 0/1-Polytopes of Dimension 5* (2000), and the source links printed by the collection metadata.
* Maximilian Kreuzer and Harald Skarke, *Complete classification of reflexive polyhedra in four dimensions* (2000), DOI `10.48550/arXiv.hep-th/0002240`; Mikkel Oebro, *An algorithm for the classification of smooth Fano polytopes*, arXiv:0704.0049.
* A. Paffenholz, *polyDB: A Database for Polytopes and Related Objects*, DOI `10.1007/978-3-319-70566-8_23`.

No prover, external mathematical classification, or completeness beyond each collection's own description is claimed. “No record” here never refutes a structure outside polyDB.
