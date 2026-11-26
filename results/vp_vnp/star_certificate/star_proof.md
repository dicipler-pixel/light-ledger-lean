# Exact certificate for the four-vertex star

## Statement and encoding

Identify $x\in\mathbf F_2^4$ with
$\begin{pmatrix}x_1&x_2\\x_3&x_4\end{pmatrix}$, and encode it by the
integer whose four bits are $x_1,x_2,x_3,x_4$.  Matrix subtraction is XOR of
these encodings.  Put

$$f_{xy}=\begin{cases}0,&x=y,\\10,&x\ne y,\ \det(x-y)=0,\\-9,&\det(x-y)=1.\end{cases}$$

The three legs are disjoint sets $A,B,C\subseteq\{0,\ldots,15\}$ and the
centre is their complement.  Empty legs and an empty centre are allowed, so
this also covers all degenerations.  For disjoint $A,B$,

$$G(A,B)=\sum_{x\in A,\ y\in B}f_{xy},\qquad
G(A,A)=\Phi(A)=\sum_{x\in A,\ y\notin A}f_{xy}.$$

The star's quadratic form is

$$Q=w_A^2\Phi(A)+w_B^2\Phi(B)+w_C^2\Phi(C)
 +2w_Aw_BG(A,B)+2w_Aw_CG(A,C)+2w_Bw_CG(B,C).$$

The program precomputes $h_S(x)=\sum_{y\in S}f_{xy}$ and

$$\Phi(S+x)=\Phi(S)+\sum_y f_{xy}-2h_S(x)\quad(x\notin S).$$

It then obtains every $G(A,B)$ as $\sum_{x\in B}h_A(x)$.  As a self-test it
also computes **every** $h_S(x)$ and $\Phi(S)$ directly from the displayed
definitions.  There are $72$ positive and $48$ negative rank edges, and the
minimum nontrivial $\Phi$ is $24$.

## Reduction of the star cases

For each ordered pair of nonempty disjoint sets $(A,B)$, the program checks

$$\Phi(A),\Phi(B)\ge0,\qquad
G(A,B)<0\Longrightarrow G(A,B)^2\le\Phi(A)\Phi(B).$$

This is exactly copositivity of
$\Phi(A)u^2+2G(A,B)uv+\Phi(B)v^2$.  In fact, no negative pair is tight.
The number of such ordered pairs is

$$3^{16}-2\cdot2^{16}+1=42,915,650.$$

Now consider a star Gram matrix.

* If all off-diagonal entries are nonnegative, $Q\ge0$ immediately.
* If exactly one is negative, isolate its two-variable form.  It is
  nonnegative by the pair check, and all omitted terms are nonnegative.
* Otherwise at least two off-diagonal entries are negative.  Two of them share
  a leg.  After permuting the legs, call that leg $A$ and the other two $B,C$;
  hence $G(A,B)<0$ and $G(A,C)<0$.  Leg permutation does not affect
  copositivity.

Accordingly, for every negative pair $(A,B)$ the program enumerates every
$C\subseteq\{0,\ldots,15\}\setminus(A\cup B)$, but invokes the three-variable
interior test only when $G(A,C)<0$.  Every remaining star is therefore
represented.  This uses only permutation of the three interchangeable legs,
not an affine symmetry quotient.

## Exact interior test

Write the Gram matrix and its determinant as

$$G=\begin{pmatrix}a&d&e\\d&b&f\\e&f&c\end{pmatrix},\qquad
v=\operatorname{adj}(G)(1,1,1)^T,\quad \sigma=\sum_i v_i,\quad \Delta=\det G.$$

On $\{w\ge0:\sum_iw_i=1\}$, all boundary minima have already been checked.
An interior stationary point satisfies $Gw=\lambda(1,1,1)^T$.  If
$\Delta\ne0$, it must have

$$w=v/\sigma,\qquad \lambda=\Delta/\sigma,\qquad w^TGw=\lambda,$$

and $\sigma=0$ means there is no such point.  Thus the program checks, using
integers only, whether all $v_i/\sigma$ are strictly positive.  If so, a
negative value occurs exactly when $\Delta/\sigma<0$.

There were $192$ singular triples.  Every one had the explicitly recognized
matrix

$$G_0=\begin{pmatrix}48&-24&-24\\-24&48&-24\\-24&-24&48\end{pmatrix},$$

for which

$$w^TG_0w=24\big((w_1-w_2)^2+(w_1-w_3)^2+(w_2-w_3)^2\big)\ge0.$$

Any other singular matrix would be reported `UNKNOWN` and fail the run; none
occurred.

## Exhaustive results

`star_certificate.out` records:

```text
selftest: rank pairs = (72,48), min nontrivial Phi = 24
ordered nonempty disjoint cut pairs: 42915650
negative cut pairs: 1779744; bad two-cut forms: 0; tight negative pairs: 0
C expansions after negative pairs: 461719040
three-cut interior tests (first leg central): 11304752
no interior=483360 positive interior=10821200 zero SOS=192 negative=0 unknown=0
CERTIFICATE: PASS
```

There are $4^{16}=4,294,967,296$ centre/three-leg labelings including empty
parts, and $4^{16}-4\cdot3^{16}+6\cdot2^{16}-4=4,123,173,624$ surjections
onto all four labelled vertices.  The reduction and enumeration prove
$Q\ge0$ for all of them.  Only the $192$ displayed singular Gram cases have
an interior zero, at equal positive leg weights (up to the leg permutation
used by the reduction).

## Reproduction

```bash
g++ -O3 -std=c++17 -march=native -fopenmp star_certificate.cpp -o star_certificate
OMP_NUM_THREADS=4 ./star_certificate
OMP_NUM_THREADS=1 ./star_certificate
```

Both threading modes produced byte-identical output in the checked runs.
All certificate decisions use exact signed 64-bit integer arithmetic.  Each
Gram entry is a sum over at most $120$ pairs and is bounded by $1200$ in
absolute value, so all adjugate and determinant operations are far inside
that range.  No numerical minimization or floating-point comparison is used.
