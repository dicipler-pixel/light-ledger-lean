# Proof of arms `(1,1,1,2)` (`Q >= 0`)

## Result

Let `T` be the six-vertex tree with centre `R`, three leaves `X1,X2,X3` adjacent to `R`, and a path `R-U-V`. Then

    Q(T,w,x) >= 0

for all nonnegative edge lengths and every map `x` from the 16 matrices to `V(T)`. This closes open shape **(b)**. The finite computation is `b1112_certificate.cpp`; an independent Cramer-rule run and two exact arithmetic audits are described below.

The proof uses the given, established theorem for every tree with at most five vertices. It uses no floating-point computation.

## 1. Cut form and the five Gram entries

Root at `R`, put edge lengths `a,b,c,d,e` on `R-X1`, `R-X2`, `R-X3`, `R-U`, `U-V`, and use the five cuts

    S1={X1}, S2={X2}, S3={X3}, S4={U,V}, S5={V},

with a cut interpreted as its fibre under `x`. Then

    Q = w^T G w,    w=(a,b,c,d,e)^T,
    G_ef = sum_{matrix pairs separated by both cuts} c_ij,
    c_ij = 10 for a rank-1 pair and -9 for a rank-2 pair.

Only `(S4,S5)` is nested; the other nine pairs are disjoint. The file `b1112_arithmetic_audit.py` independently checks this against direct tree distances in 80 exact integer examples. It also checks the grid encoding and all 72/48 rank-class assignments.

## 2. Reduction to finitely many placements

If the image has at most five vertices, the given `k<=5` theorem applies. Otherwise all six fibres are nonempty. The rest of the proof concerns these surjective placements.

Use the `4 by 4` grid described in the problem. Its row and column permutations, and optional transpose, preserve both rank classes. This group is transitive on the 16 cells. Since the centre fibre is nonempty, such a symmetry puts some centre-labelled matrix in cell `(0,0)`. Thus it suffices to enumerate maps with the fixed cell 0 labelled `0` (the centre).

The stabilizer of cell 0 has 72 elements: six row permutations, six column permutations, and optional transpose. The symmetric three short arms give another independent six label permutations. Hence 432 transformations act on the normalized placements. Labels `0,4,5` are fixed and labels `1,2,3` are permuted.

Relative to cell 0, the other cells split invariantly into:

* `B1`: the nine rank-1 partners;
* `B2`: the six rank-2 partners.

The program enumerates lexicographically canonical assignments on `B1` under all 432 actions, stores each assignment's stabilizer, then enumerates assignments on `B2` canonical under that stabilizer and rejects non-surjective assignments. Lexicographic order is `B1` followed by `B2`. Consequently every orbit has exactly one representative: minimality of a whole map implies minimality of `B1`, after which only its stabilizer is used on `B2`.

This is not merely a heuristic quotient. `b1112_burnside_audit.py` independently counts fixed surjective assignments for each of the 432 actions, using inclusion-exclusion over the five missing nonempty-vertex labels. Burnside's lemma gives exactly

    first-block orbits       28,279
    surjective full orbits  762,737,095

which agrees with the generator. This rules out both omissions and duplicate orbits. Normalization before these 432 actions can introduce harmless duplicates when several matrices lie at the centre, but cannot omit a placement.

## 3. Folding removes 98.4 percent of the residue

For each Gram matrix the program runs the exact signed folding test. A negative entry imposes equality of signs on the nested pair `(4,5)` and inequality on each disjoint pair. Union-find with parity decides all ten constraints. If they are satisfiable, choose such a signing and use

    Q = <p,Lp> + 4 sum_active G_ef w_e w_f,    L = 36I-C >= 0.

Every negative entry is inactive, and every surviving entry is nonnegative. Hence `Q>=0`. The arithmetic audit checks the folding identity for 12 placements and all 32 signings of each, and computes exactly

    charpoly(L) = x (x-8)^9 (x-84)^6,

so `L` is positive semidefinite.

The folding test is sufficient, not necessary. The 11,918,534 unsatisfied configurations are therefore tested further, not counted as counterexamples.

## 4. Only the full-dimensional stationary system remains

Suppose some length vector gives `Q<0`. Homogeneity lets us put `sum_e w_e=1`.

If some edge has length zero, contract it. This produces a tree on at most five vertices (and a possibly non-surjective map), so the given theorem gives `Q>=0`, a contradiction. The same argument handles every simplex boundary face, every degenerate length vector, and every repeated location.

Thus a negative minimum must have all five weights strictly positive. At an interior minimizer there is a scalar lambda satisfying the bordered system

    G w = lambda * 1,
    sum_e w_e = 1.
    Consequently Q = w^T G w = lambda.

So it is enough to certify that no configuration has a solution with `w>0` and `lambda<0`.

For each configuration left after folding, `b1112_certificate.cpp` solves this `6 by 6` system by exact rational Gauss-Jordan elimination using 128-bit intermediate products and reduction. It handles the cases as follows:

* **Inconsistent:** there is no interior stationary point.
* **Unique solution:** test exactly whether all five weights are positive and lambda is negative.
* **Consistent affine family:** all bordered solutions have the same lambda. Indeed, if `w1,w2` were solutions with `lambda1,lambda2`, then `(w1-w2)^T G (w1-w2)=0` and `lambda1-lambda2=2(lambda1-lambda2)`, hence `lambda1=lambda2`. Nonnegative lambda is therefore safe even without deciding whether a positive member exists. A negative family is never silently accepted: the program always reports it as unresolved.

The Gram entries are bounded by 336 in absolute value, and all bordered minors are below `6*10^14` by Hadamard's inequality. This both justifies the 128-bit intermediate products and makes overflow checks in the code conservative.

## 5. Exact enumeration result

The complete no-argument run prints:

    FIRST_BLOCK_REPS 28279
    PROCESSED_FIRST_REPS 28279
    SECOND_RAW 1319385024
    SURJECTIVE_SECOND_RAW 870430658
    CANONICAL_SURJECTIVE 762737095
    FOLDING_PROVED 750818561
    KKT_TESTED 11918534
    KKT_UNIQUE_NONNEGATIVE_LAMBDA_OR_NONPOSITIVE 11918532
    KKT_SINGULAR_CONSISTENT 0
    KKT_INCONSISTENT_OR_ZERO_ROWS 2
    UNRESOLVED_SINGULAR_NEGATIVE_LAMBDA 0
    NEGATIVE_INTERIOR_STATIONARY_POINTS 0

The count `11918534 = 11918532 + 2` accounts for every non-folded Gram. There are no unresolved singular systems. Hence no surjective placement has a negative full-dimensional stationary value, and Section 4 gives `Q>=0` for all lengths.

### Independent exact solver audit

Compiling the same enumeration with `-DCRAMER_AUDIT` replaces the nonsingular solve by six Cramer-rule systems, with every determinant computed by integer Bareiss elimination using exact 128-bit intermediates. Sign tests determine positivity and the sign of lambda. Singular determinants still use the rational routine, so the two inconsistent systems are checked independently as well. Its output is byte-for-byte identical to `b1112_certificate.out`. Both full runs took about 4 min 40 s on four threads.

## 6. Reproduce

Run these commands in this member directory:

```bash
g++ -O3 -fopenmp -std=c++17 b1112_certificate.cpp -o b1112_certificate
OMP_NUM_THREADS=4 ./b1112_certificate > b1112_certificate.out

g++ -O3 -fopenmp -std=c++17 -DCRAMER_AUDIT b1112_certificate.cpp -o b1112_cramer_audit
OMP_NUM_THREADS=4 ./b1112_cramer_audit > b1112_cramer_audit.out
diff -u b1112_certificate.out b1112_cramer_audit.out

python3 b1112_burnside_audit.py
python3 b1112_arithmetic_audit.py
```

The programme returns status 0 only after the full enumeration with zero unresolved singular families and zero negative interior stationary points. The two audit scripts use only integers, `Fraction`, and symbolic SymPy operations; the C++ programs use only integer/rational arithmetic.

## Additional simplification (not needed by the enumeration)

For the vertex-slide formula, let `Y` be the fibre at `U`, let `Z` be the fibre at `V`, and let `P=Y disjoint-union Z`. The defect is

    H = Phi(P) - 2G(P,Z) + Phi(Z)
      = Phi(P symmetric-difference Z)
      = Phi(Y).

So the slide defect depends only on the fibre at the degree-two vertex itself. The arithmetic audit checks this form of the slide identity in the same 80 exact examples.
