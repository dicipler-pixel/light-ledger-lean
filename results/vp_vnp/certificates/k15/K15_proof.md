# A complete exact certificate for the five-leaf star

**Conclusion.** If `T=K_{1,5}`, then `Q>=0` for all nonnegative leg lengths and
all `x:M_2(F_2)->V(T)`. The computation uses only integer arithmetic. It treats
all singular/zero-length faces analytically, and all five-dimensional interior
faces by exact bordered KKT elimination.

## 1. The finite quadratic forms

Let the leg lengths be `w_1,...,w_5`, let `A_i` be the set of matrices placed
on leaf `i`, and let `A_0` be the set at the centre. Number a matrix by its
bits `a_11 a_12 a_21 a_22`. The script uses `c(u,u)=0` and, for `u != v`,

    c(u,v) = 10  if rank(u-v)=1,   c(u,v) = -9  if rank(u-v)=2.

In particular, nonzero determinant means rank 2. The setup check counts 72 and
48 unordered pairs in the two classes and checks every row sum is 36.

For disjoint `A,B`, write

    G(A,B) = sum_{u in A, v in B} c(u,v),
    Phi(A) = G(A,S\A).

Direct expansion of the star distances gives the exact identity

    Q(w) = w^T G w,
    G_ii = Phi(A_i),     G_ij = G(A_i,A_j)  (i != j).                 (1)

Indeed, a centre--leaf `i` pair contributes `w_i^2`, a leaf `i`--leaf `j`
pair contributes `(w_i+w_j)^2`, and a pair at one vertex contributes zero.
The program also checks (1) against direct original-distance evaluations on
5000 integer-weight random placements.

Let `H` be the graph on the five legs whose edges are the pairs with `G_ij<0`.
If some `w_i=0`, that leg contracts onto the centre. The resulting placement
has at most five distinct occupied vertices, so the established `k<=5` theorem
gives `Q>=0`. Thus only the relative interior of the length simplex remains.

If `H` is disconnected, sum (1) over its components. All terms between
components are nonnegative. The term for a component is obtained by setting
all leg lengths outside that component to zero, and is therefore nonnegative
by the preceding paragraph. It remains to consider connected `H`.

## 2. Connected bipartite triangle-free graphs

For signs `s_i in {+1,-1}`, put `p(u)=s_i w_i` on leaf `i` and `p(u)=0` at the
centre. The path form is

    P_s = sum_{u<v} c(u,v)(p(u)-p(v))^2
        = sum_i Phi(A_i)w_i^2 - 2 sum_{i<j} s_i s_j G_ij w_i w_j.

Consequently

    Q = P_s + 4 sum_{i<j, s_i=s_j} G_ij w_i w_j.                       (2)

`P_s>=0` by the path case (equivalently by positive semidefiniteness of
`36I-C`). If `H` is bipartite, choose its two parts as the signs. Every active
term in (2) then has `G_ij>=0`, so `Q>=0`.

If a connected triangle-free graph on five vertices is non-bipartite, its odd
cycle must be a 5-cycle. Any additional edge is a chord of that cycle and
creates a triangle. Hence its negative graph is exactly `C_5`.

Therefore every connected configuration not handled by (2) is in at least one
of these two sectors:

* `H` contains a negative triangle;
* `H` is exactly a negative `C_5`.

These are the two finite enumerations in `k15_certificate.cpp`.

## 3. Enumeration completeness

**Triangle sector.** Every negative triangle is selected once by requiring
numeric masks `A<B<C`. The other two leaves are selected with `D<E`; the centre
is the remaining mask. The centre is allowed to be empty, a harmless superset
of the required placements. There are 141,568 selected triangles and
478,493,088 resulting placements. Of these, 28,503,536 have connected `H` and
are tested. The others are already settled by the component argument. Several
triangles in one placement cause only harmless repetition.

**`C_5` sector.** For a cycle written `A-B-C-D-E-A`, require all five cycle
entries negative and all five chord entries nonnegative. Require `A` to be the
smallest of the five masks and require `B<E`; this chooses exactly one of the
two orientations, so every exact negative `C_5` placement occurs once. The
script tests 4,955,328 such placements (again including empty centres).

## 4. Exact interior test

Normalize `sum_i w_i=1`. If a form had a negative value, its minimum on the
simplex would be negative. Every proper face is nonnegative by Section 1, so
this minimum would occur with every `w_i>0`. Lagrange's conditions are

    G w = lambda 1,     1^T w = 1,
    Q(w) = w^T G w = lambda.                                          (3)

The script performs integer Gauss--Jordan elimination on the bordered 6 by 7
matrix for (3), using guarded signed 128-bit products and differences. It
reduces rows by exact integer gcds and aborts with `INCOMPLETE` on overflow.
It uses no floating-point operation. Every system in both sectors was uniquely
solvable, so there are no singular KKT families left to analyse. Negative
lambda with positive `w`, and unresolved singular negative families, would
prevent the final PASS and print the masks and rational solution.

The frozen run reports:

    TRIANGLE triangles=141568 assignments=478493088 connected=28503536 \
      disconnected=449989552 KKT=28503536 unique=28503536 \
      singular_consistent=0 inconsistent=0 negative_lambda=5495744 \
      negative_positive=0 singular_needing_LP=0
    C5 placements=4955328 KKT=4955328 unique=4955328 \
      singular_consistent=0 inconsistent=0 negative_lambda=417888 \
      negative_positive=0 singular_needing_LP=0
    PASS: every connected negative graph is covered; no negative \
      full-simplex stationary point exists.

Hence none of the 33,458,864 relevant Gram matrices has a negative interior
stationary point. Together with the face, component, and bipartite arguments,
this proves `Q>=0` on all of `K_{1,5}`.

## 5. Reproduction and audits

From this directory:

    ./run_k15_certificate.sh

The script compiles with `g++ -O3 -std=c++17 -fopenmp` and uses exact integers
only. It checks `Phi(A)=G(A,S\A)>=24` for every nontrivial one of the 65,534
cuts, checks 10,000 pair sums directly, checks the 72/48 class counts, and
performs the 5,000 direct-distance tests before enumerating. The final frozen
run printed:

    SETUP PASS: 72/48 classes, row sums 36, all Phi>=24, 10000 exact cross checks, 5000 direct-Q checks
    Negative ordered disjoint pairs=1779744

An additional independent check, `audit_solver.py`, compared the bordered
solver with Python `fractions.Fraction` elimination on 1,500 randomized
nonsingular systems. All rational solutions and all stationarity identities
matched (`audit_solver.out`). This audit is extra assurance; no floating-point
result is used by the certificate.

**Dependency stated explicitly.** This argument uses the established `k<=5`
theorem for contracted faces, just as authorised in the problem statement. It
does not independently re-run or re-prove that earlier theorem, and it does not
use any of the claimed closed six-vertex shapes.
