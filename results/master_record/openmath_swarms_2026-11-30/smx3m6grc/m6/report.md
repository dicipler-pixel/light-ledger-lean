# polyDB probe Q1: what the binary matroid can and cannot retain

**Scope.** This is member m6's specialised contribution to the vp/vnp probe (Q1): a direct representation-invariance test. The paired member's broader collection audit, including Q2, is not duplicated here. All tree files were read-only.

## Conclusion

The natural binary matroid on the sixteen matrices retains the **linear direct-sum/complementarity** statement, but it does **not** retain either the matrix-rank distance or the extra condition selecting the unique pair whose nonzero vectors are exactly `GL_2(F_2)`. Consequently, an ordinary polyDB matroid record for this natural matroid, even if it existed, could help reframe the complementary-subspace calculation but could not by itself check the full statement in `results/vp_vnp/note_grid_k33.md`. The original `2 x 2` coordinates, or equivalently the determinant/rank labelling, must be supplied as extra data.

This is stronger than a negative database search. It is an explicit statement about information lost by the matroid abstraction. It does not rule out a specially enriched matroid record that includes those extra labels.

## Exact witness

Identify `M_2(F_2)` with `F_2^4` using the note's bit order `(a11,a12,a21,a22)`, and let `M` be the column matroid of all sixteen 4-bit vectors (zero is a loop). Its rank function is

`r_M(X) = dim_{F_2} span(X)`.

Define the linear map

`T(X) = X + a11 E22`.

In coordinates it is `(a,b,c,d) -> (a,b,c,a+d)`, an invertible unitriangular map, and in the note's integer labels it is

`T(x) = x XOR ((x >> 3) & 1)`.

Thus `T` is an automorphism of `M`. The script recomputed `r_M(X) = r_M(T(X))` for every one of the `65,536` subsets `X`, rather than merely checking basis preservation.

Nevertheless, labels `8` and `9` are respectively

`E11 = [[1,0],[0,0]]` and `I = [[1,0],[0,1]]`.

We have `T(0)=0`, `T(8)=9`, and

- `rank_matrix(8-0) = 1`, whereas `rank_matrix(T(8)-T(0)) = rank_matrix(I) = 2`;
- `r_M({0,8}) = r_M({0,9}) = 1`.

Therefore matrix-difference rank is not an invariant of the underlying binary matroid. Algebraically, the missing decoration is the determinant quadratic form: nonzero rank-one and rank-two matrices are respectively the nonzero isotropic and anisotropic vectors, while an arbitrary linear automorphism need not preserve that quadratic form.

## What remains matroid-visible

For the note's subspaces

`U={0,6,11,13}`, `V={0,7,9,14}`,

both have matroid rank two, and direct-sum complementarity is equivalent to

`r_M(U union V) = 4`.

So `U + V = F_2^4` and `U intersection V = 0` are linear/matroid properties once `U,V` are identified as rank-two flats.

The additional condition `(U union V) \ {0} = GL_2(F_2)` is not invariant. Under `T`,

`T(U)={0,6,10,12}`, `T(V)={0,7,8,15}`.

These are again rank-two flats with `r_M(T(U) union T(V))=4`, so they are complementary. But matrices `10` and `12` in `T(U)` have matrix rank one. Thus the automorphic image of the original complementary pair fails the `GL_2` union condition.

As an independent finite recomputation, the script enumerated:

- exactly `35` two-dimensional `F_2` subspaces;
- `280` unordered complementary pairs;
- exactly one complementary pair satisfying the `GL_2` union condition, namely `(U,V)` above;
- the loss of that last property under `T`.

Hence the database-independent check is easy once matrix-rank labels are retained; polyDB is not needed for this 16-element calculation.

## polyDB commands and data source

Commands below were run with `python3` from the project root on **2026-11-30 UTC**, using `.skill/polydb-query/scripts/polydb.py` and its public REST API.

1. **Collection/schema discovery**

   ```sh
   python3 .skill/polydb-query/scripts/polydb.py collections matroid
   python3 .skill/polydb-query/scripts/polydb.py info Matroids.Small
   python3 .skill/polydb-query/scripts/polydb.py fields Matroids.Small
   python3 .skill/polydb-query/scripts/polydb.py info Matroids.SelfDual
   python3 .skill/polydb-query/scripts/polydb.py fields Matroids.SelfDual
   ```

   `Matroids.Small` reports **32,401,446 objects**. Its description says it contains one representative per isomorphism class on at most **12 elements**, with rank at most half the ground-set size, and explicitly says it is missing `(n,r) = (10,4),(10,5),(11,4),(11,5),(12,4),(12,5),(12,6)`. Its sample fields include `BINARY`, `RANK`, `N_ELEMENTS`, `REVLEX_BASIS_ENCODING`, and matroid invariants, not matrix coordinates or determinant labels. The skill warns that other objects may have different fields.

   `Matroids.SelfDual` reports **1,058 objects**, but its description restricts it to identically self-dual matroids on at most **10 elements**, with characteristic-zero realization data. It is not a census for this binary 16-element object.

   The references printed by `info` are: for `Matroids.Small`, Matsumoto--Moriyama--Imai (2007), Matsumoto--Moriyama--Imai--Bremner (2008), and Matsumoto et al., *Discrete and Computational Geometry* **47** (2012), 17-43; for `Matroids.SelfDual`, Geiger--Hashimoto--Sturmfels--Vlad, arXiv:2212.05910 (2022). Both request citation of A. Paffenholz, *polyDB: A Database for Polytopes and Related Objects*, doi:10.1007/978-3-319-70566-8_23.

2. **Coverage and positive control**

   ```sh
   python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=16
   # 0 objects

   python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=15 RANK=4
   # 0 objects

   python3 .skill/polydb-query/scripts/polydb.py count Matroids.SelfDual N_ELEMENTS=16
   # 0 objects

   python3 .skill/polydb-query/scripts/polydb.py count Matroids.Small N_ELEMENTS=8 RANK=4 BINARY=true
   # 106 objects
   ```

   The first three zeros are coverage limitations, **not evidence that these matroids do not exist**. The natural matroid has 16 elements; deleting its zero loop gives the 15-element rank-four `PG(3,2)`, also beyond the stated census. The 106-object count is a positive control showing that the `BINARY=true` filter does return records within scope.

3. **Inspect an actual record and its provenance**

   ```sh
   python3 .skill/polydb-query/scripts/polydb.py get Matroids.Small n8r4_00000269
   ```

   The returned record has `_polyDB.version = "2.1"`, `creation_date = "2016-09-22"`, `_ns.polymake = ["https://polymake.org", "3.6"]`, `N_ELEMENTS=8`, `RANK=4`, `BINARY=true`, and a revlex basis encoding. It has no `F_2` representation matrix or matrix-rank labels. This is evidence about this inspected record; the more general conclusion above comes from the explicit automorphism, not from extrapolating the sample schema to every possible record.

## Verification performed

Run from member m6's directory:

```sh
python3 representation_invariance.py
```

It exited `0` and printed `PASS` for all-subset matroid-rank preservation and for the differing matrix-rank decorations. Its output also reproduced the `35`-subspace and unique-`GL_2`-pair counts and printed `280` complementary pairs. This was an exact integer/XOR/Gaussian-elimination recomputation, not a reading of the tree's claimed check and not a probabilistic test (file: `representation_invariance.py`).

## Not settled

- No independent Q2/polytope-moment-image work is claimed in this specialised report.
- No claim is made that an **enriched** matroid with determinant labels or a different specially constructed combinatorial encoding could never represent the problem.
- The zero-count queries do not refute any mathematical statement, and this report says nothing about the tree-metric conjecture itself.
