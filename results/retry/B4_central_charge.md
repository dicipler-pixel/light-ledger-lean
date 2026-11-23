# B4 — census coefficient and central charge

**Status: OPEN. Size: L.**

- **Exact claim / locator.** MTOD §1, eq. (1): for correlation length $\xi$ and central charge $c$,
  $N=|\partial A|(c/\pi^2)\log(\xi/a)\log(1/\varepsilon)+\cdots$, so a two-endpoint interval has
  $A=2c/\pi^2$. The paper labels the coefficient theorem `[T]` and its digits `[V]`.
- **Exact obstruction.** This is a CFT asymptotic, not finite algebra. No formal definitions of the
  restricted correlation matrix, the continuum limit, or the error term are supplied; therefore no
  faithful Lean statement currently exists. The associated numerical miss is [C1](C1_coefficient.md).
- **Smallest next step.** Write the finite-block counting function and a quantified
  $(\ell,\varepsilon,L)\to$ limit, then identify the exact external CFT theorem and hypotheses
  needed for $2c/\pi^2$. Do not make a `by sorry` stub until that statement is fixed.
- **Closed when.** Either the asymptotic is derived with a formal or precisely cited theorem and all
  limits/hypotheses, or the paper downgrades/corrects the claim. Closure also reconciles the C1
  numerical evidence rather than treating a simulation as a proof.
