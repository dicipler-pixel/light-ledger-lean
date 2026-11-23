# C2 — exit digits at filter $10^{-12}$

**Status: OPEN. Size: S.**

- **Exact claim / locator.** MTOD `s09` prints, for massive $(t_1,m)=(0.5,0.4)$,
  $\gamma_{\rm exit}=0.122721579$, and for massless $(0.5,0)$, $0.474123961$ at endpoint filter
  $10^{-12}$. Shipped `review/incoming_exit_filter_results.json` instead records $0.1227913656$ and
  $0.4742279558$; see [fit report §6](../fit_report.md).
- **Exact obstruction.** The paper's own output and the shipped record disagree under what should be
  the same filter. Filter, ring/block sizes, band partition, code revision and interpolation /
  bisection termination are not pinned together tightly enough to identify the source.
- **Smallest next step.** Freeze one protocol and code revision; rerun exactly the two rows above,
  regenerate `s09` output and JSON atomically, and diff every input field before comparing digits.
- **Closed when.** Both published digit strings agree with a reproducible artifact under the named
  protocol, or the paper adopts the corrected values. The continuum claim [B5](B5_census_exit.md)
  remains separate; matching digits alone do not establish it.
