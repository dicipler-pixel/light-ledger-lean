# Arms $(1,1,1,2)$: a finite exact proof of $Q\ge 0$

## 1. The tree and the edge quadratic form

Let the six vertices be $O,X_1,X_2,X_3,U,V$, where $O$ is the centre,
$O X_i$ are the three short arms, and $O-U-V$ is the long arm.  The five edge
lengths are $a_1,a_2,a_3,d,e\ge0$.  Root at $O$.  Writing $A_i$ for the set of
matrices placed at $X_i$, $Y$ for the set placed at $U$, and $Z$ for the set
placed at $V$, the rooted split masks are

$$S_i=A_i\quad(i=1,2,3),\qquad D=Y\mathbin{\dot\cup}Z,\qquad Z.$$

For the unordered matrix pairs define $c_{xy}=10$ when
$\operatorname{rank}(x-y)=1$, $c_{xy}=-9$ when the rank is $2$, and $c_{xy}=0$
when $x=y$.  For two masks $S,T$, put

$$G(S,T)=\sum_{\{x,y\}:\ \delta_S(x,y)=\delta_T(x,y)=1}c_{xy},$$

where $\delta_S(x,y)=1$ exactly when $S$ separates $x,y$.  Also
$\Phi(S)=G(S,S)$.  Expanding the square of the tree distance in cut
indicators gives the exact integer identity

$$Q=\sum_{i,j=1}^5 a_i a_j G_{ij},\qquad G_{ij}=G(S_i,S_j),$$

where $(a_4,a_5)=(d,e)$ and $(S_4,S_5)=(D,Z)$.

For a disjoint pair $S,T$ of split masks, $G(S,T)=\Psi(S,T)$, where
$\Psi(S,T)=\sum_{x\in S,y\in T}c_{xy}$.  For the unique nested pair,

$$G(D,Z)=\Psi(Z,D^c).$$

The script computes these entries from the 120 matrix pairs, not from the
bit-index grid encoding.  Its pre-run checks verify 72 rank-one pairs, 48
rank-two pairs, every $\Phi(S)$ against the direct cut sum, and 1,000 direct
six-vertex distance calculations against the Gram quadratic (including zero
and signed test lengths; the actual theorem uses $a_i\ge0$).

There are two placement regimes in the finite census.  The first has all six
fibres nonempty.  The second has the centre fibre empty and all five other
fibres nonempty.  This second regime is essential: the empty centre has degree
four and is a required Steiner vertex, so its metric minimal subtree still has
six vertices and is **not** a five-vertex instance.

If instead one of the five non-centre fibres is empty, the established
$k\le5$ theorem applies by explicitly changing the tree.  An empty short arm
or empty $V$-leaf is deleted; if the degree-two fibre $Y$ is empty, suppressing
its vertex and adding the two incident lengths gives a single edge.  Each
operation gives a weighted tree with at most five vertices, regardless of
whether the centre fibre is empty.  These tree operations, not a mere count
of image points, justify the reduction.  Together with the two census regimes,
they cover **all maps**.

On any proper simplex face, set some lengths to zero and contract those edges.
This gives a tree instance with at most five structural vertices, so every
proper face is nonnegative by $k\le5$, including within the empty-centre
placement regime.  Thus only the strictly positive five-length simplex face
remains.

## 2. Negative graph, disconnected cases, and folding

Let $\Gamma$ be the graph on the five edges with an edge $ij$ whenever
$G_{ij}<0$.

If $\Gamma$ is disconnected, group its vertices into components.  Between
components $G_{ij}\ge0$, so their cross contribution is nonnegative on the
length orthant.  Each component has at most four vertices.  Its principal
quadratic is the original tree instance with the other edge lengths set to
zero, and is nonnegative by the $k\le5$ theorem.  Hence only **connected**
$\Gamma$ needs enumeration.

For a signing $s_i\in\{\pm1\}$ of the folded path, the folding identity is

$$Q=\langle p,Lp\rangle+4\sum_{ij\ \mathrm{active}}G_{ij}a_i a_j,
\qquad L\succeq0.$$

An unordered disjoint pair is active when its signs agree; the nested pair
$D,Z$ is active when its signs disagree.  Consequently every negative
disjoint entry imposes the inequality constraint $s_i\ne s_j$, and a negative
$D,Z$ entry imposes $s_D=s_Z$.  If this system is satisfiable, every active
term has nonnegative coefficient and $Q\ge0$.  It remains to exhaust connected
**frustrated** (unsatisfiable) systems.  The program independently checks the
parity implementation against all 32 signings on every one of the $2^{10}$
possible negative graphs.

## 3. Why three finite sectors cover everything

### Case I: $G(D,Z)\ge0$

All constraints are inequalities, so frustration means that $\Gamma$ is
non-bipartite.  A non-bipartite graph on five vertices has an odd cycle of
length three or five.

* A triangle cannot contain both $D,Z$ (their entry is nonnegative), and hence
  consists of three pairwise disjoint rooted split masks.  This is the
  **disjoint-triangle sector**.
* If there is no triangle, the odd cycle is a five-cycle.  Since $D,Z$ are
  nonadjacent in $\Gamma$, the cycle, up to dihedral ordering, has the form

  $$D-X-Z-Y_1-Y_2-D,$$

  where $X,Y_1,Y_2$ are the three short-arm splits.  Renaming the degree-two
  fibre and leaf fibre as $Y,Z$ respectively, as above, the negative path
  $X-Z-Y_1-Y_2$ is four pairwise disjoint nonempty sets.  This is the
  **$C_5$ path sector**.

### Case II: $G(D,Z)<0$

The signs of $D,Z$ must be equal.  Contract those two vertices of the signed
constraint graph to $M$.  Every remaining constraint is an inequality.  The
contracted graph has vertices $M,A_1,A_2,A_3$, and non-bipartiteness forces a
triangle.

If the triangle is $A_1A_2A_3$, it is a disjoint negative triangle.  Otherwise
it is $MPQ$, where $P,Q$ are short-arm splits, $G(P,Q)<0$, and each of $P,Q$
has a negative entry to $D$ or $Z$.  If there is a common choice $T\in\{D,Z\}$
with $G(P,T)<0$ and $G(Q,T)<0$, then $P,Q,T$ form a disjoint negative
triangle.  Otherwise each of $P,Q$ has exactly one negative entry among its two
entries to $D,Z$, their choices differ, and after interchanging $P,Q$ if needed

$$G(P,D)<0,\quad G(P,Z)\ge0,\qquad
 G(Q,Z)<0,\quad G(Q,D)\ge0.$$

Since $D=Y\mathbin{\dot\cup}Z$, these imply the three inequalities

$$\Psi(Y,P)<0,\qquad \Psi(P,Q)<0,\qquad \Psi(Q,Z)<0.$$

Thus the defining negative path is $Y-P-Q-Z$.

These four sets are pairwise disjoint and nonempty.  This is the **mixed
path sector**.  There are no additional odd-cycle types on four contracted
vertices.

The program exhaustively checks this graph classification for all $2^{10}$
negative graphs.  The independent Python audit checks it again using a separate
implementation.

## 4. Enumeration of the sectors

Every mask is a 16-bit integer; bitwise union corresponds to disjoint union.
The subroutine `process` accepts a five-split tuple $(A_1,A_2,A_3,D,Z)$ and
checks connectedness, frustration, and the remaining simplex face exactly.

### Disjoint triangles

There are 141,568 unordered triples $M_0<M_1<M_2$ of pairwise disjoint,
pairwise negatively coupled masks.  The numeric ordering is only a way to avoid
duplicates; it is invariantly defined by the integer bit mask.  The permutation
of the three short arms is a tree automorphism, so their numeric order can be
used without loss of generality.

* Neither $D$ nor $Z$ in the triple: the triple is the three short arms.
  Partition the remainder into the degree-two fibre, long-leaf fibre, and
  centre, all nonempty (sector 0).
* Exactly one triple member is $D$: try each of the three choices.  The other
  two masks are ordered short arms.  Subdivide $D$ into the two nonempty
  fibres $Y,Z$, and partition the outside masks between the remaining arm and
  centre, both nonempty (sectors 1--3).
* Exactly one triple member is $Z$: try each of the three choices.  Partition
  the outside masks into the nonempty degree-two fibre, remaining arm, and
  centre (sectors 4--6).

These seven cases allow other negative triangles too.  Duplicate visits are
intentional and harmless.

### The two path sectors

Enumerate ordered negative paths $P_1-P_2-P_3-P_4$ on four pairwise disjoint
nonempty masks.  There are 98,149,824 such paths.

* **Mixed:** put $(Y,P,Q,Z)=(P_1,P_2,P_3,P_4)$, and split the remaining masks
  into the last short arm and centre.  The five defining sign conditions are
  checked before the final stationary test.
* **$C_5$:** put $(X,Z,Y_1,Y_2)=(P_1,P_2,P_3,P_4)$ and split the remaining
  masks into the degree-two fibre and centre.  In terms of the saved cross
  sums $ab=\Psi(P_1,P_2)$, $bc=\Psi(P_2,P_3)$ and $bd=\Psi(P_2,P_4)$, the last
  three cycle conditions are exactly

  $$ab+\Psi(R,P_1)<0,\qquad bd+\Psi(R,P_4)<0,$$
  $$ab+bc+bd+\Psi(P_2,\mathrm{outside})-\Psi(P_2,R)\ge0,$$

  where $R$ is the degree-two fibre.  The last formula is $G(D,Z)$ because
  $Z$'s cross sum to the centre and $R$ is $\Psi(P_2,\mathrm{outside})$, and
  the centre is `outside minus R`.

Again, overlapping sectors and duplicate representatives are permitted.

The `emptycentre` mode repeats exactly these graphs and loops with the centre
mask forced to zero.  In triangle sector 0 it only subdivides the remaining
mask into the two nonempty long-arm fibres.  In sectors 1--3 the entire
outside mask is the remaining short arm.  In sectors 4--6 it is subdivided
into the degree-two fibre and remaining arm, and the nested split is
$D=U\mathbin{\dot\cup}Z$ (in particular, not the outside mask $U\cup R$).
In both path sectors the outside mask is forced to be the remaining arm or
degree-two fibre.  Every call to `process` independently asserts that the
three arms, degree-two fibre, and long-leaf fibre are nonempty and pairwise
disjoint, and that $Z\subset D$.  An invalid tuple increments the failure
counter and cannot enter the census.

## 5. Exact KKT test, with singular faces explicitly accounted for

Homogeneity permits minimizing the quadratic on $\sum_i a_i=1$.  At an interior
stationary point of the five-edge face,

$$Ga=\lambda\mathbf1,\qquad \mathbf1^Ta=1,
\qquad Q(a)=a^TGa=\lambda.$$

For nonsingular $G$, let $d=\det G$ and $v=\operatorname{adj}(G)\mathbf1$;
then $Gv=d\mathbf1$.  Put $V=\sum_i v_i$.  If $V=0$, there is no finite
stationary point, because $\mathbf1^TG^{-1}\mathbf1=V/d=0$.  If $V\ne0$, the
unique stationary solution and value are

$$a_i=\frac{v_i}{V},\qquad \lambda=\frac dV.$$

The code tests exact signs of all five weights and of $\lambda$.  A positive
weight vector with $\lambda<0$ would be logged as a counterexample.  If
$\det G=0$, the code logs the complete split tuple and Gram for a separate
rational bordered-system analysis.  **No determinant-zero matrix occurred.**
Likewise no $V=0$ case occurred.  Therefore the singular/affine-family argument
is vacuous here, rather than skipped.

`det_and_v` uses fraction-free Bareiss elimination on $[G\mid\mathbf1]$ and
exact back-substitution in $Gv=d\mathbf1$.  Every determinant/adjugate formula
is tested before enumeration against the permutation definition on fixed
integer matrices.  More importantly, during every one of the 391,446,016
actual KKT checks, the code substitutes $v$ back into all five original
vector equations $Gv=d\mathbf1$.  There were zero equation failures.

### Integer overflow bounds

Every initial entry obeys $|G_{ij}|\le10\cdot72+9\cdot48=1152$.  Bareiss
entries and cofactors are minors of order at most five.  A deliberately crude
Leibniz bound is

$$5!\,1152^5=243,468,982,907,043,840<2^{58},$$

so the signed 64-bit stored integers are far from overflow.  Products before
exact division use signed `__int128`; even squaring the preceding crude bound
is below $2^{117}$, with ample room for sums and back-substitution.  If either
back-substitution divisibility or denominator consistency failed, or an
equation substitution failed, the run would not pass.

## 6. Complete census and result

Counts below include duplicate visits by design.  `KKT` is the number of
connected frustrated instances that reached the exact full-face test; all
other generated instances were disconnected and reduced to $k\le5$.  No
connected sector instance was folding-satisfiable, as predicted by the sector
construction.  The first table is the all-six-fibres-nonempty regime.

| sector | generated | disconnected | exact full-face KKT |
|---|---:|---:|---:|
| disjoint triangle 0 | 929,917,248 | 916,599,808 | 13,317,440 |
| disjoint triangle 1 | 92,684,832 | 83,688,918 | 8,995,914 |
| disjoint triangle 2 | 209,968,544 | 188,968,030 | 21,000,514 |
| disjoint triangle 3 | 299,807,872 | 269,753,516 | 30,054,356 |
| disjoint triangle 4 | 929,917,248 | 836,947,824 | 92,969,424 |
| disjoint triangle 5 | 929,917,248 | 841,531,892 | 88,385,356 |
| disjoint triangle 6 | 929,917,248 | 844,476,556 | 85,440,692 |
| mixed path | 49,757,472 | 28,404,576 | 21,352,896 |
| $C_5$ path | 25,083,360 | 0 | 25,083,360 |
| **surjective total** | **4,396,971,072** | **4,010,371,120** | **386,599,952** |

The centre-empty, five-other-fibres-nonempty mode gives:

| sector | generated | disconnected | exact full-face KKT |
|---|---:|---:|---:|
| disjoint triangle 0 | 27,068,928 | 27,009,376 | 59,552 |
| disjoint triangle 1 | 852,976 | 844,254 | 8,722 |
| disjoint triangle 2 | 1,663,024 | 1,645,108 | 17,916 |
| disjoint triangle 3 | 2,332,096 | 2,305,646 | 26,450 |
| disjoint triangle 4 | 27,068,928 | 25,427,544 | 1,641,384 |
| disjoint triangle 5 | 27,068,928 | 25,666,956 | 1,401,972 |
| disjoint triangle 6 | 27,068,928 | 25,783,212 | 1,285,716 |
| mixed path | 991,728 | 588,528 | 403,200 |
| $C_5$ path | 1,152 | 0 | 1,152 |
| **empty-centre total** | **114,116,688** | **109,270,624** | **4,846,064** |

The exact combined result is

* determinant-zero Gram matrices: **0**;
* no-stationary ($V=0$) matrices: **0**;
* exact full-face KKT systems across both placement regimes: **391,446,016**;
* stationary points not strictly interior to the full face: **338,107,120**;
* strictly positive stationary points: **53,338,896**;
* strictly positive stationary points with $\lambda<0$: **0**;
* equation-substitution failures: **0**.

Together with the proper-face, disconnected-component, and folding arguments,
this proves $Q\ge0$ for every nonnegative length vector and for **every map**,
including those with an empty centre fibre.  A negative value anywhere on the
nonnegative cone would, after normalization, have a negative face-interior
minimum.  Proper faces are covered by $k\le5$, and the full face is exhausted
above.  $\qquad\blacksquare$

## 7. Reproduction and independent audit

Run `sh run_certificate.sh` from this directory.  It compiles
`certify_1112.cpp`, runs the surjective path/triangle parts and the separate
empty-centre census on four OpenMP threads, and runs `independent_audit.py`.
In the recorded end-to-end run the three enumeration phases took 17.2, 170.4
and 8.6 seconds on the supplied VM, all using exact integer arithmetic.  OpenMP wall-clock
readings are timings only and are not used in any mathematical decision.
`test_core.py` independently verifies the grid conventions, the direct tree
formula, and the signed folding identity.

The exhaustive run logs a sparse deterministic sample of KKT matrices.
`independent_audit.py` uses `fractions.Fraction`, not any C++ determinant code,
to rebuild all 3,887 sampled placements and Gram matrices (including 38 with
an empty centre), solve their bordered systems, and recompute $Q$ directly
from original tree distances. All 3,887 audits passed.  Of these, 546 sampled
stationary points had strictly positive weights; all had $\lambda\ge0$, and
the smallest sampled positive $\lambda$ was $53549964/12648049$.  The exact
sampled identities vary with OpenMP scheduling; all census decisions do not.
This sample audit is supplementary: the
exhaustive argument uses the full exact C++ census and its all-equation
substitution checks.

Full outputs are in `results/path_full.out`, `results/triangle_full.out`,
`results/emptycentre_full.out`, and `results/independent_audit.out`.  All six
singular/negative output files are empty.
