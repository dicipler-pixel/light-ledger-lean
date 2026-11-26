# The arms `(1,2,2)` case

**Claim.** For the six-vertex tree consisting of a centre with three arms of
lengths 1, 2 and 2, `Q >= 0` for every placement of the 16 matrices and every
nonnegative edge-length vector.

This uses the established `k <= 5` theorem for zero-length boundary faces and
the folding identity stated in the problem. The remaining full-dimensional
case is settled by a complete exact enumeration. All computations use integers,
`__int128`, or `fractions.Fraction`; no floating-point arithmetic is used.

## 1. The five cuts and stationary points

Label the vertices `O,A,B,C,D,E`, with edges

```
OA, OB, BC, OD, DE.
```

Let `a,b,c,d,e` be their lengths. Rooted at `O`, the five edge splits are

```
S0 = A, S1 = B union C, S2 = C, S3 = D union E, S4 = E.
```

The only nested pairs are `(S1,S2)` and `(S3,S4)`; every other pair is
disjoint. For a split `S`, put

```
Phi(S) = G(S,S),   2 G(S,T) = Phi(S) + Phi(T) - Phi(S symmetric-difference T).
```

Then exactly `Q = sum_{i,j} G(S_i,S_j) w_i w_j`. The enumerator builds every
Gram entry from the second formula. The determinant of a nonzero matrix over
`F2` distinguishes rank 2 from rank 1, so the pair weights are integers `-9`
and `10`.

If some length is zero, contract that edge and merge its endpoint fibres. The
restriction of `Q` to this face is precisely an instance on at most five
vertices, and is nonnegative by the established `k <= 5` theorem. Repeating
the contraction handles every boundary face. (All single-edge values also have
`Phi >= 24`, checked directly for all 65536 masks.)

Only `w_i > 0` for all five edges remains. Normalize `sum w_i = 1`. If `Q` has
a negative minimum at an interior point, Lagrange's equations give

```
G w = lambda * 1,   sum w_i = 1,   w > 0,   lambda = Q < 0.       (1)
```

Conversely, any solution of (1) is an explicit negative witness. It therefore
suffices to rule out negative solutions of (1) for every placement.

## 2. Exact exhaustive enumeration

The file `arms122_certificate.cpp` enumerates placements, with no restriction
that the six vertex fibres be nonempty and **with no tree-automorphism
quotient**. Thus the required onto placements are a subset of what is checked.

### Rank-preserving symmetry

Every invertible linear map of the four-bit matrix space which preserves the
determinant form, followed by a translation, preserves every pairwise rank.
The enumerator constructs these maps directly: it finds 72 linear maps and
16 translations, hence a group of 1152 permutations. It checks invariance of
all 256 pair weights for every group element. Passing to such a permutation of
the matrix labels leaves the five-cut Gram matrix unchanged.

The orbit enumerator uses stabilizers of coordinates `0,...,i-1`. At stage
`i`, if `O_i` is the orbit of coordinate `i` under that stabilizer, it imposes

```
colour[i] <= colour[j]   for j in O_i, j > i.                       (2)
```

To see that no group orbit is lost, start with any colouring. Move a matrix of
minimum colour to coordinate 0. At stage `i`, using only elements fixing the
previous coordinates, move a minimum-colour member of `O_i` to coordinate `i`.
All earlier minimum properties are preserved, because the earlier orbits are
invariant under the current stabilizer. The resulting colouring satisfies all
conditions (2), so at least one member of every symmetry orbit is visited.
Several members of an orbit may be visited; that is harmless.

The four jobs are disjoint and exhaustive: the first two colours determine a
pair index `6*colour[0]+colour[1]`, whose residue modulo four selects the job.

### Sufficient tests before the bordered solve

* **Folding.** A negative nested off-diagonal requires equal signs and a
  negative disjoint off-diagonal requires unequal signs. A parity union-find
  decides this system. If it is solvable, every active correction is
  nonnegative, so folding gives `Q >= 0` immediately.
* **Positive definiteness.** Strictly positive leading principal minors are an
  exact Sylvester certificate, hence imply copositivity. Determinants use
  fraction-free Bareiss elimination in signed 128-bit integers.
* **Zero row.** A zero row of `G` forces `lambda=0` in (1), so it cannot hide a
  negative full-face stationary point.

No duplicate-row or tree-symmetry shortcut is used in the final run.

For a remaining matrix, form the bordered integer system

```
[ G   -1 ] [w]   [0]
[ 1^T  0 ] [l] = [1].
```

If its determinant is nonzero, Cramer's rule gives the unique possible
solution. The code checks strict positivity of all five lengths and the sign of
`lambda`, all with integer determinants. If the determinant is zero it records
the Gram matrix for the independent rational treatment below.

## 3. Counts from the complete run

`summarize_certificate.py` reads the four final job records and checks that
these five exhaustive categories add exactly to the candidate total:

| category | exact count |
|---|---:|
| candidates / full Grams formed | 22,781,583,457 |
| closed by folding | 22,706,476,973 |
| positive definite | 54,938,987 |
| nonsingular bordered systems, no negative interior solution | 10,404,655 |
| zero row | 4,910,985 |
| singular bordered occurrences sent to follow-up | 4,851,857 |
| **negative nonsingular solutions** | **0** |
| duplicate-row exclusions | 0 |

The sum is exactly 22,781,583,457. All four `negative_*.txt` files are empty.
The singular Grams deduplicate to **134,605** distinct matrices.

## 4. Singular bordered systems

`verify_singular122.py` independently recomputes every recorded Gram matrix
from its 16 vertex labels and the 120 matrix pairs. It then performs rational
Gauss--Jordan elimination, not a determinant shortcut. The results are:

| singular systems | count |
|---|---:|
| inconsistent | 1 |
| consistent | 134,604 |
| consistent of nullity 1 | 134,136 |
| consistent of nullity 2 | 468 |
| `lambda > 0` | 116,863 |
| `lambda = 0` | 5 |
| `lambda < 0` | 17,736 |

All solutions on one such affine family have the same `lambda`: if
`(w,lambda)` and `(v,mu)` are two solutions, then

```
lambda = (G w)^T v = w^T G v = mu,
```

because `sum v_i = sum w_i = 1`. Thus only the 17,736 negative-lambda families
require an orthant test.

For such a family write `w = w0 + N t`. Strict positivity is a finite set of
strict linear inequalities with rational coefficients. `resolve_singular122.py`
solves them by rational Fourier--Motzkin elimination and, if feasible,
constructs a rational point strictly between the resulting bounds. It verifies
substitution into every bordered equation and evaluates `Q` directly on the
original weighted tree. The complete result is:

```
negative_lambda                 17736
no_positive_member              17736
POSITIVE_NEGATIVE_STATIONARY        0
```

Therefore no singular bordered system supplies a negative interior point.
Together with the empty nonsingular negative outputs and the boundary theorem,
this proves the claim.

## 5. Reproduction and self-tests

From this directory run:

```
bash run_certificate.sh
```

It compiles the two C++ programs, runs the self-tests and four exhaustive jobs,
accounts for every candidate, deduplicates the singular matrices, and runs both
rational singular-system programs. The checked run took about 14 minutes for
the four enumeration processes and about 94 seconds for singular verification.

The separate exact self-tests passed:

* direct recomputation of `Phi` for all 65536 masks;
* 5000 random comparisons of cut-Gram `Q` with direct squared tree distances;
* 5000 parity-union-find comparisons with all 32 sign assignments;
* 3000 Bareiss determinants against independent permutation expansions;
* 200 random placements checked to have a representative satisfying every
  grid-stabilizer constraint (2).

Key outputs are in `certificate_run/summary.out`,
`certificate_run/selftest.out`, `certificate_run/verify_singular.out`, and
`certificate_run/resolve_singular.out`. The last prints
`PASS: no singular negative stationary family meets the positive orthant`.

The only earlier theorem used as a black box is the problem's established
`k <= 5` result. I did not independently redo its multi-billion-placement
enumeration. Folding is used only in its stated signed-walk form, and its
finite sign-selection condition was independently tested as described above.
