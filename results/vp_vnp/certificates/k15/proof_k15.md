# Exact proof of the six-vertex star case $K_{1,5}$

## Result

For every map of the 16 matrices to the vertices of $K_{1,5}$, and every nonnegative
vector of five edge lengths, $Q=10S_1-9S_2\ge 0$.  Empty centre or empty leaf
fibres are allowed; in particular this covers every boundary face.  The only
external result used is the established theorem for trees with at most five
vertices.

The exhaustive finite computation is in `triangle_exact.cpp` and
`c5_exact.cpp`, with the exact solver in `exact_kkt.hpp`.  The complete run is
`bash run_certificate.sh`.  There is no floating-point arithmetic in any decision.

## 1. The five-legged-star Gram matrix

Call the centre $0$ and the leaves $1,\dots,5$.  Let $A_i\subseteq S$ be the fibre
at leaf $i$, and let $w_i\ge0$ be its edge length.  The five leaf fibres are
pairwise disjoint.  Their cutting sets are $A_1,\dots,A_5$, and

$$Q=\sum_i\Phi(A_i)w_i^2+2\sum_{i<j}G(A_i,A_j)w_iw_j.$$

Here $c_{xy}=10$ on rank-one pairs and $-9$ on rank-two pairs,

$$\Phi(A)=\sum_{\{x,y\}\text{ cut by }A}c_{xy},\qquad
 G(A,B)=\sum_{x\in A,\ y\in B}c_{xy}\quad(A\cap B=\varnothing).$$

The C++ tables use exactly these unordered-pair definitions.  The exhaustive
self-test recomputes every $h[A](x)=\sum_{y\in A}c_{xy}$ and every $\Phi(A)$
directly, checks the $72/48$ pair classes and all row sums $36$, and checks
symmetry on all $42,915,650$ ordered nonempty disjoint pairs.  It also obtains
$\min\Phi=24$ on nontrivial cuts, $\max\Phi=336$, and
$\max|G(A,B)|=336$.  Independently, `independent_identities.py` checks the direct
matrix-pair distance formula against $w^TGw$ on 1,000 surjective maps with
rational weights, and recomputes the extremal-star values $S_1=81$, $S_2=90$,
$Q=0$.

Let $\Gamma$ be the graph on the five leaves having an edge $ij$ exactly when
$G(A_i,A_j)<0$.

## 2. Reduction to a connected, non-bipartite $\Gamma$

If $\Gamma$ has no edges, every term of the Gram form is nonnegative.

Suppose $\Gamma$ is disconnected.  Separate its connected components.  Every
cross-component Gram entry is nonnegative, so it suffices to prove positivity of
each component-restricted form.  Such a component has at most four leaves.
Setting all variables outside that component to zero gives a tree with at most
five vertices, so the established $k\le5$ theorem proves every component form
nonnegative.  (Components of size one also follow directly from $\Phi\ge24$.)

Suppose $\Gamma$ is connected and bipartite.  Give opposite signs to its two
colour classes.  In the folding theorem, a negative entry between two disjoint
star cuts needs opposite signs to become inactive.  Every negative entry is
therefore inactive, and every surviving active correction is nonnegative.  The
positive-semidefinite path term finishes this case.

Consequently a negative example can occur only when $\Gamma$ is connected and
non-bipartite.  Such a graph contains an odd cycle.  On five vertices the cycle
has length three or five.  If there is no negative triangle, the odd cycle is a
5-cycle; any additional negative chord would make a negative triangle.  Hence
the triangle-free residual has **exactly** the five cycle edges negative.

## 3. Boundary faces and the interior KKT test

Normalise $\sum_iw_i=1$.  If some $w_i=0$, that leaf is contracted onto the
centre and the instance has at most five vertices.  Every face is nonnegative by
the established $k\le5$ theorem.

If the minimum were negative, it would consequently be attained at an interior
point $w>0$.  The KKT equations for the simplex are

$$Gw=\lambda\mathbf1,\qquad \mathbf1^Tw=1.$$

Multiplying by $w^T$ gives $\lambda=w^TGw=Q<0$.  With

$$B(G)=\begin{pmatrix}G&-\mathbf1\\\mathbf1^T&0\end{pmatrix},$$

a negative example therefore yields a solution of
$B(G)(w,\lambda)^T=(0,\mathbf1)^T$ with $w>0$ and $\lambda<0$.

For every residual matrix the program decides this condition using exact
fraction-free Bareiss elimination.  If the bordered matrix is nonsingular, it
back-substitutes one normalized rational solution and tests its signs.  Before
using those signs it substitutes the solution into all six original equations,
again in exact rational arithmetic.  A singular matrix or any arithmetic failure
makes the certificate fail rather than being skipped.  In fact, no singular
bordered matrix occurred.

All signed 128-bit additions, subtractions, multiplications, negations, and
divisions are checked for overflow.  Bareiss divisions must be exact.  Any
violation increments `arithmetic_failures` and causes `CERTIFICATE: FAIL`.
There is no numerical tolerance and no eigenvalue or floating-point optimizer.
`test_exact_kkt.cpp` additionally checks 200,000 random bordered systems.

## 4. Exhaustive coverage of the two residual sectors

Subsets are encoded by their integer bitmasks, which gives them a deterministic
total order.

### Negative-triangle sector

Choose a negative triangle and name its three leaf sets $A<B<C$ by mask order;
name the two remaining sets $D<E$.  `triangle_exact.cpp` enumerates every
nonempty disjoint triple with those orders and negative $G(A,B),G(A,C),G(B,C)$,
then every nonempty disjoint $D,E$ in the remaining points.  The centre is the
remaining fibre (possibly empty).  Multiple triangles only cause harmless
repetition.  No residual placement is omitted.

The program tests the KKT system precisely when $\Gamma$ is connected, since
all other graphs were settled in Section 2.  Its exact totals are

```text
triangles=141568 assignments=478493088
connected=28503536 connfail=449989552 solved=28503536
singular=0 negative_candidates=0 arithmetic_failures=0
CERTIFICATE: PASS
```

### Negative-$C_5$ sector

Let $A$ be the smallest of the five masks and orient the cycle so that $B<E$.
The cycle is $A-B-C-D-E-A$.  `c5_exact.cpp` enumerates every nonempty disjoint
cycle with

$$G(A,B),G(B,C),G(C,D),G(D,E),G(E,A)<0$$

and all five non-cycle entries nonnegative.  The minimum-mask and $B<E$ rules
choose exactly one representative under rotation and reversal.  Its totals are

```text
C5=4955328 solved=4955328
singular=0 negative_candidates=0 arithmetic_failures=0
CERTIFICATE: PASS
```

There are $33,458,864$ nonsingular bordered KKT systems in total, each with a
unique solution, and none has a solution with all $w_i>0$ and $\lambda<0$.  Together with the face,
disconnected, and bipartite arguments, this proves $Q\ge0$ on all of $K_{1,5}$.
