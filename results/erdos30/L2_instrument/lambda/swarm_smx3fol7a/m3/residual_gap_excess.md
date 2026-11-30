# The exact residual is projected gap excess

## 1. Setting and statement

Let \(v=q^2+q+1=nd\), let \(D\subset\mathbb Z/v\mathbb Z\) be a Singer
\((v,k,1)\) difference set, \(k=q+1\), and let
\(\pi:\mathbb Z/v\mathbb Z\to\mathbb Z/d\mathbb Z\) be reduction.  Write
\(P=\pi(D)\) (a set, not a multiset), and \(H=\ker\pi=\{0,d,\ldots,(n-1)d\}\).
For a unit \(u\) modulo \(d\), put \(Q=uP\), and let its cyclic forward gaps be
\[
  g_i=x_{i+1}-x_i\pmod d,
\]
where \(x_i\) are the ordered points of \(Q\).  Thus \(\sum_i g_i=d\).  For
\(1\le r<d\), define the integer
\[
  E_u(r)=\sum_i(g_i-r)_+,\qquad (z)_+:=\max(z,0).
\]
Let \(J_r=\{0,\ldots,r-1\}\) and \(S_u(r)=H+u^{-1}J_r\).  Here any lift of \(u\)
to a unit modulo \(v\) gives the same full \(\pi\)-fibres.

The following identity is exact:
\[
  \boxed{\quad L_0:=\#\{\ell:\ell\cap S_u(r)=\varnothing\}=nE_u(r)\quad}
\]
and consequently, with \(N=nr\),
\[
  \boxed{\quad b(S_u(r))=N(q+1)-v+nE_u(r).\quad}                 \tag{1}
\]
In particular \(b(S_u(r))-(nr(q+1)-v)\) is a nonnegative multiple of \(n\).

## 2. Proof

The lines of the cyclic projective plane are \(D+c\), \(c\in\mathbb Z/v\mathbb Z\).
For each \(x\in\mathbb Z/d\mathbb Z\), the \(n\) lines
\(D+x+hd\), \(0\le h<n\), have the same projected support \(P+x\).  Since
\(S_u(r)=\pi^{-1}(u^{-1}J_r)\), such a line misses \(S_u(r)\) exactly when
\[
  (P+x)\cap u^{-1}J_r=\varnothing.
\]
Multiplication by \(u\) changes this to \((Q+ux)\cap J_r=\varnothing\).  After
\(z=-ux\), the number to be counted is the number of cyclic interval starts
\(z\) for which \(Q\cap\{z,z+1,\ldots,z+r-1\}=\varnothing\).

For one gap from \(a\in Q\) to the next point \(b=a+g\), such an interval must
lie strictly between \(a\) and \(b\).  Its starts are
\(a+1\le z\le b-r\) in a suitable integer lift, and there are \(g-r\) of them
when \(g>r\), and none otherwise.  Summing over gaps proves \(L_0=nE_u(r)\).

Finally, if \(m_\ell=|\ell\cap S_u(r)|\), the two incidence identities are
\(\sum_\ell m_\ell=N(q+1)\) and
\[
 b=\sum_{m_\ell\ge2}(m_\ell-1)=N(q+1)-(v-L_0).
\]
This proves (1).

**Convention check.**  With \(G=\max_i g_i\) measured as a point-to-point
forward difference, (1) gives \(b>nr(q+1)-v\) exactly when \(G>r\).  If a
"gap" instead means the \(g-1\) empty positions, the same statement is
\(G\ge r\).  This avoids an off-by-one ambiguity in using \(J_r\).

## 3. The cubic factorisation and the scale \(r=\rho d/k\)

Direct expansion gives
\[
 \chi_A(t)=(t-1)\bigl(t^2-(N-1)t+b-N+1\bigr),
\]
and hence, for these particular full-fibre sets \(S_u(r)\),
\[
  \boxed{\quad\chi_A(q)=(q-1)nE_u(r).\quad}                         \tag{2}
\]
Thus \(n(q-1)\mid\chi_A(q)\), and the sign of \(\chi_A(q)\) is precisely the
sign of \(E_u(r)\).

Two simple exact consequences of the definition of \(E_u(r)\) are
\[
  E_u(r+1)\le E_u(r),\qquad
  0\le E_u(r)\le (d-s-r+1)_+\quad(s=|P|).                           \tag{3}
\]
For the upper bound, if \(h\) gaps exceed \(r\), their total length is at most
\(d-s+h\); therefore \(E\le d-s-h(r-1)\).  The bound is sharp when all but one
gap equal \(1\).  Also, summing \((g-r)_+\) gives the layer-cake identities
\[
  \sum_{r\ge1}E_u(r)=\sum_i\binom{g_i}{2},
\]
and, for every integer \(R\ge0\),
\[
  \sum_{r=1}^R E_u(r)=
  \sum_{g_i>R}\bigl(Rg_i-R(R+1)/2\bigr)+
  \sum_{g_i\le R}\binom{g_i}{2}.                                    \tag{4}
\]
These make the full residual over all window lengths a gap second-moment
quantity.

Put \(r=\rho d/k\) (real \(\rho\) for this display; round only in an actual
computation).  Since \(N=nr=\rho v/k\),
\[
  T:=nr(q+1)-v=(\rho-1)v,
  \qquad b=T+nE_u(r).                                                \tag{5}
\]
At the proposed scale \(\rho=c\log k\), fixed \(c>0\) and fixed \(n\), this says
\[
  N=(c+o(1))q\log q,\qquad
  T=(c\log k-1)v,
\]
and, by (3),
\[
  \boxed{\quad b=(c\log k-1)v+O(v),\qquad 0\le b-T\le v.\quad}          \tag{6}
\]
The main term of \(b\) is therefore determined at this scale, but the strict
question \(b>T\) is entirely the lower-order question \(E_u(r)>0\).

## 4. Exact projected moments and what degree two cannot do

Let \(C_x=m_{D+x}\) for \(0\le x<d\).  The same \(C_x\) occurs on each of the
\(n\) lines above \(x\).  Counting incidences and pairs gives the exact,
unit-independent formulas
\[
  \boxed{\quad\sum_x C_x=rk,\qquad
  \sum_x C_x(C_x-1)=r(nr-1),\qquad
  \sum_x C_x^2=r(q+nr).\quad}                                        \tag{7}
\]
These formulas also give a short structural line-free test.  All nonzero
residues modulo \(d\) occur as differences of points of \(Q\): each nonzero
residue has \(n\) lifts modulo \(v\), and each lift occurs once as a nonzero
Singer difference.  If \(C_x=k\), a whole line is contained in \(S_u(r)\), so
\(Q\) lies in one cyclic \(r\)-interval \(I\).  Then \(I-I\) contains every
residue modulo \(d\).  Since \(|I-I|\le 2r-1\), this is impossible when
\[
  2r-1<d.                                                               \tag{8}
\]
Under (8), every \(C_x\le q\).

If there were no empty windows, then also \(C_x\ge1\) for every \(x\), and
under (8) one would have \((C_x-1)(q-C_x)\ge0\).  But (7) evaluates the sum
exactly:
\[
  \sum_x(C_x-1)(q-C_x)=d(nr-q)-nr^2
                      =d\bigl(N(1-\rho/k)-q\bigr).                   \tag{9}
\]
Consequently,
\[
  2r-1<d\quad\text{and}\quad d(nr-q)-nr^2<0
  \quad\Longrightarrow\quad E_u(r)>0.                                \tag{10}
\]
More generally, if \(E_u(r)=0\), \(rk>d\), and \(M=\max_x C_x\), then
\(\sum(C_x-1)(M-C_x)\ge0\), so necessarily
\[
  M\ge \frac{r(nr-1)}{rk-d}.                                         \tag{11}
\]
At \(\rho=c\log k\), the left side of (9) is positive for all sufficiently
large \(q\) when \(c>0\) is fixed: it is \(d(q(\rho-1)+O(\rho^2/q))\).
Also (11) asks only for a line intersection of asymptotic order
\(\rho^2/(\rho-1)\).  Thus the unit-independent first two moments plus
line-freeness do **not** force \(E_u(r)>0\) at the logarithmic scale.  A
positive lower bound there needs information beyond (7), not a sharper
evaluation of the cubic alone.

## 5. Exact computational replay

`verify_residual.py` uses only integer arithmetic for every assertion.  It:

* independently tests the gap/window identity on 2,400 seeded cyclic sets (and
  all their window lengths), including singleton supports;
* constructs Singer sets by a primitive-polynomial \(GF(q^3)\) calculation and
  verifies the defining \((v,k,1)\) difference property by exhaustive integer
  difference counts;
* compares (1), (2), (3), and (7) against every one of the \(v\) line
  intersection counts in 191 Singer cases, including every unit lift, 107
  cases with \(E>0\) and 84 with \(E=0\);
* tests all units and all lengths \(1\le r<7\) at \(q=4\), all units at six
  lengths at \(q=7\), and prime-power cross-checks at \(q=13,16,19\).

Replay from this directory:
```sh
python3 verify_residual.py
```
The saved output in `verification_results.txt` is:
```text
PASS: abstract cyclic-set tests and 191 Singer cases (107 with E>0, 84 with E=0); all line counts, moments, cubic evaluations and unit lifts agree.
```

Selected individual values, all also checked by direct line counting:

| \(q\) | \(u\bmod d\) | \(r\) | sorted gaps | \(E\) | \(T\) | \(b\) | \(L_0\) | \((\sum C,\sum C^2)\) |
|---:|---:|---:|:---|---:|---:|---:|---:|:---|
| 7 | 18 | 3 | 1,1,2,2,2,3,8 | 5 | 15 | 30 | 15 | (24,48) |
| 7 | 18 | 7 | 1,1,2,2,2,3,8 | 1 | 111 | 114 | 3 | (56,196) |
| 7 | 18 | 8 | 1,1,2,2,2,3,8 | 0 | 135 | 135 | 0 | (64,248) |
| 13 | 1 | 11 | 1,1,2,2,2,3,3,4,5,5,10,11,12 | 1 | 279 | 282 | 3 | (154,506) |
| 16 | 1 | 15 | 1,1,1,2,2,2,3,4,4,4,7,8,9,11,15,17 | 2 | 492 | 498 | 6 | (255,915) |

At \(q=7,u=18,r=3\), the constructed support is exactly
\(P=\{0,8,10,12,13,15,18\}\).  Its direct line moments are \(24\) and \(48\),
its actual maximum \(C\) is \(3\) (so the claimed bound \(C\le4\) is valid), and
\(-48+5\cdot24-4\cdot19=-4\), as stated in the prompt.

For one example:
```sh
python3 singer_gap_b.py --q 7 --p 7 --m 1 --u 18 --r 3
```

## 6. Scope not proved

The identities above do not supply a general positive lower bound on
\(E_u(r)\) at \(r\asymp(d/k)\log k\), and I did not prove such a bound.
They reduce the residual inequality exactly to the large-gap tail, show that
its main term is (5), and rule out a resolution by the unit-independent first
and second projected moments alone.  No claim here rests on the external
review's continuum argument or its numerical \(\varepsilon\).
