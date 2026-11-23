# S6 fit report: opened-matter exit law

## Bottom line

**Main verdict: EXTRA-HYPOTHESIS.** The exact identity $\langle K\rangle=2\iff E(0)E(\pi)=u^2$ and the numerical event “a filtered finite-block census crosses the unit disk” are different statements. At the source's $N=2000$, $L=40$, $\delta=10^{-9}$ settings, the three published coupled-SSH comparisons agree to $7.1\times10^{-8}$ or better in my rerun; that precision is window- and implementation-dependent. The band-average theorem does **not** imply the finite-block crossing. Coupling, spatial partition, endpoint filter, and a controlled ring/block/numerical limit are extra hypotheses. MTOD ultimately says this itself: its exact average is `[T]`, its measured crossing is `[V]`, and the explanation is `[C]`.

Two subsidiary comparisons are:

| Seam | Verdict | Weight and reason |
|---|---|---|
| MTOD Prop. 3 vs formal-reproduction P1/P2 | **SAME** | Same projector, same Petermann definition, same unbroken-band domain, same integral and endpoint factorization. MTOD grades Prop. 3 `[T]`; the reproduction gives manuscript proofs but expressly does not claim Lean coverage. |
| MTOD pointwise $K(k)$ vs Atlas B73's Petermann exponent | **COROLLARY** | For a simple square-root EP with band separation $\Delta=2|E|$, MTOD gives $K-1=u^2/E^2=4u^2/\Delta^2$, hence $K\sim\Delta^{-2}$. This does not derive B73's separate curvature exponent $F\sim\Delta^{-3}$. Both cards label their theorem-level claims `[T]`/`theorem`. |

There is **no CONFLICT between the final, properly scoped MTOD statements**. There is a direct conflict with any *unrestricted* implication “$\langle K\rangle=2$ forces a census exit”: the document's own $w=0$ counterexample falsifies that implication exactly.

## Exact texts compared

Primary MTOD file: `attachments/we-are-going-to-vt2t/matter_then_on_down_v1.pdf`. Formal-review paths below are relative to `.scratch/fit/corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/`.

### MTOD, p. 6, Proposition 3

> “The Petermann factor of the lower band is $K(k)=1+u^2/E(k)^2$, and for $A=v^2+w^2-u^2>|2vw|$ its band average is $\langle K\rangle=1+u^2/\sqrt{A^2-B^2}=1+u^2/(E(0)E(\pi))$, $B=2vw$. Hence $\langle K\rangle=2\iff E(0)E(\pi)=u^2$. [T]”

The same page sharply limits the numerical identification:

> “With $w=0$ and $v^2=2u^2$ the band average is exactly 2, yet no block level ever leaves $\{0,1\}$ [T]. So the average alone does not force an exit; the coupling and the partition are part of the law.”

> “What survives: on the coupled PT-symmetric chain with whole-cell blocks and the stated filter, the census leaves the disk where $E(0)E(\pi)=u^2$, to $4\times10^{-8}$ [V]; why it does is open [C].”

MTOD p. 7 again lists as open:

> “a proof that the exit happens exactly at $\langle K\rangle=2$ on the coupled chain; a filter-independent definition of the massive exit (filter, ring and block sizes, order of limits)…”

### Formal reproduction, `manuscript/petermann_scope.md`, P2–P3

P2 assumes $A>|B|$ and proves the same average. It then says:

> “This equivalence concerns the **band average**. It does not prove that a finite block covariance crosses a chosen complex-coordinate boundary at that same parameter. Such an assertion must specify the block, boundary conditions, eigenvalue filter, numerical error and limiting procedure.”

P3 gives the same decoupled counterexample and calls it “an exact counterexample to a universal claim over all such PT-symmetric bands and spatial partitions.” This is agreement, not a new independent result.

### Atlas B73 (`atlas_bridges.json`, id B73, grade `theorem`)

> “$\langle L|R\rangle\sim\mathrm{gap}\Rightarrow K\sim\mathrm{gap}^{-2}$, $F\sim\mathrm{gap}^{-3}$”

Its setting is “a family approaching a square-root exceptional point” with a simple Jordan block. Its Reference row names *Paper XI v21 / What Transport Keeps*, Theorem 3, Lemma 1, Proposition 5. That primary paper is absent, so I checked only the Petermann consequence written on the card, not its cited proof or the curvature claim.

## Derivation checked

For $H=d\cdot\sigma$, use the bilinear dot product $E^2=d\cdot d$. Pauli algebra gives

$$H^2=E^2I,\qquad \operatorname{Tr}H=0,\qquad \operatorname{Tr}(H^\dagger H)=2\sum_j|d_j|^2.$$

For $P=(I-H/E)/2$,

$$\operatorname{Tr}(P^\dagger P)
=\frac14\left(2+\frac{\operatorname{Tr}(H^\dagger H)}{|E|^2}\right)
=\frac12\left(1+\frac{\sum_j|d_j|^2}{|E|^2}\right).$$

On the SSH band, $q=v+we^{ik}$ and $d=(\operatorname{Re}q,\operatorname{Im}q,iu)$. Hence $E^2=|q|^2-u^2=A+B\cos k$ and $\sum_j|d_j|^2=|q|^2+u^2$, so

$$K(k)=1+\frac{u^2}{E(k)^2}.$$

The assumption $A>|B|$ makes $A\pm B>0$ and $E(k)^2>0$ for every $k$. The elementary integral and nonnegative square-root factorization then give

$$\frac1{2\pi}\int_0^{2\pi}\frac{dk}{A+B\cos k}=\frac1{\sqrt{A^2-B^2}},$$

$$E(0)E(\pi)=\sqrt{A+B}\sqrt{A-B}=\sqrt{A^2-B^2}.$$

This closes every algebraic step in Prop. 3. It also resolves an implementation typing point: $P$ is rank one, so $P^\dagger P$ has one nonzero eigenvalue, equal to its trace. Therefore the scripts' $\|P\|_2^2$ equals the proposition's $\operatorname{Tr}(P^\dagger P)=\|P\|_F^2$.

For $w=1$, write $x=v^2$. On any strictly unbroken branch, the line $\langle K\rangle=2$ becomes

$$x^2-2(1+u^2)x+1-2u^2=0,$$

so

$$x=1+u^2\pm u\sqrt{u^2+4}.$$

The lower branch used by scripts `s05a/s05b` is therefore

$$\boxed{v_{\rm pred}=\sqrt{1+u^2-u\sqrt{u^2+4}}}\qquad(0<u<1).$$

This gives all nine printed lower-branch values immediately: the six `s05a` values include $0.798752136245$, $0.695188857445$, $0.586648853937$, $0.468213192462$, and $0.327357937021$, and the three `s05b` values appear in the rerun below. It is an exact parametrization of the **band-average line**, not a proof of the census exit. The line also lies strictly before the lower critical point: for $0<u<1$, $v_{\rm pred}<1-u$ is equivalent, after squaring positive sides, to $\sqrt{u^2+4}>2$, which is true.

For Atlas B73, approaching a simple square-root EP means $E$ vanishes like the square root of the parameter distance. If $\Delta=2|E|$ is the band separation, the pointwise formula is exactly

$$K-1=\frac{u^2}{E^2}=\frac{4u^2}{\Delta^2}.$$

Thus the $K\sim\Delta^{-2}$ clause is a corollary in this two-band model. No statement about the finite-block census follows from this asymptotic.

## Independent numerical reruns

Reproduction code: `s6_exit_audit.py`. It constructs $P=(I-H/E)/2$ directly, rather than using MTOD's left/right-eigenvector projector assembly, forms Fourier coefficients on whole-cell blocks, and applies the principal-log/filter instrument. Commands used one BLAS thread unless noted:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py analytic
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py ssh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py size
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py ssh_filter
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py second
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py counterexample
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 s6_exit_audit.py solver
```

### Pointwise formula, quadrature, and closed form

Pasted from `s6_analytic.out`:

```text
80x17 SSH points: max |Tr(P*P)-(1+u^2/E^2)| = 1.421e-14
max ||P^2-P||_inf = 5.329e-15; direct-vs-eigenprojector max error = 2.891e-15
v=0.3 w=1 u=0.5: quad=1.425258635900 closed=1.425258635900 E0Epi=0.587877538268
v=0.7 w=1 u=0.2: quad=1.105962588565 closed=1.105962588565 E0Epi=0.377491721764
v=1.6 w=1 u=0.5: quad=1.295429032231 closed=1.295429032231 E0Epi=0.846226919922
v=2 w=0.4 u=0.1: quad=1.002611535822 closed=1.002611535822 E0Epi=3.829164399709
v=0.747401425428 w=1 u=0.25: quad=2.000000000060 closed=2.000000000060 E0Epi=0.062499999996
worst |quadrature-closed|=2.753e-14; worst factoring discrepancy=2.176e-14
u=0.20: v_pred=0.798752136245, meanK=2.000000000000, EP at v=0.80
u=0.25: v_pred=0.747401425428, meanK=2.000000000000, EP at v=0.75
u=0.30: v_pred=0.695188857445, meanK=2.000000000000, EP at v=0.70
u=0.40: v_pred=0.586648853937, meanK=2.000000000000, EP at v=0.60
u=0.45: v_pred=0.529150262213, meanK=2.000000000000, EP at v=0.55
u=0.50: v_pred=0.468213192462, meanK=2.000000000000, EP at v=0.50
u=0.60: v_pred=0.327357937021, meanK=2.000000000000, EP at v=0.40
u=0.65: v_pred=0.235726207892, meanK=2.000000000000, EP at v=0.35
u=0.70: v_pred=0.082015809274, meanK=2.000000000000, EP at v=0.30
```

### The three reported coupled SSH exits

MTOD p. 6 and printed script `s05b_predict_exit.py`, pp. 12–13, report differences $+4.04\times10^{-8}$, $-1.53\times10^{-9}$, $-3.70\times10^{-8}$ for $u=.25,.45,.65$. My rerun (`s6_ssh.out`) gives:

```text
u=0.25 predicted=0.7474014254 finite_measured=0.7474014651 difference=+3.965e-08
u=0.45 predicted=0.5291502622 finite_measured=0.5291502550 difference=-7.165e-09
u=0.65 predicted=0.2357262079 finite_measured=0.2357261373 difference=-7.060e-08
```

The first two measured values reproduce to seven decimals, and the first unrounded difference also matches closely. At $u=.65$, my measured value is one last-digit unit below the printed `0.2357262`, and its unrounded discrepancy exceeds the prose bound $4\times10^{-8}$. This is not a mathematical refutation of the approximate line. It is a failure to reproduce the stated precision bound across a direct but algebraically equivalent implementation.

The solver diagnostic (`s6_solver.out`) isolates the scale of that sensitivity:

```text
max direct-vs-left/right projector entry difference at v_pred: 1.176e-15
direct     + scipy eigvals: exit=0.235726137296; delta from closed=-7.060e-08
direct     + numpy eigvals: exit=0.235726137296; delta from closed=-7.060e-08
left_right + scipy eigvals: exit=0.235726146097; delta from closed=-6.179e-08
left_right + numpy eigvals: exit=0.235726146097; delta from closed=-6.179e-08
```

A projector-entry difference of $1.18\times10^{-15}$ moves this nonnormal finite-spectrum crossing by about $9\times10^{-9}$; changing SciPy to NumPy did not change the result. Repeating with four BLAS threads gave identical output (`s6_solver_4threads.out`). Consequently the numerical coincidence is strong, but the last $10^{-8}$ digits are not certified.

### Block/ring stability and the missing SSH filter control

At $u=.5$, MTOD reports $v_{\rm exit}\simeq.468$ under a larger block/ring. My rerun (`s6_size.out`) agrees at the displayed precision:

```text
N=1000 L=20: exit=0.4682131836; minus v_pred(0.4682131925)=-8.890e-09
N=2000 L=40: exit=0.4682131761; minus v_pred(0.4682131925)=-1.634e-08
N=4000 L=40: exit=0.4682131826; minus v_pred(0.4682131925)=-9.821e-09
N=2000 L=160: exit=0.4682128427; minus v_pred(0.4682131925)=-3.498e-07
```

This is stability at fixed $\delta=10^{-9}$, not convergence. I added the missing SSH endpoint-window sweep (`s6_ssh_filter.out`):

```text
delta=1e-06: exit=0.468213192420; minus v_pred=-4.206e-11
delta=1e-08: exit=0.468213176122; minus v_pred=-1.634e-08
delta=1e-09: exit=0.468213176122; minus v_pred=-1.634e-08
delta=1e-10: exit=0.468213176122; minus v_pred=-1.634e-08
delta=1e-12: exit=0.468210896244; minus v_pred=-2.296e-06
```

So even the massless SSH returned crossing depends on the window at sufficiently tight cutoff. This does not kill the numerical observation; it identifies the observation as a property of the finite filtered instrument and leaves the order of limits unresolved, exactly as the formal reproduction warns.

### Second-model limits and filter sensitivity

MTOD §6.2, findings 1–2, and scripts `s06`/`s09` use $d=(t_1+\cos k,\sin k,m+i\gamma)$. My representative rerun at $t_1=.5$ (`s6_second.out`) was:

```text
t1=0.5 m=0.4 delta=1e-06: gamma_exit=0.271636929, meanK=1.057972846
t1=0.5 m=0.4 delta=1e-09: gamma_exit=0.169169935, meanK=1.022352492
t1=0.5 m=0.4 delta=1e-12: gamma_exit=0.122768982, meanK=1.011740924
t1=0.5 m=0 delta=1e-08: gamma_exit=0.474341647, meanK=1.999999949
t1=0.5 m=0 delta=1e-12: gamma_exit=0.474127179, meanK=1.995005893
```

This independently supports both qualitative points: mass destroys the $\langle K\rangle=2$ coincidence, and the massive crossing moves substantially with the filter. At the loose two filters my numbers match the shipped review. At $\delta=10^{-12}$, exact digits are unstable across records: MTOD `s09` prints massive `0.122721579` and massless `0.474123961`; `review/incoming_scope_and_exit_audit.md` instead records `0.122791366` and `0.474227956`; my direct run gives the values above. These differences are further evidence not to treat the tight-filter numbers as a validated physical threshold.

The package's review protocol (`review/INCOMING_EXIT_FILTER_PROTOCOL.md`) correctly says that its scan “is not a proof of a unique crossing or of the first crossing over a continuous parameter interval.” The same limitation applies to my bisection rerun.

### Exact decoupled counterexample

For $w=0$, $H(k)$ and hence $P(k)$ are independent of $k$. The infinite-chain real-space projector is $I_{\rm cells}\otimes P$, and compression to whole cells is again idempotent. Therefore every compressed eigenvalue is $0$ or $1$, and $\Gamma=1-2\nu=\pm1$. Meanwhile $v^2=2u^2$ gives $E^2=v^2-u^2=u^2$ and $\langle K\rangle=1+u^2/u^2=2$.

Numerical witness from `s6_counterexample.out`:

```text
w=0, u=0.5, v=sqrt(2)u: meanK=2.000000000000000
max finite-block eigenvalue distance from {0,1}=1.884e-15; ||C^2-C||_inf=1.332e-15
retained levels at delta=1e-9: 0; all Gamma within 3.768e-15 of +/-1
```

This is the precise contradiction pair for any unrestricted exit implication:

1. Candidate implication: $\langle K\rangle=2\Rightarrow$ some retained block level leaves the disk.
2. Witness: $w=0$, $v^2=2u^2$, whole-unit-cell compression has $\langle K\rangle=2$, all $\nu\in\{0,1\}$, and no retained level.

## Grade and formal-status audit

- **Prop. 3's `[T]` is justified as a written theorem.** The missing algebra is elementary and supplied above; my numerical checks agree. It is not a theorem about the finite census.
- **The exit's `[V]` plus explanation `[C]` is the right grade.** No step currently proves that the band average determines eigenvalues of a spatial compression. A merged programme must not upgrade this to SAME/COROLLARY at theorem level.
- **The phrase “to $4\times10^{-8}$” is too strong as a general numerical tolerance.** My equivalent direct implementation obtained $-7.06\times10^{-8}$ at $u=.65$. The missing step is a validated error bound for the nonnormal compressed eigenproblem and its near-endpoint logarithms. Keep the number as a source-specific run record, or relax the external claim to approximately $10^{-7}$ pending such a bound.
- **No Lean theorem should be inferred.** `lean/formalization_status.md` in the Matter/Gases package expressly says “Petermann statements P1–P2 are not claimed machine-checked by this package.” The old repository's `PAPER_SCOPE.md` and `LIMITATIONS.md` also contain no non-Hermitian Petermann/exit coverage, and a search of its Lean sources found no such declarations. I did not run Lean because there is no shipped formal statement of this proposition to check.
- **No cross-document grade mismatch was found for the properly corresponding claims.** MTOD `[T]` and Atlas B73 `theorem` agree on the Petermann scaling weight; MTOD `[V]/[C]` and the formal reproduction's “open conjectural identification” agree on the finite exit.

## Scope not checked

The full texts of *Paper XI v21 / What Transport Keeps*, B81's curvature source, and the gravity-side papers are absent. I therefore did not verify B73's cited proof, its curvature exponent, or any broader EP classification. A search of all 207 derived Atlas cards found no card stating $E(0)E(\pi)=u^2$ or a finite-census exit theorem, so the Atlas is not independent evidence for that exact line.

I recomputed the three SSH exits specifically printed with differences, all nine analytic lower-line values, four SSH size choices, five SSH filters, and representative second-model massive/massless filter cases. I did not rerun every source setting, prove uniqueness of a continuous crossing, or take an exact arithmetic/infinite-limit transcription of the nonnormal spectrum. Those are precisely the steps still required to turn the numerical exit coincidence into a theorem.

## Files

- `S6_REPORT.md` — this report.
- `s6_exit_audit.py` — all reruns and independent projector construction.
- `s6_analytic.out`, `s6_ssh.out`, `s6_size.out`, `s6_ssh_filter.out`, `s6_second.out`, `s6_counterexample.out`, `s6_solver.out` — raw outputs quoted above.
- `s6_solver_4threads.out`, `s6_ssh_4threads.out` — thread-count controls.
