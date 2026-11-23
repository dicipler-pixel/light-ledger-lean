# C2 — exit digits at filter $10^{-12}$: a resolution floor, not a protocol dispute

**Status: DIAGNOSED — and this is not a defect in the work.** The disagreement between the printed
digits and the shipped record is a resolution floor of the estimator, not a protocol bug and not an
error in the paper. What follows is a precision choice: quote eight digits at filter `1e-9`, or three
digits at `1e-12`. Nothing needs to change for the paper to be correct; it needs to change only if the
digits are meant to be reproducible by someone else.

- **Exact claim / locator.** MTOD `s09` prints, for massive $(t_1,m)=(0.5,0.4)$,
  $\gamma_{\rm exit}=0.122721579$, and for massless $(0.5,0)$, $0.474123961$ at endpoint filter
  $10^{-12}$. Shipped `review/incoming_exit_filter_results.json` records $0.122791365606$ and
  $0.474227955778$; see [fit report §6](../fit_report.md).

- **What was done.** The frozen estimator is **in** the shipped package
  (`review/incoming_exit_filter.py` + `review/INCOMING_EXIT_FILTER_PROTOCOL.md`). It was copied and
  rerun unchanged — same $N=2000$ antiperiodic ring, region $L=40$, $t_1=0.5$, scan then 26
  bisections, same filter and same rotation. **It does not reproduce its own shipped JSON at
  $10^{-12}$**: $0.122768981916$ against $0.122791365606$ ($m=0.4$), $0.474127178788$ against
  $0.474227955778$ ($m=0$). At filter $10^{-9}$ the same script and the JSON agree to $2.5\times
  10^{-9}$.

- **The mechanism, measured.** The level that sets the exit sits *at the filter edge*: at $10^{-12}$
  it is $|\nu|=1.21\times10^{-12}$ ($m=0.4$) and $|1-\nu|=1.002\times10^{-12}$ ($m=0$). A rotation
  read off $\log((1-\nu)/\nu)$ is therefore only as accurate as the *relative* accuracy of that
  eigenvalue. Perturbing the $2L\times2L$ block by $10^{-14}$ relative moves that level's rotation by
  $6.5\times10^{-5}$ ($m=0.4$) and $3.2\times10^{-4}$ ($m=0$), and moves the exit by
  $7.0\times10^{-5}$ and $1.6\times10^{-4}$. At filter $10^{-9}$ the governing level is at
  $8.7\times10^{-9}$ / $1.6\times10^{-5}$ and the same perturbation moves the exit by $6.6\times
  10^{-8}$ / $2.2\times10^{-9}$.

  So the reproduction floor of the exit scales as $1/\text{filter}$: about eight digits at $10^{-9}$,
  about **three or four at $10^{-12}$**. The three artifacts spread over $7.0\times10^{-5}$
  (paper $0.122721579$, JSON $0.122791365606$, rerun $0.122768981916$) and $1.0\times10^{-4}$
  — which is exactly the size of that floor. **No implementation can match nine digits at that
  filter, so the recorded disagreement is not a difference of protocol.**

- **A second, independent effect.** The exit is genuinely filter-dependent just below $10^{-11}$:
  for $m=0.4$ it is $0.169169935$ at $3\times10^{-12}$ (12 levels retained) and $0.122768982$ at
  $10^{-12}$ (14 retained) — a 28% jump as two levels enter. So the $10^{-12}$ value is a *different
  exit*, not a refinement of the $10^{-9}$ one. For $m=0$ the move starts earlier: $0.474341647$ at
  $10^{-9}$ (14 retained), $0.474340884$ at $10^{-10}$ (18), $0.474127179$ at $10^{-12}$ (22).

- **Smallest next step.** Quote the exit where it is stable. Reproducible in this environment, and
  agreeing with the shipped record to eight digits: filter $10^{-9}$, $m=0.4$ → $0.16916993$
  (shipped $0.169169932476$, rerun $0.169169934930$); $m=0$ → $0.47434165$ (shipped
  $0.474341649095$, rerun $0.474341646851$). If the $10^{-12}$ value is wanted, print it to three
  digits and show the filter table, as the protocol document already asks.

- **Closed when.** Optionally: the paper adopts filter $10^{-9}$ or $10^{-10}$ and quotes at most
  eight digits, or quotes the $10^{-12}$ value to three digits and cites the filter-dependence
  table. Not doing so is a defensible editorial choice; the number is simply not reproducible past
  the fourth digit at that filter, by anyone. Either way this does not touch [B5](B5_census_exit.md): matching digits never established
  the continuum claim, and the protocol's own classification — "endpoint-filter sensitivity, not a
  new physical measurement" — is the honest reading.

- **Reproduce.** `python3 results/scripts/c2_filter_stability.py` (numpy + scipy, about 20 s); the run
  recorded here is [`scripts/c2_filter_stability.out`](../scripts/c2_filter_stability.out).
