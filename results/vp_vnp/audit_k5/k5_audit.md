> *Archived verbatim. Its phrase "the three open six-vertex shapes" is the count at the time of
> writing; five of the six are now proved — see [`../note_grid_k33.md`](../note_grid_k33.md) §6.*

# Independent exact audit of the five-vertex theorem

## Result

For every placement of the 16 matrices and every nonnegative edge lengths, `Q >= 0` on every tree with at most five vertices. Paths are the positive-semidefinite line form. The four-vertex star certificate was re-run, and both non-path five-vertex shapes were independently enumerated and checked with integer/rational arithmetic. No counterexample or unresolved singular system was found.

This is an audit of an established case, not a solution of any of the three open six-vertex shapes.

## Common exact criterion

For a fixed placement and tree shape, `Q(w)=w^T G w`. On a simplex face, a negative global minimum with minimal support has a relative-interior stationary point

    G_F w = lambda 1,   sum(w)=1,   w>0,   Q(w)=lambda.

For four edges, the program solves the 5 by 5 bordered system by 64-bit Bareiss determinants and Cramer's rule. If its determinant is nonzero, there is a unique candidate and the test is exact. All proper faces have at most three edges and are covered by the four-vertex theorem. In a singular solution family all critical values coincide: subtracting two bordered solutions and using the same algebraic argument as in the repository's singular-KKT lemma proves this. Thus recording a nonnegative common lambda is enough; positivity of a particular family member is not needed.

All Gram entries are bounded by 1200 in absolute value, so the displayed 5 by 5 determinants are far inside signed 64-bit range. No floating-point operation occurs in any certificate decision.

## Four-vertex star (`audit_star4.cpp`)

An independent rerun of the repository's complete certificate produced

    ordered nonempty disjoint cut pairs: 42915650
    negative cut pairs: 1779744; bad two-cut forms: 0
    C expansions after negative pairs: 461719040
    three-cut interior tests: 11304752
    no interior=483360 positive interior=10821200 zero SOS=192 negative=0 unknown=0
    CERTIFICATE: PASS

The only singular triple is the explicitly recognized positive-semidefinite matrix with diagonal 48 and off-diagonal -24.

The older `small_trees.py` sampling script is not itself sound: it tests a binary face only at equal weights, whereas unequal diagonal entries require `G_ij^2 <= G_ii G_jj` when `G_ij<0`. The actual star certificate uses the latter test, so this defect does not affect the theorem.

## Five-vertex star K_{1,4} (`audit_star5.cpp`)

Let the four disjoint leg blocks be A,B,C,D. If the graph of negative off-diagonal Gram entries is disconnected, discard its nonnegative intercomponent terms. Every remaining component has at most three variables and is nonnegative by a proper face. If the graph is bipartite, folding with opposite signs on its two parts makes every negative entry inactive. Therefore only a connected non-bipartite negative graph remains. On four vertices it contains a negative triangle, with the fourth leg attached by a negative edge.

The code enumerates every such triangle ABC, using the integer order A<B<C only to remove its six permutations, and every nonempty D in the remainder having at least one negative edge to A,B,C. This includes every centre block, including the empty one. The full four-variable KKT system is checked; all proper faces are already proved.

Exact output:

    negative triangles (A<B<C): 141568
    connected non-bipartite representatives (triangle multiplicities retained): 1624112
    strictly interior full-face stationary points: 725792; lambda>=0: 725792
    singular bordered systems: 0; distinct singular Grams: 0
    CERTIFICATE (modulo proper-face/star4 and folding arguments): PASS

The candidate count retains multiplicity when a negative graph contains several triangles. It should not be compared as a counting convention with a graph-isomorphism quotient.

## Five-vertex T (`audit_t5.cpp`)

Root at the degree-three centre. Let A be the outer split of the long arm, B the nested split of the whole long arm, and C,D the two other leaf splits. Only AB is nested; all other pairs are disjoint.

Three signings reduce the unresolved cases to three finite patterns:

* Signs `(+,+,-,-)` leave only CD active. Hence a residual case has `G_CD<0`.
* Signs `(+,+,+,-)` leave only AC and BC active. Hence a residual case has a negative entry among AC,BC.
* Signs `(+,+,-,+)` leave only AD and BD active. Hence a residual case has a negative entry among AD,BD.

If A supplies both negative cross entries, the placement has pattern I: `AC,AD,CD<0`. If B supplies both, it has pattern II: `BC,BD,CD<0`. Otherwise, after interchanging C,D, it has AC and BD negative. In an unsatisfiable case of this last kind, AB must also be negative: without the AB equality constraint the remaining negative inequalities form a bipartite path. Thus pattern III is `AB,AC,CD,BD<0`.

The enumeration is exhaustive for these patterns:

* I: choose disjoint A,C,D with AC,AD,CD negative and C<D; replace B by `A|U` for every U outside `A|C|D`.
* II: choose disjoint B,C,D with BC,BD,CD negative and C<D; enumerate every subset A of B, including 0 and B.
* III: put `E=B^c`; enumerate disjoint A,E with `G(A,E)<0`, then disjoint C,D inside E with AC,CD,BD negative. Here B is the complement of E.

For each candidate the full bordered KKT system is tested exactly. Output:

    phase 1: candidates=82056192 interior_lambda_nonnegative=8914416 singular=424704
    phase 2: candidates=5697504 interior_lambda_nonnegative=3507552 singular=424800
    phase 3: candidates=1870704 interior_lambda_nonnegative=1714032 singular=0
    TOTAL candidates=89624400 interior_lambda_nonnegative=14136000 singular=849504 distinct singular records=424800
    NONSINGULAR CERTIFICATE: PASS

The placement records contain repetitions across frustration types. They reduce to 469 distinct singular Gram matrices. `audit_t5_singular.py` resolves every one rationally with sympy:

    distinct singular Grams: 469
    family: 469
    family_lambda_nonnegative: 469
    family_lambda_positive: 467
    family_lambda_zero: 2
    VERDICT: PASS

All 469 were consistent solution families; there were no additional unique or inconsistent cases. The common-value lemma makes this a complete treatment, not a search for positive parameter choices.

## Reproduction

From `.ultramath/smwxk224z/m4/`:

    g++ -O3 -std=c++17 -fopenmp audit_star4.cpp -o audit_star4
    OMP_NUM_THREADS=4 ./audit_star4
    g++ -O3 -std=c++17 -fopenmp audit_star5.cpp -o audit_star5
    OMP_NUM_THREADS=4 ./audit_star5
    g++ -O3 -std=c++17 -fopenmp audit_t5.cpp -o audit_t5
    OMP_NUM_THREADS=4 ./audit_t5
    python3 audit_t5_singular.py

The saved `.out` files contain the runs reported above.
