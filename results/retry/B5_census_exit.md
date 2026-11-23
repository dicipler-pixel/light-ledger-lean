# B5 — census exit at $\langle K\rangle=2$

**Status: OPEN. Size: L.**

- **Exact claim / locator.** MTOD §6.2 and §7 (“Open”): prove that the coupled-chain census exits
  $|\Gamma|=1$ exactly at $\langle K\rangle=2$, in the stated PT-symmetric SSH setting and filter /
  partition protocol. Numerical agreement is reported on the massless SSH class; MTOD itself also
  reports that a mass term in the second model moves the exit to $\langle K\rangle\approx1.015$–$1.022$.
- **Exact obstruction.** The available evidence is finite-block spectral computation. No continuum
  limit is established, and the massive exit depends on the endpoint filter. The repo proves the
  algebraic exit line `exit_quadratic` / `exit_closed_form`, not the census theorem B5.
- **Smallest next step.** Freeze the Hamiltonian, band average, endpoint filter, ring/block sizes,
  and order of limits; state and prove one finite-block identity. Then prove convergence to the
  claimed continuum statement. Resolve [C2](C2_filter_digits.md) before quoting digits.
- **Closed when.** A compiling theorem proves the scoped $\langle K\rangle=2$ statement (including
  the limiting protocol), or the paper narrows/corrects it consistently with the counter-controls.
  Finite examples alone do not close the continuum claim.
