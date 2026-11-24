# Retry queue

Source register: [`results/formal/FAILURES.md`](../formal/FAILURES.md). Scope and statements:
[`../specs/RETRY_SPEC.md`](../specs/RETRY_SPEC.md), Target 3. `OPEN` means the
register item remains unresolved as printed or its resolving proof/document is not installed.
Sizes estimate the *remaining* work: S < half a day, M a focused proof/computation, L a project or external rerun.
`DIAGNOSED` means the obstruction is identified and measured, and what is left is a documented change
rather than an open question.

| id | claim | why it failed | next step | size (S/M/L) |
|---|---|---|---|---|
| [A4 — OPEN](A4_contour_branch.md) | WPMK Prop. 10(c), eq. (7): shifted/scaled contour ledger | Printed shift hypotheses omit the logarithm branch-domain condition; an ellipse crosses the cut | Reuse the checked branch law; state contour/cut admissibility and join it to B3 | M |
| [B1 — CLOSED](B1_alpha0_general.md) | Light Cor. 4.8 = WPMK Cor. 7: finite ground-row $\alpha_0$ bound | Formerly real cube roots plus Hölder | Closed by [`Fit.alpha0_cube_bound`](../formal/Seams.lean#L215); no retry | S |
| [B2 — CLOSED](B2_wall_metric.md) | WPMK Thm. 13: derivative-defined wall metric | Formerly derivatives into a complex matrix space | Closed by [`Fit.wallChart_metric_formula`](../formal/Seams.lean#L509); no retry | S |
| [B3 — CLOSED for diagonal K / OPEN in general](B3_contour_ledger.md) | WPMK Prop. 10(c): contour ledger and log laws | Diagonal case proved (`Fit.ledger_diagonal`); unrestricted complex shift law false and refuted | Prove the general-`K` case (needs the spectral theorem) and add the contour branch hypothesis (A4) | L |
| [B4 — OPEN](B4_central_charge.md) | MTOD §1: interval census coefficient $A=2c/\pi^2$ | CFT asymptotic, with no finite formal statement; coefficient not reproduced | State a finite-block estimate and its limit, or isolate the precise cited CFT theorem | L |
| [B5 — OPEN](B5_census_exit.md) | MTOD §6.2: scoped coupled-chain exit at $\langle K\rangle=2$ | Continuum limit and endpoint-filter protocol are unestablished | Fix the model/protocol, prove a finite-block statement, then prove the stated limit | L |
| [B6 — OPEN](B6_neutrino_ledger.md) | WPMK §7.4: ledger $W$, about-half memory reading | Only stored-artifact postprocessing was rerun; K2 fails and the physical reading is interpretive | Rerun the pinned external simulation end-to-end, or narrow the claim to the stored arithmetic | L |
| [B7 — CLOSED as scope](B7_readings.md) | `[H]` readings: light as carrier, matter as source, $\Gamma$ as physical reflection | Each identifies a proved identity (the contour ledger and speed limit; $E_B=\lVert PH(1-P)\rVert^2$; $\Gamma=\tanh(\varepsilon/2)$) with an object outside the model, so no typed statement is available without adding that object | Retained as framing; WPMK §Limits already grades them `[H]` — the only gap is the abstract and summary, closed by the [C3](C3_k2.md) hedges | S |
| [C1 — OPEN, estimator fixed](C1_coefficient.md) | MTOD §1: interval census coefficient $A=2c/\pi^2$ | The quoted `0.202692` is **hard-coded** in the recovered LADDER-CHECK-01 — never computed. A fixed estimator through $L=24000$ gives $\hat A$ drifting $0.1980\to0.2003$, and the extrapolation is model-dominated: defensible range $0.2026$–$0.2058$, with the quoted digit at the low end | Quote a range and the estimator, or prove the asymptote | M |
| [C2 — DIAGNOSED](C2_filter_digits.md) | MTOD `s09`: exit digits at endpoint filter $10^{-12}$ | Not a protocol dispute: the governing level sits at the filter edge, so the exit is reproducible only to 3–4 digits at $10^{-12}$ (a $10^{-14}$ perturbation moves it by $7\times10^{-5}$; the three artifacts spread by the same). At $10^{-9}$ all agree to 8 digits | Quote the exit at filter $10^{-9}$ (or to 3 digits at $10^{-12}$) and print the filter table | S |
| [C3 — AUDITED](C3_k2.md) | WPMK §7.4 K2: nine predicted $G$ values within 0.05 | Designed kill line fails: $0.100686060460>0.05$, and the paper prints that itself. Claim audit: nothing states or implies the predictor was established; `0.512427935` is `[M]` arithmetic; the angular-moment attribution is `[H]` and is ungraded only in the abstract and summary | Two one-clause hedges in the abstract and summary; nothing to retract | S |
| [A6 — CLOSED in the commuting case](A6_b126_positivity.md) | WPMK source-insertion theorem / Atlas B126: $q_C(b)\ge0$ for $K=K^\dagger>0$ | Card false unqualified; commuting case proved by [`Fit.b126_nonneg`](../formal/Seams.lean) | The coupled case, where $PK(1-P)\neq0$, is open — see the Schur entry below | M |
| [S1 — mathematics closed, assembly open](https://github.com/dicipler-pixel/yang-mills-lean/blob/e81bbc75f839b8a856afc89d4713b5e2a7e78358/SCHUR_INERTIA_BRIDGE.md) | Schur-inertia certificate vs the corpus lift | Dictionary settled (conditional COROLLARY, not SAME) and **Haynsworth proved** as [`Fit.SchurInertia.inertia_add_schur`](../formal/Joins.lean) | Assembly only: real/complex adapter (realification doubles dimension), range/line glue from a negative trial vector, and the physical `K(z) ≤ S(z) ≤ A−zI` inputs | S |
| [S2 — CLOSED](../cross_links.md) | *Weight Between and the Exit Line* (DOI 10.5281/zenodo.23969285): $X_A\le\tfrac14$ for a complex Hermitian contraction | No gap: `MatterGas.local_defect_le_quarter` (`MatterGas/Boundary.lean:87`) is already stated over $\mathbb{C}$; the earlier entry here said real-only and was wrong | Done in two lines — `Fit.local_defect_le_quarter_C`, then `Fit.boundary_le_quarter_C` from `boundary_le_local_defect` | — |

## Verification of B1 and B2

Lean 4.35.0 was run on `CheckClosed.lean`, a copy of `results/formal/Seams.lean`, from
a scratch copy; `LEAN_PATH` was prepended with the three prescribed sibling-library
roots. Command:

```text
lean CheckClosed.lean
```

It exited 0 (linter warnings only). The relevant output, including the source file's own
`#print axioms` commands, was:

```text
'Fit.alpha0_cube_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Fit.wallChart_metric_formula' depends on axioms: [propext, Classical.choice, Quot.sound]
```

For the canonical package check, run `results/formal/build.sh`; it compiles
`Seams.lean`, `Refutations.lean`, `Joins.lean` and `Thm38_one_mode.lean`. Nothing in `retry/stubs/` is imported or built. Stubs contain
`sorry`, are not evidence of closure, and deliberately have no `#print axioms` audit.
Each of `A4_contour_branch.lean`, `B3_contour_ledger.lean`, and `A6_b126_positivity.lean`
was separately checked with `lean <stub-file>` after its final edit: exit 0, with only the expected
`declaration uses sorry` warning(s). The A6 stub is archival after this round's proof; the B3 stub
retains a formally false shift target solely to document the specification defect.
