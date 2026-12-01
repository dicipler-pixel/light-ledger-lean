# Floor question, m=5 and m=6: exact structural reduction and certified upper bounds

Everything numeric below is exact rational arithmetic (Python `fractions`). Files:
`lib.py` (reference evaluator: BVLS dual + independent SLSQP primal, agree to 1e-10 on
singles and mixtures), `fast.py` (Gram precomputation + Lawson–Hanson), `exact.py`
(exact certifier), `dump.py` (produces `results.txt`), `results.txt` (all certificates).

## 0. Normalisation used

Rows `q=0..N`: `sum_r lam_r sum_{i<m} p^r_i W^r(q+i) >= 1`, `W^r(j)=w^r_j (j<N)`, `1 (j>=N)`.
Objective `sum_r lam_r sum_{j<N} (w^r_j)^2`. Row `q=N` is `0>=0` (trivial).
Check against the project's guard rail: for `m=4, L=2, p=(1/6,1/3,1/3,1/6)` and the
reflected lift `w=(5/9,10/9,10/9,1,1,1,1,1)` the lifted point has `ab=80/81=0.9876543`
and the true minimum is `ab=0.9869281 <= 80/81`, consistent (the lift is feasible but
not optimal). Model validated against `m<=2` (`S=N`, `ab=a>=1`) and against the
project's m=4 estimate `0.926` (Section 3).

## 1. Lemma L1 (L-monotonicity) — the L dimension collapses

`d(N) := S_N - N` is **nonincreasing** in `N = L m`.
*Proof.* Let `w` be optimal for `N`, `N'>N`. Define `w'^r_j = w^r_j` for `j<N` and `1`
for `N<=j<N'`. `w'` agrees with the extended `W` of the `N`-problem at every index, so
rows `q<=N` are unchanged (still `>=1`); rows `N<q<=N'` read `sum_i p^r_i * 1 = 1`.
Cost `= sum_{j<N}(w^r_j)^2 + (N'-N) = S_N + N'-N`, so `S_{N'} <= S_N+N'-N`. ∎

Hence `F_L := P(m+2(S_{Lm}-Lm))` is nonincreasing in `L`. Consequences:
1. the floor over all `L>=1` is **equivalent** to its statement at `L=infinity`
   (`P(m+2d_inf) >= 8/9` implies every finite `L`);
2. a bound certified at `L<=3` does **not** cover `L>=4`; a search restricted to
   `L in {1,2,3}` is not decisive;
3. a refutation at any finite `L` propagates down to `L=1`, but to refute the whole
   class it must persist as `L->inf`.
Numerics (m=4, R=1, s=0.105): F = 0.98639 (L=1), 0.95895 (L=2), 0.95877 (L=3).

## 2. Lemma L2 (dual = nonnegative least squares; two-line certificate)

Put `b^r_j = w^r_j - 1` for `j<N`, `b^r_j = 0` for `j>=N`. Since `sum_i p^r_i = 1`,
row `q` becomes `c_q = E_r (p^r*b^r)_q >= 0`, and
`S - N = min E_r sum_j ((b^r_j)^2 + 2 b^r_j)` over those rows.
`b = c*1 (c>0)` is strictly feasible, so strong duality holds and
```
S - N = -(1/4) min_{mu>=0} sum_r lam_r sum_{j<N} ((E^r mu)_j - 2)^2   =: -res/4,
        (E^r mu)_j = sum_i p^r_i mu_{j-i}  (mu_k := 0 outside [0,N])
```
with primal optimum `w^r_j = (E^r mu)_j/2`. Both directions are elementary:
`(b_j)^2+2b_j >= -(e_j-2)^2/4` for every `e_j` (weak duality), and the equality case is
`b_j = (e_j-2)/2`. So the certificate for a system is the pair `(mu,w)`:
`mu>=0`, all `N+1` covering rows `>=0` **exactly**, and `cost(w) = -res/4` **exactly**
imply `S = N - res/4` and hence `ab = P(m - res/2)` exactly. No NNLS log is needed.
`exact.py` implements this with `Fraction` Gaussian elimination (the support of `mu` is
taken from the float solve, then `G_SS mu_S = 2 h_S` is solved exactly, so the numbers
reported are exact, not rounded).

## 3. Certified upper bounds (upper bounds on the infimum; NOT lower bounds)

| m | L | R | kernels | weights | ab (exact, then decimal) |
|---|---|---|---|---|---|
| 4 | 6 | 2 | (0,1/2,1/2,0), (1/4,1/4,1/4,1/4) | 1/9, 8/9 | 5096469101271355/5504186472044787 = 0.925925952392 |
| 5 | 6 | 2 | (0,1/3,1/3,1/3,0), (1/5,1/5,1/5,1/5,1/5) | 233/1000, 767/1000 | 0.905513990734 (margin over 8/9: 0.01663) |
| 6 | 6 | 3 | (0,0,1/2,1/2,0,0), (0,1/4,1/4,1/4,1/4,0), (1/6,...) | 1/36, 2/9, 3/4 | 2248674947515338264536206988993927/2478131570141691482649782669415120 = 0.907407409118 (margin 0.01852) |

All three: `mu>=0`, `min row = 0` exactly, `cost(w) = -res/4` exactly (see
`results.txt`). At m=4 the values at L=6,8 are 0.9259259524, 0.9259259260, i.e. the
project's "true m=4 infimum near 0.926" is `25/27 = 0.9259259259`.

## 4. The extremal family for even m

For `m = 2n` take the `n` nested centred boxes (box `l` = uniform on width `2l`, so
`p_0 = p_{m-1} = 0` for `l<n`) with weights `lam_l ∝ l^3`. Then, as `L -> infinity`,
```
a = 2(2n+1)/(3(n+1)),  b = (2n+1)/(3n),  a*b = (8/9)(1 + 1/(m(m+2))).
```
m=4: 25/27, m=6: 49/54, m=8: 9/10, m=10: 121/135, -> 8/9. This is strictly better than
the certificate family (v) (which gives 15/16 at m=4) and it saturates `R = n =
floor(m/2)`, which is presumably why the problem restricts to `R <= floor(m/2)`.
`l^3` is the numerically optimal weight: at m=6 the lambda-optimiser over the three
boxes converges to exactly `(1,8,27)/36`. At m=5 the extremal I find is not a box
mixture: the 2-mixture (width-3 box, uniform) with `lam = 0.2325` gives 0.9055122
(L=14), better than the best single kernel `(3/40,11/60,37/120,11/60,3/40)`
(0.9059452).

## 5. What this does and does not settle

* Settled exactly: the L-reduction (all `L` = `L=infinity`), the NNLS/dual identity and
  the `(mu,w)` certificate format, and the certified upper bounds above.
* NOT settled: **no lower bound `c_m > 8/9` for m=5,6 over the whole class.** My search
  over kernels is a grid/Nelder-Mead search (R=1 grid on the 2-simplex; R=2,3 from
  structured and random starts), so it produces upper bounds only. It found no
  admissible system with `ab < 8/9`; the smallest found are 0.90551 (m=5) and
  0.90741 (m=6), so the floor survives at m=5,6 by ~1.9% and ~2.1%, and any lower-bound
  certificate must land in `(8/9, 0.90551]` resp. `(8/9, 0.90741]`.
* The route to such a bound, given L2: exhibit an explicit `mu >= 0` (depending on the
  mixture only through finitely many kernel moments) with
  `P(m - res(mu)/2) >= 8/9` on the whole kernel simplex. For m=5,6 the kernel has two
  free parameters, so `P` and `res(mu)` are both quadratic in `(s,t)`; the moment
  method therefore needs **three** moment coordinates `E[s],E[t],E[s^2],E[st],E[t^2]`
  (six with `E[1]`) rather than the two `(mu,nu)` that suffice at m=4 — a multiplier
  family in one parameter `z` is not enough, since the m=4 trick uses that `P` is affine
  in `(mu,nu)`, which fails here. This is the obstruction I did not clear.
