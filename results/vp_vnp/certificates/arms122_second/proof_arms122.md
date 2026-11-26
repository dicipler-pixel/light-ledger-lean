# Q >= 0 on arms (1,2,2): an exact certificate

## The result

The five-edge tree **arms (1,2,2)** has centre `O`, one short leaf `X`, and two length-two arms `O-Y-Z` and `O-M-P`. For every map of the 16 matrices to its six vertices and every nonnegative lengths,

    Q = 10 S1 - 9 S2 >= 0.

This is a complete proof, including the exceptional case in which `O` is empty. In that case deleting empty vertices is **not** a valid reduction to five vertices, since `O` has degree three. I use only the established theorem for trees on at most five vertices. I do not use the new matching lemma.

The finite programs are in this directory:

* `full122_certificate.cpp`: centre occupied and all six fibres nonempty;
* `empty122_certificate.cpp`: centre empty and the other five fibres nonempty.

Both use integer and rational arithmetic only. Every returned nonsingular stationary solution is substituted back into all six original equations exactly.

## 1. Cut Gram matrix and folding

Use lengths `a,b,c,d,e` on `O-X`, `O-Y`, `Y-Z`, `O-M`, `M-P`, and write

    S = (X, Y union Z, Z, M union P, P)

for the five oriented splits. A matrix has distance equal to the sum of the lengths of the splits separating its pair. Hence

    Q = w^T G w,  w = (a,b,c,d,e),

where `G_ab` is `10 n1 - 9 n2` and `n_r` counts rank-`r` matrix pairs separated by both cuts. The only nested pairs are positions `(1,2)` and `(3,4)`; the other eight pairs are disjoint.

For a signing, a negative nested entry imposes sign equality and a negative disjoint entry imposes sign inequality. Union-find with parity tests all ten constraints. If they are satisfiable, folding gives

    Q = <p,Lp> + 4 sum_active G_ij w_i w_j >= 0,

because `L = 36I-C` is positive semidefinite and all surviving entries are nonnegative. The exact checks in `audit122_arithmetic.py` verify the grid/rank assignments (72/48), compute

    charpoly(L) = x (x-8)^9 (x-84)^6,

check direct distance against the cut Gram on 30 random rational maps, and check all 32 signings on 12 maps (384 exact folding identities).

`laminar_selftest.cpp` also checks all 65,534 nontrivial cuts and all 42,915,650 ordered disjoint pairs:

    minimum Phi = 24, maximum Phi = 336, maximum |G| = 336.

The last value includes complementary pairs, so it also bounds every off-diagonal entry used below.

## 2. Reduction to two placement enumerations

If every fibre is nonempty, use the first enumeration. If some vertex other than the centre is empty, delete empty leaves and suppress empty degree-two vertices, adding the two incident lengths when suppressing. At most five tree vertices remain, so the established theorem applies. It makes no difference whether `O` is occupied in this reduction.

The only remaining case is `O` empty and all of `X,Y,Z,M,P` nonempty. The centre cannot then be deleted or suppressed: the metric tree still has its degree-three branch and six underlying vertices. The second enumeration handles this case explicitly.

## 3. Exact orbit enumeration

The programs use the established 4 by 4 grid: rank-two matrix pairs share a row or column and rank-one pairs do not. Row and column permutations and optional transpose preserve both pair classes and act transitively on cells.

### 3.1 Centre occupied

Choose a matrix in the centre fibre and move it to cell zero. The normalised labels are

    X,Y,Z,M,P,O = 0,1,2,3,4,5,

with cell zero labelled `5`. There are 72 geometric stabilizer elements and two tree automorphisms (exchange the complete arms `Y-Z` and `M-P`), hence 144 actions.

Relative to cell zero, the remaining cells split invariantly into nine rank-one partners and six rank-two partners. For every assignment on the nine-cell block the program keeps it exactly when lexicographically minimal under all 144 actions and records its stabilizer. It then enumerates assignments on the six-cell block, keeping those canonical under that stabilizer and rejecting non-surjective maps. Whole-map minimality forces first-block minimality; once that is fixed precisely its stabilizer is needed. Thus every orbit is represented exactly once.

`audit_full122.py` independently counts fixed assignments for all 144 actions. Inclusion-exclusion over all six required labels, including the maps that actually use each allowed label subset, and Burnside's lemma give exactly

    first-block representatives                  74,724
    second raw assignments            3,486,322,944
    six-fibre surjective raw          2,392,681,166
    canonical surjective orbits       2,286,045,003.

The canonical number is the independent Burnside number, ruling out omissions and duplicate orbits.

### 3.2 Centre empty

Now the five labels are `X,Y,Z,M,P = 0,1,2,3,4`, with label 5 forbidden. Choose a matrix in the short leaf `X` and move it to cell zero. Again the 72 geometric stabilizer elements and the two long-arm exchanges give 144 actions. The same two-stage lexicographic algorithm applies. `audit_empty122.py` independently gives exactly

    first-block representatives                  15,141
    second raw assignments              236,578,125
    five-fibre surjective raw             200,699,540
    canonical surjective orbits           184,186,477.

The last number again equals the independent Burnside number. Each audit also compares direct tree distances with the split Gram on 1,000 exact rational placements.

## 4. Boundary and interior of the length simplex

Suppose `Q < 0` for some placement. Scale so `a+b+c+d+e=1` and take a negative minimum on the closed simplex.

If any length is zero, contract that edge. A tree with at most five vertices results, so the established theorem gives `Q >= 0`. This covers every boundary face and every degenerate length vector.

Therefore a negative minimum has all five lengths positive. It satisfies the bordered stationary system

    G w = lambda * 1,   1^T w = 1.

Multiplication by `w^T` gives `Q = w^T G w = lambda`. It therefore suffices to rule out solutions with `w>0` and `lambda<0` for all unfolded placement orbits.

The solver handles the alternatives without silently skipping any:

* an inconsistent system has no stationary point;
* a unique solution is accepted only after exact sign tests for all weights and lambda;
* a consistent affine family would be reported as unresolved if lambda were negative; none occurs in either enumeration.

For every nonsingular system the code uses Cramer's rule with integer Bareiss determinants and then computes integer numerators `N_j`. It verifies, in signed 128-bit arithmetic,

    B N = det(B) rhs

for every row of the original bordered matrix `B`. Any discrepancy terminates with an error. Singular determinants fall back to exact rational Gauss-Jordan elimination.

For overflow bounds, every Gram entry is at most 336 in absolute value. Each bordered row has squared norm at most `5*336^2+1 = 564481`. Thus every minor has size at most

    564481^3 = 179865548102096641 < 2^63-1.

Each Bareiss division is exact by construction and every stored intermediate is a corresponding minor, so signed 64-bit minors and signed 128-bit update products suffice. The rational fallback also checks representability before every cast.

## 5. Exact results

The final back-substituting runs in this directory print the following.

### Centre occupied

    FIRST_BLOCK_REPS 74724
    PROCESSED_FIRST_REPS 74724
    CANONICAL_CENTRE_OCCUPIED 2286045003
    FOLDING_PROVED 2275028499
    KKT_TESTED 11016504
    KKT_UNIQUE_NONNEGATIVE_LAMBDA_OR_NONPOSITIVE 11016491
    KKT_UNIQUE_SOLUTIONS_BACKSUBSTITUTED 11016491
    KKT_SINGULAR_CONSISTENT 0
    KKT_INCONSISTENT_OR_ZERO_ROWS 13
    UNRESOLVED_SINGULAR_NEGATIVE_LAMBDA 0
    NEGATIVE_INTERIOR_STATIONARY_POINTS 0

The counts balance: `11016504 = 11016491 + 13`.

### Centre empty

    FIRST_BLOCK_REPS 15141
    PROCESSED_FIRST_REPS 15141
    CANONICAL_EMPTY_CENTRE 184186477
    FOLDING_PROVED 183983697
    KKT_TESTED 202780
    KKT_UNIQUE_NONNEGATIVE_LAMBDA_OR_NONPOSITIVE 202780
    KKT_UNIQUE_SOLUTIONS_BACKSUBSTITUTED 202780
    KKT_SINGULAR_CONSISTENT 0
    KKT_INCONSISTENT_OR_ZERO_ROWS 0
    UNRESOLVED_SINGULAR_NEGATIVE_LAMBDA 0
    NEGATIVE_INTERIOR_STATIONARY_POINTS 0

Thus all non-folded full-face systems are accounted for. No placement has a negative interior stationary value, all boundaries reduce to the established theorem, and the satisfiable cases are nonnegative by folding. Hence `Q >= 0` on all of arms (1,2,2).

## 6. Reproduce

From this directory run

```bash
./run_certificate.sh
```

Set `OMP_NUM_THREADS` or `CXX` if needed. The script builds both programs, runs all exact audits and both complete enumerations, and then `verify_certificate_outputs.py` requires every count above and every zero-failure condition. In this VM the final runs took about 186 seconds (centre occupied) and 14 seconds (centre empty) with four requested threads; other swarm jobs affect wall time. Intermediate trial files are not needed.
