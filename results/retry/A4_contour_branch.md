# A4 — shifted-contour branch domain

**Status: OPEN. Size: M.**

- **Exact claim / locator.** WPMK Prop. 10(c), eq. (7): for positive $K$, a selected cluster
  $\lambda_j$, $\alpha>0$, and $c$ with $\lambda_j+c>0$ and the shifted contour still separating
  the cluster,
  $Z_{\Gamma+c}(K+cI)=Z_\Gamma(K)+\sum_j\log(1+c/\lambda_j)$ and
  $Z_{\alpha\Gamma}(\alpha K)=Z_\Gamma(K)+k\log\alpha$. Here
  $Z_\Gamma(K)=(2\pi i)^{-1}\oint_\Gamma\log z\,\operatorname{Tr}(z-K)^{-1}\,dz$.
- **Exact obstruction / counterexample.** The printed conditions do not keep $\Gamma+c$ on the
  principal-log domain. Take $K=\operatorname{diag}(1,10)$,
  $\Gamma(t)=1.1+0.9\cos t+0.2i\sin t$, and $c=-0.8$. The original ellipse has real range
  $[0.2,2]$, encloses 1 but not 10; after shifting, $\lambda_1+c=0.2>0$ and 9.2 remains excluded.
  But $\Gamma+c$ has real range $[-0.6,1.2]$, crosses the negative real axis and winds about 0.
  Thus the printed shifted principal-log integral is not defined by the stated branch rule.
- **Smallest next step.** The finite component is now proved as
  `Fit.diagonalLogLedger_shift_of_arg` (and on the paper's real domain as
  `Fit.ledger_shift_log_real`) in the ledger block of [`../formal/Seams.lean`](../formal/Seams.lean),
  using $\arg\lambda+\arg(1+c/\lambda)\in(-\pi,\pi]$ from `Complex.log_mul`.
  The [`A4 statement stub`](stubs/A4_contour_branch.lean) is therefore only archival. Next define
  contour regularity, cluster winding/separation, and avoidance of the chosen cut for both contours;
  combine these with B3's diagonal integral proof. The finite law does not replace the contour claim.
- **Closed when.** A compiling theorem proves both parts of eq. (7) with all contour, separation,
  nonzero-eigenvalue and branch-domain hypotheses, and the paper text is corrected or explicitly
  scoped to them. Supply the compile output and axiom audit (only `propext`,
  `Classical.choice`, `Quot.sound`).
