# C1 — numerical coefficient $A$

**Status: OPEN — but the estimator is now fixed and independently confirmed, and the quoted digit is
shown to be asserted rather than computed. Size: M → S for the wording, L for the asymptote.**

- **Exact claim / locator.** MTOD §1 reports $c=1$ coefficient $0.202692$ against
  $2/\pi^2=0.202642$, and $c=\tfrac12$ coefficient $0.103689$; the abstract/eq. (1) interprets the
  two-endpoint interval coefficient as $A=2c/\pi^2$. Digits beyond a justified asymptotic error bar
  are part of the numerical claim.

- **What is now settled.**
  * **The source digit is hard-coded.** The recovered `LADDER-CHECK-01` prints `measured 0.202692`
    beside `2/pi^2` (line 15) and computes nothing. That proves this reporting gate did not compute it;
    it does **not** prove the number was never computed anywhere, and the correct statement is that its
    **generating protocol was not recovered**.
  * **The convention.** The window is inclusive, $\varepsilon\le\nu\le1-\varepsilon$, which is
    exactly $\lvert\log\frac{1-\nu}{\nu}\rvert\le\Lambda_\varepsilon$ with
    $\Lambda_\varepsilon=\log\frac{1-\varepsilon}{\varepsilon}$ — the exact $\Lambda$, not the
    asymptotic $\log(1/\varepsilon)$.
  * **A fixed estimator, computed to $L=24000$.** Half-filled critical chain, contiguous interval of
    $L$ sites, occupations $\nu$ from the Toeplitz matrix; $N(\Lambda)$ counts the window; the slope
    $dN/d\Lambda$ on a 641-point grid $\Lambda=5+k/32\le25$; then
    $\hat A=N'(\Lambda)/\log L$ and a fit $\hat A=A_\infty+c_1/\log L+c_2/\log^2L$. The raw table is
    reproducible: rebuilt from scratch here, it matches at $L=1600$ and $L=2400$ to every digit
    (slope $1.467354$, $1.551489$; $N(5)=10$; $N(25)=38,40$).

- **The answer: consistent, not reproduced — and the range is what should be quoted.** $\hat A$ drifts
  $0.1980\to0.2003$ over $L=200\ldots24000$ without flattening, so the extrapolation is
  model-dominated: degree 1 in $1/\log L$ gives $0.202990$, degree 2 gives $0.205784$, degree 1 over
  $L\ge2400$ gives $0.202594$, degree 2 over $L\ge2400$ gives $0.203604$, degree 3 gives $0.1565$.
  **Defensible range $0.2026$–$0.2058$**, inside which $0.202692$ sits at the low end. The quoted
  digit is therefore *consistent* with a recomputation but **not reproduced to five or six digits**,
  and the paper's agreement with $2/\pi^2$ to $5\times10^{-5}$ is not evidence that it was computed.

- **Smallest next step.** Quote a range, not a digit, or state the estimator and fit form beside the
  number. Anything tighter needs the asymptote below.

- **Closed when.** A reproducible script and an extrapolated uncertainty reproduce or correct the
  quoted digits, with any paper corrections applied. Neither the range above nor a finite-size
  agreement closes [B4](B4_central_charge.md), which needs the continuum statement, not a fit.

- **Reproduce, and it does.** [`scripts/c1/reproduce.sh`](../scripts/c1/reproduce.sh) runs the whole
  pipeline — the completeness check, the eleven block sizes up to `L = 24000`, the dense-window
  analysis, and the validation — in **10 m 31 s, exit 0, all validation checks passing**
  ([`reproduce.out`](../scripts/c1/reproduce.out)). It regenerates the committed artefacts **exactly**:
  all **84 rows** of [`c1_dense_table.csv`](../scripts/c1/c1_dense_table.csv) agree with the committed
  file to `0.000e+00` in every column, and [`c1_dense_fits.json`](../scripts/c1/c1_dense_fits.json)
  matches in all 294 keys with nothing differing. (An earlier version of this entry pointed at a script
  that exited 2 for want of four files; those are now beside it, and this is the diff.)
