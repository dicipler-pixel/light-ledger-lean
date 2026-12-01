# Audit of the claimed strict improvement past 3/2

## Verdict

Under the intended **full ordered-difference capacity** hypothesis, I find no gap in steps (a)--(d). In particular, the two suspected mechanisms--a nonstationary cyclic root process and overcounting across different block lengths--do not occur. The argument proves a non-effective absolute improvement. The compactness argument as stated does **not** by itself justify the numerical value `10^-60`; that would require the separate quantitative addendum, which I did not have and did not verify.

Let `P` be an `s`-subset of `Z/d`, let `mu=d/s`, and suppose every nonzero residue has at most `n` representations as an ordered difference of two elements of `P`. Consider sequences with

\[
 s\to\infty,\qquad \mu\to\infty,\qquad nd/s^2\to1.
\]

Without the ordered-difference hypothesis, the phrase "any cyclic sets" is not sufficient; that hypothesis is essential in the capacity estimate below.

## 1. The cyclic root process is stationary

Write the support cyclically as `p_0,...,p_{s-1}` and put `g_i=p_{i+1}-p_i (mod d)`, using the representative in `{1,...,d-1}`. Let `I` be uniform on `Z/s` and define

\[
 X_i^{(j)}=g_{I+i\pmod s}/\mu_j,\qquad i\in\mathbb Z.
\]

This periodic extension is stationary: translating `I` by a fixed integer does not change its uniform law. There is no need for ergodicity or for an already infinite cyclic system.

Along a subsequence with `G(P_j)/mu_j -> L`, the coordinates are eventually bounded by `L+1`. Thus product compactness (or tightness on compact cubes) gives a stationary subsequential limit `X_i`. Since block sums are bounded on that subsequence, their means pass to the limit. For every fixed `r`,

\[
 S_r=\sum_{i=0}^{r-1}X_i,\qquad \mathbb E S_r=r,
\]

because the corresponding finite process has mean exactly `r`. If `L=3/2`, then `0<=X_i<=3/2` almost surely.

## 2. Joint block capacity: there is no factor h

Fix `h<s`. For a root `i` and block length `1<=r<=h`, associate

\[
 (i,r)\longmapsto (p_i,p_{i+r}).
\]

This map is injective into ordered pairs of support points. Equality of the two ordered pairs first gives `p_i=p_{i'}`, hence `i=i'`; it then gives `p_{i+r}=p_{i+r'}`, hence `r=r' (mod s)`. Since `1<=r,r'<=h<s`, this gives `r=r'`.

Now let `S_{r,j}=sum_{i=0}^{r-1}X_i^{(j)}` be the normalized finite block sum. It is exactly the corresponding ordered difference, divided by `mu_j`. Therefore, across **all** roots and **all** lengths `1<=r<=h`, a nonzero residue occurs at most `n_j` times, not `h n_j` times. For an interval `J`, the empirical laws `nu_{r,j}` satisfy

\[
 \sum_{r=1}^h \Pr(S_{r,j}\in J)
 \leq \frac{n_j}{s_j}\#\{\ell\in\mathbb Z:\ell/\mu_j\in J\}
 \leq \frac{n_j}{s_j}(\mu_j|J|+1).
\]

The right side tends to `|J|` because `n_j mu_j/s_j=n_j d_j/s_j^2 -> 1`. Weak convergence on continuity intervals gives, for the limiting laws `nu_r` of `S_r`,

\[
 \nu_1+\cdots+\nu_h\leq\operatorname{Lebesgue}
\]

as measures. In particular every `nu_r` is absolutely continuous with density at most `1`.

This establishes (b) for every fixed `h<s_j`, hence eventually for every fixed finite `h`, not just `h=5`.

## 3. The induction is valid

I use the elementary selection fact that a probability measure on `[a,b]` with density at most `1`, where `b-a>=1`, has mean at least `a+1/2`. Equality holds only for `Unif[a,a+1]`. Reflecting the interval gives the analogous maximum mean `b-1/2`, with equality only for `Unif[b-1,b]`.

For `nu_1`, the support is `[0,3/2]` and the mean is `1=3/2-1/2`. Hence

\[
 \nu_1=\operatorname{Unif}[1/2,3/2].
\]

Consequently every gap lies in `[1/2,3/2]` almost surely.

Now suppose `nu_i=Unif[i-1/2,i+1/2]` for `i<r`. Their densities tile `[1/2,r-1/2]` at height `1`. Joint capacity therefore forces `nu_r` to vanish there. Since also `S_r>=r/2` and `S_r<=3r/2`, it follows that

\[
 \operatorname{supp}nu_r\subseteq[r-1/2,3r/2].
\]

But `E S_r=r=(r-1/2)+1/2` is exactly the minimum possible mean for a density at most `1` on this interval. Equality in the selection fact gives

\[
 \nu_r=\operatorname{Unif}[r-1/2,r+1/2].
\]

Thus (c) is correct. The same induction works for any fixed `h` for which joint capacity is retained.

This also explains why a subsequential limiting ratio `L` cannot be below `3/2`: a density at most `1` on `[0,L]` and mean `1` requires `L-1/2>=1`.

## 4. The final Fourier contradiction is also valid

For `r>=1`, define

\[
 c=\mathbb E e^{3\pi i(S_r-r)}
 =\int_{-1/2}^{1/2}e^{3\pi ix}\,dx
 =-\frac{2}{3\pi}.
\]

For `Z_j=e^{3\pi i(S_j-j)}` and `S_0=0`, stationarity gives, for `0<=j<k<=5`,

\[
 \mathbb E Z_k\overline{Z_j}
 =\mathbb E e^{3\pi i(S_{k-j}-(k-j))}=c.
\]

There are `binom(6,2)=15` such pairs. Therefore

\[
 0\leq \mathbb E\left|\sum_{j=0}^5Z_j\right|^2
 =6+2(15)c=6-\frac{20}{\pi}<0.
\]

The last inequality is exact: `pi<22/7` implies `3*pi<66/7<10`. This is a contradiction, so the limiting ratio cannot be `3/2`.

If no absolute epsilon existed, diagonalization would give a sequence with limiting ratio exactly `3/2`, contradicting the above. Hence some absolute `eps>0` exists. This extraction is non-effective.

## 5. The Singer support hypotheses really hold for fixed index n

Let `v=nd=q^2+q+1`, `k=q+1`, and let `f(x)` be the fibre size over `x in Z/d`. Singer's difference property gives

\[
 \sum_x f(x)=k,\qquad \sum_x f(x)^2=k+n-1.
\]

Indeed, pairs with equal projection have difference in `{0,d,...,(n-1)d}`; the zero residue accounts for `k` diagonal pairs and each of the other `n-1` residues occurs once. Hence

\[
 \sum_x f(x)(f(x)-1)=n-1.
\]

For a fibre of size `m>=2`, `m(m-1)>=2(m-1)`. Consequently

\[
 0\leq k-s=\sum_x(f(x)-1)\leq (n-1)/2.
\]

For fixed `n` and `q->infty`, this proves `s=q+O_n(1)`, so

\[
 s\to\infty,\qquad \mu=d/s\to\infty,\qquad nd/s^2=v/s^2\to1.
\]

These are not extra assumptions on fibre multiplicities being at most `2`; higher fibres only reduce `k-s` further for the same second-moment excess.

The ordered-difference cap for the support also follows directly. For `a != 0 (mod d)`, each of the `n` lifts of `a` to a nonzero residue modulo `v` has exactly one ordered Singer pair. Distinct ordered support pairs use disjoint sets of Singer pairs, so at most `n` ordered support pairs have difference `a`. Unit multiplication preserves this cap.

Thus the theorem applies to projected Singer supports, including an arbitrary choice of unit for each `q`. Since `q/s=1+O_n(1/q)`, an infinitesimally smaller absolute epsilon converts `d/s` to `d/q` for all sufficiently large `q`.

## 6. What remains unverified

* I did not have the 35-page review or its quantitative addendum. I audited only steps (a)--(d) as reproduced in the task.
* I did not derive an explicit epsilon, an effective threshold, or verify `eps=10^-60`.
* I did not re-audit the settled packing bound, the census, or the seven unrelated repairs.

## Replay

`python3 audit_limit.py` checks:

* the joint block-pair injection and capacity exhaustively for all `1981` support subsets in cycles of sizes `2..10`, with `h=min(5,s-1)`, including the full ordered-pair multiplicity identity when `h=s-1`;
* the exact characteristic integral, energy expression, and rational negativity certificate;
* an explicit `(57,8,1)` Singer set whose projection is the stated `q=7,d=19` support, its fibre second moment, and its support difference cap under every unit.
