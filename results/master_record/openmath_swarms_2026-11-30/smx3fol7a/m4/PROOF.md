# Confirmation of the strict-improvement argument, with a formally checked analytical core

## Conclusion and scope

Steps (a)--(d), as reproduced in the task, are correct under the intended ordered-difference capacity hypothesis. I found no flaw in them. The interval-extremal selection lemmas, their specializations to the block-law induction, the characteristic integral, the six-vector quadratic-form contradiction, and the exact signs are checked by Lean in this directory.

This does **not** verify the separate numerical claim `eps=10^-60`, an effective threshold, the support-moment route, or the finite-geometry residual inequality. Compactness, stationarity, and identification of the stationary correlations are proven below on paper, not formalized in Lean. I did not have the external 35-page review or its quantitative addendum.

## 1. Random cyclic roots and compactness

Write a support cyclically as `p_0,...,p_{s-1}`, let `g_i` be the positive cyclic forward difference from `p_i` to `p_{i+1}`, and put `mu=d/s`. Choose `I` uniformly on `Z/s` and periodically extend

`X_i = g_{I+i mod s}/mu`, for `i in Z`.

Translation of a fixed index translates `I`, leaving its uniform law unchanged, so this finite periodic process is genuinely stationary. Along a subsequence on which the maximum normalized gap tends to `3/2`, all coordinates are eventually uniformly bounded. Product compactness gives a stationary limit, still bounded by `3/2`. Bounded block sums pass to their means. Since the mean gap at every finite stage is exactly `mu`, its normalization has mean one; hence `E S_r=r` for every fixed `r`.

## 2. Joint block capacity has no factor `h`

For roots `i` and lengths `1<=r<=h<s`, associate `(i,r)` with the ordered support pair `(p_i,p_{i+r})`. This is injective: the start recovers `i`, and, at a fixed start, the end recovers `r mod s`, hence `r` because `r<=h<s`.

If every nonzero residue has at most `n` ordered support-difference representations, then across **all** `i` and **all** `r<=h`, each nonzero residue occurs at most `n` times—not `hn` times. For any finite interval `J`,

`sum_{r<=h} Pr(S_{r,j} in J) <= (n_j/s_j)(mu_j |J| + 1)`,

where the `S_{r,j}` are the normalized finite-cycle block sums. Since `n_j mu_j/s_j=n_j d_j/s_j^2 -> 1`, weak convergence on continuity intervals yields

`nu_1 + ... + nu_h <= Lebesgue`

for every fixed finite `h`. In particular each `nu_r` has density at most one.

The ordered-difference hypothesis is essential in the sentence "for any cyclic sets"; the bare parameter asymptotics alone would not imply this capacity.

## 3. Extremal selection and the block-law induction

The elementary continuous selection fact is:

- a unit-mass density `f`, with `0<=f<=1` on `[a,b]`, `b>=a+1`, has mean at least `a+1/2`;
- equality holds only when `f` is the uniform density on a length-one interval at the left endpoint (almost everywhere);
- reflecting gives maximum mean `b-1/2`, with equality only for the length-one interval at the right endpoint.

One exact identity proves the minimum form. Let `g=1_(a,a+1]`, and use equal total masses:

  `int (x-a-1)(f-g) = int x f - int x g`.

The left integrand is nonnegative on both sides of `a+1`; its integral is zero precisely at equality, forcing `f=g` almost everywhere.

For `nu_1`, mean one on `[0,3/2]` is the maximum `3/2-1/2`, hence `nu_1` is uniform on `[1/2,3/2]`. Now suppose the earlier laws are uniform on consecutive intervals tiling `[1/2,r-1/2]`. Joint capacity forces `nu_r` to vanish on that tiled interval. Together with `S_r>=r/2` and `S_r<=3r/2`, its support lies in `[r-1/2,3r/2]`. Its mean `r=(r-1/2)+1/2` is the **minimum** allowed by selection, so equality gives the uniform law on `[r-1/2,r+1/2]`.

The Lean file `selection.lean` proves the full equality selection statements. Its theorem `first_law_eq_base` is the specialization for `nu_1`, and `block_law_eq_base` is exactly the residual-support induction step for `nu_r`.

## 4. Independence-free Fourier contradiction

For `r>=1`, write

`Z_r=exp(3*pi*i*(S_r-r))`

and `Z_0=1`. For every `0<=j<k<=5`, stationarity and additivity of block sums give

`E[Z_k conjugate(Z_j)] = E[exp(3*pi*i*(S_{k-j}-(k-j)))]`.

The uniform laws therefore give the same off-diagonal value

  `c = int_{-1/2}^{1/2} exp(3*pi*i*x) dx = -2/(3*pi)`.

There is no independence assertion here. On the other hand, each `Z_j` has unit modulus, so the six diagonal terms are one. Thus

`0 <= E |sum_{j=0}^5 Z_j|^2 = 6 + 30 c = 6 - 20/pi`.

But `pi<22/7` implies `6*pi<20`, a contradiction. Diagonalization over a hypothetical sequence of improvements tending to zero therefore proves an absolute `eps>0`; this argument alone does not make that epsilon or the threshold effective.

The Lean file `fourier.lean` proves the complex characteristic integral by its exact antiderivative, proves the signs using rational bounds on pi, and states `no_six_gram`: an arbitrary positive-semidefinite real bilinear form cannot have six vectors with these diagonal and off-diagonal values. This captures the final quadratic-form argument without a probability-space API or an independence assumption. `fourier_energy_h4_positive` also checks that the same test is still positive at horizon `h=4`.

## 5. Why fixed-index Singer projections satisfy the hypotheses

Let `f` be the fibre function and `P` its support. Singer's planar-difference property gives

  `sum f = k`,  `sum f^2 = k+n-1`.

Indeed, equal projected differences have lifts in `{0,d,...,(n-1)d}`; the zero residue accounts for `k` diagonal pairs and every other such residue contributes one ordered Singer pair. Hence

  `sum f(f-1)=n-1`.

Since `m(m-1)>=2(m-1)` for an integer fibre size `m>=2`,

  `0 <= k-s <= (n-1)/2`.

No assumption that all fibres have size at most two is needed. For fixed `n`, this gives `s=q+O_n(1)`, `s->infinity`, `mu=d/s->infinity`, and

  `n*d/s^2 = v/s^2 -> 1`.

Every nonzero projected support difference has at most `n` representations: its `n` nonzero lifts each have one ordered Singer pair, and distinct support pairs use disjoint sets of lifted Singer pairs. Unit multiplication preserves this capacity. Consequently the contradiction applies to fixed-index projected Singer supports, including any sequence of units.

## Replay

Run from this directory:

  `./run_checks.sh`

The script invokes `lean selection.lean` and `lean fourier.lean`. Neither file contains `sorry`, `admit`, or a custom axiom. The only full reproduction outside Lean is the mathematical argument in this report; this distinction is intentional.
