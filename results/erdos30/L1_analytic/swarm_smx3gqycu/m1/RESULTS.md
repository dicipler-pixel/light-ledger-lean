# Floor question, small m — lane d7 (mixture reduction + exact constructions)

All numbers below are either (a) exact rationals, machine-checked by the enclosed
verifier in `fractions` arithmetic, or (b) explicitly labelled *numerical* (a
floating-point search result, hence an upper bound on an infimum / evidence, never
a proof of a lower bound).

## 0. Bottom line

1. **Certified (exact) upper bounds on the true infima inside the task's class
   (R <= floor(m/2), L in {1,2,3})**:
   - `inf_5 <= 0.8967585809363626...` (m=5, L=3, R=2),
   - `inf_6 <= 0.9074275562065741...` (m=6, L=3, R=2).
   Hence **no certified constant c_5 > 0.89676 and no c_6 > 0.90743 exists**, and
   the floor `ab >= 8/9` survives both constructions (`8/9 = 0.8888888888...`).
   Over all L (the claim as stated allows every L>=1) the m=5 witness at L=8 gives
   the slightly better `inf_5 <= 0.8963115813392961...`.
2. **L-monotonicity (exact, corrects d2's Lemma A).** `D = N - S = min_{y>=0}|1-B y|^2`
   is **non-decreasing** in `N = Lm`. So `L = 1` is the *easiest* case and the
   worst case is `L -> infinity`; a certificate proved only for `L = 1` does not
   cover `L = 2,3`. Proof in §2.
3. **Mixtures strictly beat single kernels at every m tested**, so no reduction to
   `R = 1` reproduces the true infimum; but both the pure-kernel and the mixture
   infima stay above `8/9` with room:

   | m | best pure kernel (numeric) | best mixture (numeric) | certified mixture value |
   |---|---------------------------|------------------------|-------------------------|
   | 4 | 0.95878                   | 0.92594                | 0.9259278 (L=6, exact)  |
   | 5 | 0.90639                   | 0.89630                | 0.8963116 (L=8, exact)  |
   | 6 | 0.92133                   | 0.90741                | 0.9074276 (L=3, exact)  |

4. **No refutation was found.** The order-2 moment relaxation, whose feasible set
   contains *every* probability measure on the kernel simplex (hence every finite
   mixture, any R), bottoms out at `0.8963043` (m=5, L=3) and `0.9074074 = 49/54`
   (m=6, L=8) in the numerical search — i.e. essentially the same values as the best
   2-atom mixtures. That is strong evidence that `inf_5 ~ 0.89630`, `inf_6 ~
   0.90741`, i.e. the m=5 margin over the floor is only ~0.0074.

## 1. Setting and the exact reformulation

Kernels `p^r` symmetric of length m, weights `lam_r>0`, `sum lam_r = 1`, `N = Lm`,
`w^r_j = 1+ e^r_j` with `e^r_j = 0` for `j >= N`. The covering condition is
`sum_r lam_r (p^r * w^r)_q >= 1` for `q = 0..N`, equivalently
`sum_r lam_r (A_r e^r)_q >= 0`, where `(A_r e)_q = sum_{i: q+i<N} p^r_i e_{q+i}`.
With `S = min sum_r lam_r |w^r|^2` (sum over `0<=j<N`, as `w=1` past N) one has
exactly (convex QP duality; Slater holds at `e = 0`)

    S = N - D,     D = min_{y >= 0} sum_r lam_r | 1 - z^r(y) |^2,
                   z^r_j(y) = sum_{q=0}^{N} p^r_{j-q} y_q   (j = 0..N-1),

and `a = mP`, `b = 1 - 2D/m`, so the claim is `P (m - 2D) >= 8/9`.
A single dual vector `y >= 0` serves the whole mixture; the primal optimum is
`w^r = z^r(y*)`. Validation: for the guard-rail kernel (`m = 4k`, `p = 1/(6k)` on
`[0,k) u [3k,4k)`, `1/(3k)` on `[k,3k)`, L=1) this yields `D = 2k/9`, `P = 5/(18k)`,
`ab = 80/81` exactly, as stated in the problem.

## 2. Lemma (L-monotonicity).  `D(N)` is non-decreasing in `N = Lm`.

Proof. Let `w` be optimal for `N` (with `w_j = 1` for `j >= N`) and extend it to
`N' > N` by `w_j = 1` for `N <= j < N'`. Every covering row survives: for `q < N`
the window entries `< N` are unchanged and the entries `>= N` are 1 in both
problems; for `q >= N` all window entries are `>= N`, hence 1. So
`S(N') <= S(N) + (N'-N)`, i.e. `N' - D(N') <= N' - D(N)`, i.e. `D(N') >= D(N)`.  QED

Consequence (numerically confirmed): for the m=4 kernel `(1/10,2/5,2/5,1/10)`,
`D = 0.54545, 0.58879, 0.58915, 0.58916` for `L = 1,2,3,4`. Since `b = 1-2D/m`,
larger L means smaller b and smaller ab: d2's "L=1 is worst" is backwards.

## 3. How the mixture enters (the only nontrivial structure)

Write `p^sigma = A + sB + tC` componentwise, where for m=5
`A = e_2`, `B = e_0+e_4-2e_2`, `C = e_1+e_3-2e_2` (so that
`z^sigma_j = A_j + s B_j + t C_j`), and analogously for m=4 and m=6.
Then, exactly,

    sum_r lam_r |1 - z^{sigma_r}(y)|^2 = |1 - z^{pbar}(y)|^2 + sum_j v_j' Cov v_j,

with `pbar = sum lam_r p^{sigma_r}`, `v_j = (B_j, C_j)`, and `Cov` the covariance
matrix of `(s,t)` under the mixture. So a mixture is the *mean kernel* plus a
positive covariance correction: mixing can only increase `D` (lower `ab`), and the
gain is governed by a 5-dimensional moment vector `(mu_s, mu_t, Cov)`. This identity
was checked against direct NNLS on the stacked mixture system for m=4,5,6 to 1e-15.

## 4. Exact certified witnesses (upper bounds on the infima)

`witnesses.json` holds, for each witness, the kernels `p^r`, weights `lam_r`, the
primal boundary vectors `w^r` on `[0,N)` (defined to be 1 for `j >= N`), and the
dual `y` on `[0,N]`.

| name  | m | L | R | a = mP   | b        | D        | ab (exact, decimal)     |
|-------|---|---|---|----------|----------|----------|--------------------------|
| m4_L6 | 4 | 6 | 2 | 1.111837 | 0.832791 | 0.336108 | 0.9259277863...          |
| m5_L3 | 5 | 3 | 2 | 1.188805 | 0.754336 | 0.614159 | 0.8967585809363626       |
| m5_L8 | 5 | 8 | 2 | 1.225643 | 0.731299 | 0.671752 | 0.8963115813392961       |
| m6_L3 | 6 | 3 | 2 | 1.168064 | 0.776865 | 0.669406 | 0.9074275562065741       |

Atoms (each is `(s,t)` of a symmetric kernel `(s,t,1-2s-2t,t,s)` for m=5 and
`(s,t,1/2-s-t,1/2-s-t,t,s)` for m=6):
`m5_L3`: `(21/200,57/200)`, `(1/3,1/7)`, weights `17/20, 3/20`.
`m5_L8`: `(5/52,9/50)`, `(3/16,6/25)`, weights `1/2,1/2`.
`m6_L3`: `(1/15,1/15)`, `(4/25,4/25)`, weights `23/100, 77/100`.
`m4_L6`: kernels `(s,1/2-s,1/2-s,s)` with `s = 1/7` and `s = 3/10`, weights `1/2,1/2`
(this is the calibration witness: it certifies `inf_4 <= 0.9259277863`, matching the
statement in the problem that the true m=4 infimum "looks near 0.926"; note the m=4
*certified lower* bound is 0.8926, so the certificate family is ~3.5% loose there).

`python3 verify_witness.py` re-checks, in exact rational arithmetic: positivity,
normalisation and symmetry of every kernel; positivity and normalisation of the
weights; **every one of the N+1 covering rows** (minimum row = exactly 1 for all
three witnesses); `y >= 0`; and the duality identity
`sum_r lam_r |w^r|^2 = N - sum_r lam_r |1-z^r(y)|^2`. Equality of primal and dual
objectives plus primal feasibility is an exact proof that `S = N - D`, hence that
`ab = P(m-2D)` is the exact value of that admissible system. Verdict printed:
`CERTIFICATE VALID` for all three.

## 5. Numerical maps (NOT proofs; upper bounds and evidence only)

Multi-start Nelder-Mead / differential evolution on `(s,t,lam)` (R=2,3) and on the
order-2 moment body `{mu in simplex, Cov PSD, localising conditions}` (which is a
rigorous superset of all mixtures, any R). Every evaluation uses the exact identity
of §3, so the objective is the true `ab` of the configuration; only the *search* is
floating point.

- pure kernels (R=1), minimum over a 40x40 grid + refinement:
  m=4: 0.95878, m=5: 0.90639 (at s,t ~ (0.075,0.1875)), m=6: 0.92133 (at ~(0.0875,0.0875));
- mixtures: m=4: 0.92594, m=5: 0.89630, m=6: 0.90741 (L>=3; D is already within
  1e-3 of its L=infinity value at L=3 for these kernels);
- order-2 moment relaxation (all measures): m=5,L=3: 0.8963043; m=6,L=3: 0.9074269;
  m=6,L=8: 0.9074074 (= 49/54, likely exact in the L->infinity limit).

The relaxation minimum coincides with an achievable 2-atom mixture, so (within the
accuracy of the global search) the mixture infima are these numbers.

## 6. What is NOT settled here

No **lower** bound is proved in this lane: the exact infima at m=5,6 over the whole
class remain open, and the constructions above only cap the achievable constants.
The obstruction to turning §3 into a proof is quantitative: at m=5 the whole margin
over the floor is 0.0074, while the covariance correction `sum_j v_j' Cov v_j` can be
of order 1; any per-kernel certificate (which is free to choose `y` per kernel) must
therefore be proved with a margin larger than the mixture correction, e.g. via the
bound `D(lam) <= D(pbar) + max_{Cov} sum_j v_j'Cov v_j` together with a per-kernel
certificate `P(m-2D) >= c` and `Pbar >= P(pbar)`. Concretely, a numerical scan gives
`2 Pbar * (mixture correction) <= 0.010` at m=5, and the pure-kernel margin over
8/9 is 0.0175, so this route is viable but was not completed here.

## 7. Files
- `verify_witness.py` — self-contained exact verifier (standard library only).
- `witnesses.json` — the three exact witnesses.
