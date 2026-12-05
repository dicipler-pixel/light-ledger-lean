# A certified lower bound at `m = 6`

**Theorem.** Every admissible system in the question with `m=6` (all symmetric
kernels, arbitrary positive mixture weights, arbitrary real covering-feasible
boundary vectors, and every integer `L>=1`) satisfies

\[
 \boxed{ab\ge \frac9{10}=\frac89+\frac1{90}}.
\]

This is a **lower bound**, not an assertion that `9/10` is the infimum.  I did
not settle the infimum itself, the analogous `m=5` problem, or either Odd/Even
formula.

The complete rational certificate is `certificate.json`.  To replay it:

```bash
python3 verify_certificate.py
```

The shipped output is `verification.txt`.  The verifier imports only Python's
standard library.  Arithmetic used in decisions is `fractions.Fraction`;
decimal printing is incidental.  `rebuild.py` is the exploratory generator and
is not called by the verifier.

## 1. Normalisation and weak duality

Let `N=6L`, `w^r_j=1+f^r_j`, with `f^r_j=0` for `j>=N`, and

\[
 P=\sum_r\lambda_r\|p^r\|^2,\qquad S=\min\sum_r\lambda_r\sum_{j<N}(w^r_j)^2.
\]

The covering rows are `E_r(p^r*f^r)_q>=0`, `0<=q<=N`.  By convex quadratic
duality (Slater holds at `f=0`),

\[
 S=N-D,\qquad D=\min_{\nu\ge0}E_r\sum_{j<N}(1-z^{r}(\nu)_j)^2,
 \qquad z^p(\nu)_j=\sum_{i=0}^5p_i\nu_{j-i},
\]

where negative indices of `nu` are zero.  (If the unscaled dual is written
with residual `(z-2)^2/4`, replace its multiplier by `nu=multiplier/2`.)
Consequently `a=6P`, `b=1-D/3`, and `ab=P(6-2D)`.

I use nonnegative **sequences** `y=(y_q)_{q>=0}`.  For every finite `N`,

\[
 D\le E_r D_N(y,p^r),\qquad D_N(y,p)=\sum_{j=0}^{N-1}(1-z^p(y)_j)^2.
\]

Whenever the infinite residual sum below converges, truncating it proves

\[
 D\le E_rD_\infty(y,p^r),\qquad
 D_\infty(y,p)=\sum_{j\ge0}(1-z^p(y)_j)^2. \tag{1}
\]

This directly covers every finite `L`; no interchange of a limit with an
optimisation is needed.

It is useful to record positivity of `b`.  The constant multiplier `y_q=1`
gives, with `F_j=sum_{i<=j}p_i`,

\[
D_\infty(1,p)=Q(p):=\sum_{j=0}^4(1-F_j)^2.
\]

For a symmetric six-kernel, `Q` is convex on its kernel simplex and its three
vertex values are `9/4,5/4,7/4`.  Therefore

\[
D\le 9/4,\qquad b\ge1-\frac{2}{6}\frac94=\frac14>0. \tag{2}
\]

## 2. Reduction to one-kernel quadratic inequalities

Write an arbitrary symmetric kernel as

\[
 p(s,t)=(s,t,\tfrac12-s-t,\tfrac12-s-t,t,s),\qquad
 s,t\ge0,\quad s+t\le\tfrac12.
\]

Let `T` be this triangle.  Also put `A=p(0,0)`, `B=p(1,0)-A` and
`C=p(0,1)-A`, so `p(s,t)=A+sB+tC`.  A direct expansion gives

\[
U(s,t):=6\|p(s,t)\|^2
 =3-12s-12t+24s^2+24st+24t^2.
\]

For a fixed nonnegative sequence `y`, define

\[
V_y(s,t):=1-\frac13D_\infty(y,p(s,t)),\qquad
h_y(\tau):=\min_{(s,t)\in T}\big(\tau U(s,t)+V_y(s,t)\big).
\]

If `nu` is the mixing measure on kernels, then `U` and `V` are quadratic in
`(s,t)`, and their expectations are linear in the second moment of `nu`.
Taking expectations therefore gives

\[
 \tau a+b\ge E_\nu[\tau U+V_y]
 \ge h_y(\tau). \tag{3}
\]

Here the mixture weight measure can have any finite support; the parameter
`R` disappears entirely.

The crucial implication is the following.  If there are `c>0` and, for every
`tau>0`, a nonnegative sequence `y` with

\[
 h_y(\tau)\ge2\sqrt{c\tau}, \tag{4}
\]

then (2) lets us put `tau=b/a>0`.  Equations (3)–(4) imply
`2b>=2sqrt(cb/a)`, hence `ab>=c`.  This avoids every numerical minimisation
of the original product.

## 3. The certificate data: eventually alternating sequences

Each of the 23 records in `certificate.json` stores eight rational numbers
`y_0,...,y_7`, a rational `v`, an interval `[lo,hi]`, and a rational `k>0`.
It defines

\[
 y_q\ \text{as stored for }q<8,\qquad
 y_q=1+(-1)^qv\quad(q\ge8).
\]

The verifier checks all multipliers are nonnegative.  For `A,B,C` above,

\[
\sum_iA_i=1,\quad\sum_iB_i=\sum_iC_i=0,\qquad
\sum_i(-1)^iA_i=\sum_i(-1)^iB_i=\sum_i(-1)^iC_i=0.
\]

For `j>=14`, every index `q=j-i` in the convolution lies in the alternating
tail.  These identities give `z^A(y)_j=1` and
`z^B(y)_j=z^C(y)_j=0`.  Thus (1) is a finite sum over `0<=j<=13`; the script
also checks rows `j=14,15,16` explicitly as a guard against an index error.

Write the residual quadratic as

\[
D_\infty(y,A+sB+tC)=d_A+d_s s+d_t t+s^2H_{ss}+2stH_{st}+t^2H_{tt}.
\]

The verifier recomputes `d_A,d_s,d_t,H` directly by convolution.  Its `h`
routine then minimises the corresponding quadratic on `T`: it checks all
vertices, the exact one-dimensional minimum on each of the three edges, and
the stationary point when its Hessian is positive semidefinite.  Indefinite
and negative-definite cases have no interior local minimum.  None of the 46
certified endpoints has the singular positive-semidefinite exceptional case.

## 4. Why two endpoints certify an entire slope interval

For one record, both of these exact inequalities are checked:

\[
 h_y(lo)\ge k\,lo+\frac{c}{k},\qquad
 h_y(hi)\ge k\,hi+\frac{c}{k},\qquad c=\frac9{10}. \tag{5}
\]

Now `h_y` is concave in `tau`, because it is the minimum of functions affine
in `tau`.  Concavity interpolates (5) to every `lo<=tau<=hi`, while

\[
 k\tau+\frac{c}{k}-2\sqrt{c\tau}
 =\left(\sqrt{k\tau}-\sqrt{\frac{c}{k}}\right)^2\ge0. \tag{6}
\]

Therefore (4) holds throughout that interval.  The records form an exact
overlapping cover of `[0,1000]`; the verifier tests this by comparing rational
endpoints, not by plotting or sampling.

For `tau>=1000`, Cauchy–Schwarz gives `U=6||p||^2>=1`, hence

\[
 h_y(\tau)\ge h_y(1000)+\tau-1000.
\]

The final record has `k=1` and a positive margin at `1000`, so its endpoint
inequality upgrades to (4) for every `tau>=1000`.  Together with (2)–(3),
this proves the theorem.

## 5. Replay facts and scope

* 23 multiplier sequences; 46 exact endpoint quadratic minimisations.
* Every endpoint margin in `verification.txt` is nonnegative.  The smallest
  is strictly positive (approximately `6.0700058462e-7`, printed only for
  readability).
* The exact overlap test reaches `1000`; the final rational tail argument
  then covers all larger slopes.
* Certificate SHA-256:
  `ab87f768c3effc0785e5dcc139d80c0abf4b0b9724696c0786324971b0c5e214`.

The multipliers were found with the aid of numerical experiments, but no
floating-point result, optimality claim, or search minimum is used in the
proof: the stored rationals themselves are feasible dual data and the
submitted verifier checks the full argument exactly.
