# C1 — numerical coefficient $A$

**Status: OPEN. Size: M.**

- **Exact claim / locator.** MTOD §1 reports $c=1$ coefficient $0.202692$ against
  $2/\pi^2=0.202642$, and $c=\tfrac12$ coefficient $0.103689$; the abstract/eq. (1) interprets the
  two-endpoint interval coefficient as $A=2c/\pi^2$. Digits beyond a justified asymptotic error bar
  are part of the numerical claim.
- **Exact obstruction.** The audit's free-fermion count for block sizes up to 800 gives
  $N/(\log\ell\,\log(1/\varepsilon))\approx0.23$–$0.26$, not $0.2026$. This is pre-asymptotic and
  inconclusive, not a refutation. The script producing $0.202692$ is absent from the shipped package;
  see [fit report §6](../fit_report.md).
- **Smallest next step.** Locate the original script and parameters. Otherwise rerun the same count
  at block sizes around $10^4$, publish the raw table, and extrapolate in $1/\log\ell$ with an error
  estimate and stability checks in $\varepsilon$.
- **Closed when.** A reproducible script and extrapolated uncertainty reproduce or correct the quoted
  digits, with any paper corrections applied. A finite-size agreement without an asymptotic error
  analysis does not also close [B4](B4_central_charge.md).
