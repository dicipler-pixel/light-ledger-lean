# S1 fit report: gap ladder and optical bounds

## Bottom line

**The mathematical spine fits.** Once WPMK's ground row is identified with Light's spectral measure, the finite dictionaries for `g`, `alpha_0`, `F`, and `M_-3` are exact, not merely analogous. Light's general optical upper bound is one Hölder/log-convexity step in WPMK's ladder. The finite commutator identity and the one-gap equality also check out.

This is not a blanket certificate for every sentence around that spine:

1. WPMK's logarithmic formulation needs a **nonempty active ground-row support**; at zero support `log S_k` is undefined although the multiplicative inequalities survive as `0 <= 0`.
2. WPMK Proposition 6's finite-matrix double-commutator identity is proved, but its subsequent broad continuum TRK sentence imports unbounded-operator/ground-state hypotheses not supplied by Appendix A.4's algebra.
3. Atlas B131's shorthand `F = <K>` is not the definition in either primary text and cannot safely be read with WPMK's `K` as the probe.
4. Neither shipped Lean library proves the general Corollary 7 Hölder step. The old repository explicitly says so; WPMK's `[L]` tag is accurately limited to a different, middle-rung inequality.

I found **no CONFLICT** between Light (4.M5), WPMK Corollary 7, and their common oscillator realization. The counterexamples below apply only after deleting stated hypotheses, and are labelled as such rather than misreported as conflicts.

## Evidence and reproducibility

* **WPMK**: *What the Present Must Keep* v1.1, section 3.1 (PDF p. 3) and Appendix A.4 (PDF p. 13); shipped LaTeX lines 79--107 and 336; `lean/Memory.lean:78--90`; `checks/join/join_checks_01.py`.
* **Light**: *Light Keeps the Ledger* 7.2, section 4.9e (PDF pp. 33--35), Corollaries 4.7--4.8, equations (4.M2)--(4.M5), and section 4.10a (PDF pp. 39--40), equation (4.O3). The primary PDF was fetched from the [official Zenodo version record](https://zenodo.org/records/23043570); its MD5 is `57647fc0a2435b63280ab453df59fd8b`, matching that record. Local evidence copies are `light_7_2.pdf`, `light_7_2.txt`, and `light_7_2.html`. The raw HTML was consulted where PDF layout extraction was ambiguous.
* **Current old-side formalization**: `LightSpectral.lean:1--38,42--168,170--244,333--358`; `PAPER_SCOPE.md`; `LIMITATIONS.md:17--28`.
* **Atlas**: B131 (`grade: theorem`), including its equation, `why`, `witness`, and Reference row `Light ed. 7.2 / Proposition 4.5a, Corollaries 4.7--4.8`. B25 and B130 were used only to distinguish susceptibility and response formulas; no claim from an unavailable gravity paper is attributed here.
* **Independent computation**: [`gap_ladder_audit.py`](gap_ladder_audit.py), full rerun output in [`gap_ladder_audit.out`](gap_ladder_audit.out). The shipped join script was also rerun, not merely quoted.
* **Local Lean checks**: both WPMK `Memory.lean` and exact copies of old `Rigidity.lean` + `LightSpectral.lean` typechecked with exit status 0 under the VM's Lean 4.35.0 and preset Mathlib (linter warnings only). The copied old files' SHA-256 hashes matched the repository originals. This is a fresh typecheck, **not** a `lake build`, not the repositories' documented older CI runs, and not a Lean 4.33/4.34 version replay.

## Verdict ledger

Each row is a separate, narrowly typed comparison and has exactly one verdict.

| ID | Statements compared | Grades/evidence | Verdict |
|---|---|---|---|
| S1.1 | WPMK ground-row moments (section 3.1, p. 3) vs Light spectral definitions (4.M1)--(4.M2), pp. 33--34, and `LightSpectral.lean:42--61` | Light `[T]` general measure; WPMK `[T]`/finite algebra; Lean finite definitions | **SAME** under `mu = sum w_n delta_{t_n}`, dictionary proved below |
| S1.2 | WPMK Proposition 5, p. 3 / A.4, p. 13 vs Light `static_sq_le`, `LightSpectral.lean:79--100` | WPMK `[C; T]`, with `[L]` only for `S_0^2 <= S_-2 S_2`; old finite Lean | **COROLLARY**: Light's inequality is the `(-3,-1,1)` ladder step |
| S1.3 | WPMK Proposition 6's finite diagonal-`H` identity vs Light `F = integral t dmu` / (4.O3) | WPMK `[T; C; N]`; Light `[T]`; numerical run | **SAME** for finite positive gaps via the double-commutator derivation |
| S1.4 | WPMK Proposition 6's continuum sentence `K=qx, H=p^2/2m+V(x)` vs Light's explicit TRK/domain caveat after (4.M5), p. 35 | Both `[T]` in their intended scope; WPMK also `[C]` | **EXTRA-HYPOTHESIS**: self-adjoint ground-state and perturbation/form-domain assumptions are needed; A.4 itself gives only commutator algebra |
| S1.5 | Light Cor. 4.8 upper bound (4.M5), p. 34, vs WPMK Cor. 7, p. 3 | Light `[T]`; WPMK `[T; N]`; Atlas B131 `[theorem]` | **COROLLARY** of WPMK Prop. 5, with exact factor 2; equivalently the same result under the S1.1 dictionary |
| S1.6 | WPMK's `k mapsto log S_k` and one-active-gap reading at zero ground support vs its own positive-support Holder proof in A.4 | `[C; T]`, `[N]`, not a general Lean theorem | **EXTRA-HYPOTHESIS**: require some `w_n>0` (and `Delta_n>0`) for real logs and an active single-gap equality reading |
| S1.7 | Light section 4.10a oscillator saturation and (4.O3) vs WPMK Cor. 7's one-gap equality | Light `[T]`; old Lean checks formulas only; WPMK `[T; N]` | **SAME** spectral/algebraic statement; not a Lean derivation of the Gaussian or Heisenberg physics |
| S1.8 | Light (4.M2)/(4.M3) and Atlas B131's two-reading formula | Light `[T]`; current finite `kernelRatio_*`, `secant_*`; Atlas `[theorem]` | **SAME** on the primary domain `0 <= y1 < y2 < a^2`; B131 reproduces the theorem, and its numerical witness reruns correctly |
| S1.9 | Lean's `secant` at `y1=y2` (`LightSpectral.lean:57--59`) vs Atlas's divided-difference definition | Old finite Lean vs Atlas `[theorem]` | **EXTRA-HYPOTHESIS**: the literal Atlas formula needs `y1 != y2`; equality of the two notions at coincident arguments needs the continuous derivative extension |
| S1.10 | Atlas B131 `eqsub: F = <K> (oscillator budget)` vs primary `F=integral t dmu` and WPMK `F=1/2<[K,[H,K]]>` | Atlas `[theorem]`, primary `[T]` | **INCOMPARABLE** as literally typed shorthand: `K` is undefined there and cannot simply be WPMK's probe; see the explicit two-level witness |

## Primary statements and derivations

### S1.1 -- the dictionary really is exact (**SAME**)

WPMK introduces the full two-sided moment

> `S_k = sum_{i != j} |K_ij|^2 |Delta_ij|^k`

but then explicitly switches to the distinct ground row

> `S_k^(0) = sum_{n != 0} |K_n0|^2 Delta_n^k`, with `Delta_n = d_n-d_0 > 0`

(locator: WPMK section 3.1, p. 3). The superscript matters: the full ordered-pair sum and the ground-row sum are not numerically the same moment sequence. Only the latter is the optical sequence used below.

Light Theorem 4.6 uses a simple isolated ground state, bounded self-adjoint probes, and

> `psi_e = Q(sum_i e_i D_i)|0>`, `mu_e(U) = <psi_e,E_K(U)psi_e>`

with `K >= aI`, `a>0`, and finite `F_e = integral t dmu_e` (Light 7.2, pp. 33--34). To avoid a symbol collision, call WPMK's perturbation `D` here; Light's `K` is instead the reduced excitation-energy operator. For the finite ground row set

`w_n = |D_n0|^2`, `t_n = Delta_n = d_n-d_0 > 0`, `mu = sum_n w_n delta_{t_n}`.

Then, term by term,

`g = integral t^-2 dmu = S_-2 = g_KK`,
`alpha_0 = R(0) = integral 2t/t^2 dmu = 2S_-1`,
`F = integral t dmu = S_+1`, and
`M_-3 = integral t^-3 dmu = S_-3`.

These are exactly the old Lean definitions `metric`, `static`, `budget`, and `moment3` at `LightSpectral.lean:42--52`. Light's `a>0` and WPMK's positive ground gaps both make `t>0`; WPMK's `|D_n0|^2` and old Lean's `w_n >= 0` are the same nonnegative weights. The full ladder's absolute value `|Delta_ij|` and the ground row's unsigned `Delta_n>0` therefore play consistent, but distinct, roles.

### S1.2 -- which log-convexity step old Lean proves (**COROLLARY**)

WPMK Proposition 5 states, for `a<b<c`,

`S_b^(c-a) <= S_a^(c-b) S_c^(b-a)`  `[C; T; L only for S_0^2 <= S_-2 S_2]`.

Set `theta=(c-b)/(c-a)`, so `b=theta a+(1-theta)c`. Holder gives

`S_b = sum (w^theta t^(theta a)) (w^(1-theta) t^((1-theta)c))`
`     <= S_a^theta S_c^(1-theta)`.

In particular, `(a,b,c)=(-3,-1,1)` gives `theta=1/2`, hence

`S_-1^2 <= S_-3 S_+1`.

Multiplying by 4 and using the dictionary yields precisely old Lean's `static_sq_le`:

`alpha_0^2 = 4S_-1^2 <= 4S_-3 S_+1 = 4F M_-3`.

This differs from the WPMK `[L]` declaration. `Memory.lean:80--90` actually proves

`(sum a_i^2)^2 <= (sum (a_i/Delta_i)^2)(sum (a_i Delta_i)^2)`,

i.e. `S_0^2 <= S_-2 S_2`, after putting `a_i=|D_n0|`. Thus the new `[L]` tag is real and accurately narrow, but it cannot be pasted in as a proof of either old `static_sq_le` or Corollary 7. A shared formal library should expose one general finite moment/Hoelder lemma and derive both specializations.

### S1.3 and S1.4 -- rung +1: finite algebra versus continuum analysis

For finite `H=diag(d)` and Hermitian probe `D`, Appendix A.4's calculation reduces to

`[D,[H,D]]_00`
` = sum_n (D_0n (d_n-d_0)D_n0 - (d_0-d_n)D_0nD_n0)`
` = 2 sum_n Delta_n |D_n0|^2`.

Therefore `1/2 <0|[D,[H,D]]|0> = S_+1 = F`, proving **SAME** on the shared finite domain.

The formal canonical commutator calculation is also correct:

`[H,x]=-i hbar p/m`, `[x,[H,x]]=hbar^2/m`, so for `D=qx`
`1/2 <[D,[H,D]]> = q^2 hbar^2/(2m)`.

But it is only formal until operator domains and the ground-state spectral expansion are licensed. Light says this explicitly immediately after Corollary 4.8 (p. 35):

> “A finite-level truncation need not satisfy the full canonical sum rule. Unbounded physical dipoles also require their own perturbation-domain argument; Section 4.10a supplies one explicitly.”

Light Theorem 4.6 had used **bounded** probes and an isolated ground state. WPMK Proposition 6 instead says generally “For `K=qx` and `H=p^2/2m+V(x)` this is ...” while A.4 supplies no regularity or domain hypothesis for `V` or `x`. The missing step is precisely self-adjointness plus a normalized ground state and a common core/form-domain argument justifying the double commutator and its spectral sum.

A dropped-hypothesis witness is `V=0`: the algebraic double commutator still evaluates, but there is no normalizable ground state `|0>`, hence no ground-row moments or ground expectation of the claimed kind. Even if existence of a ground state is intended implicitly, the unbounded-domain step still comes from the cited TRK theorem or an argument like Light section 4.10a, not from A.4's finite algebra. Accordingly, the broad continuum sentence's `[T]` is too strong **as written for arbitrary `V(x)`**; the finite identity remains `[T]`, and the explicitly solved harmonic oscillator is covered by Light's independent `[T]` derivation.

### S1.5 and S1.6 -- Corollary 7 and the equality clause

Light Corollary 4.8, equation (4.M5), p. 34, states

`2ag_e <= alpha_0 <= 2(g_e^2 F_e)^(1/3)`,

and its proof says Holder gives `integral t^-1 dmu_e <= g_e^(2/3) F_e^(1/3)`. WPMK Corollary 7 states the same bound for `g_KK` and adds “with equality if and only if all the coupling sits at a single gap value” `[T; N]`.

For the ground row put `(a,b,c)=(-2,-1,1)`. Then `theta=2/3`, so

`S_-1 <= S_-2^(2/3) S_+1^(1/3)`, hence
`alpha_0 = 2S_-1 <= 2(g_KK^2F)^(1/3)`.

For **nonzero finite support**, Holder equality forces `w t^-2` and `w t^1` to be proportional on the support, equivalently `t^(-3)` is constant wherever `w>0`; thus all active gaps coincide. Conversely, at one active gap `S_k=w t^k`, so both sides equal `2w/t`. Two distinct gaps with positive weights give strict inequality. Light's original (4.M5) omits any equality clause; WPMK's extra clause is nevertheless a correct **COROLLARY** of its Prop. 5 once nonzero active support is in force.

The zero case needs a domain repair. Take `H=diag(0,1)` and `D=diag(1,0)`. There is no off-diagonal ground coupling, so every ground-row `S_k=0` and `alpha_0=g=F=0`. The bound holds as `0=0`, and `0<=0` survives in all multiplicative forms, but `log S_k` is undefined and there is no unique *active* single gap. WPMK should say “on nonempty support, `k mapsto log S_k`” and “strictly unless precisely one gap carries nonzero weight”; its present universal log wording and the figure's “only when” wording implicitly use that omitted hypothesis.

Independent output (`gap_ladder_audit.out`):

```text
S_-2=g=0.655555555555556; 2S_-1=alpha=1.53333333333333; S_+1=F=1.55
alpha=1.53333333333333 <= 2(g^2 F)^(1/3)=1.74668086757118
gaps=[2.0], weights=[3.0]: alpha/bound=1, residual=0
gaps=[1.0, 2.0], weights=[1.0, 1.0]: alpha/bound=0.896280949311433
Corollary 7 numerical equality: alpha - 2(g^2F)^(1/3) = 0.0; no active gap; log(S_k) is undefined
1000 cases: Holder violations=0 at tolerance 1+1e-12
rung+1 commutator worst abs/scale error=8.101e-16
```

The shipped `join_checks_01.py` was independently rerun. Relevant fresh output was:

```text
J1 S_{+1} = (1/2)<0|[K,[H,K]]|0>: worst rel err 1.2e-14
J2 alpha0 <= 2(g^2 F)^(1/3) violations: 0 of 2000; one-gap equality worst rel err 4.3e-16
```

These are checks, not replacements for the Holder proof.

### S1.7 -- the confined oscillator (**SAME**, limited formal scope)

Light (4.O3), p. 40, has one dipole-active excitation,

`Delta=hbar Omega`, `w=q^2 hbar/(2m Omega)`, `F=Delta w=q^2 hbar^2/(2m)`,

and concludes `alpha(0)=2(g^2F)^(1/3)`. WPMK invokes exactly that one-gap saturation. Old `oscillator_attains_static_bound` (`LightSpectral.lean:352--358`) verifies the algebraic identity

`(q^2/(m Omega^2))^3 = 8 (q^2/(2m hbar Omega^3))^2 (q^2 hbar^2/(2m))`.

This is the same spectral/algebraic statement. It is not by itself a machine proof of Light Proposition 4.11: `LIMITATIONS.md:23--28` correctly says the Gaussian ground state, Heisenberg response, and the **general** upper bound are not formalized. The missing formal declaration for the merger is essentially `static^3 <= 8 metric^2 budget` (with nonnegative data and an appropriate cube-root formulation), plus its equality condition, not another oscillator identity.

### S1.8 and S1.9 -- two-reading identity and its exact domain

Light (4.M2) and Atlas B131 define
`B=(R(y2)-R(y1))/(y2-y1)` for `0<=y1<y2<a^2`. The identity with old Lean's spectral `secant` is:

`(R(y2)-R(y1))/(y2-y1)`
` = [2tw/(t^2-y2)-2tw/(t^2-y1)]/(y2-y1)`
` = 2tw/((t^2-y1)(t^2-y2))`.

Summing gives exactly `secant`. Hence **SAME** on the strict paper/Atlas domain. Old Lean deliberately defines the right-hand sum for arbitrary real `y1,y2`, then imposes only separate subgap hypotheses in its theorems. At `y1=y2=0` it returns `2M_-3`; the literal Atlas divided difference is `0/0`. That is not a contradiction: it is a larger Lean domain. Reusing B131's *definition* there needs either `y1 != y2` or the declaration that the coincident case is `R'(y1)`, yielding **EXTRA-HYPOTHESIS** for that transport only.

The raw primary Light text gives the logarithmic derivative

`d log beta/dt = 3/t - 2t/(t^2-y1) - 2t/(t^2-y2)`.

My symbolic rerun gave

```text
d log(beta)/dt = -(t^4+t^2*y1+t^2*y2-3*y1*y2)/(t*(t^2-y1)*(t^2-y2))
difference from quoted expression = 0
at t=1,y1=0,y2=.5 derivative = -3.0
```

Under `t>=a`, `0<=yi<a^2`, the denominator is positive and `t^4+(y1+y2)t^2-3y1y2>0`, so the derivative is negative. (The monolithic PDF layout text initially displaced `3/t`; raw PDF and primary HTML confirmed the expression above, so no error is charged to Light.)

Atlas B131's own numerical witness was rerun from its stated `a=1`, `t=(1,1.5,3)`, `w=(.5,.3,.2)`, `y1=0`, `y2=.5`:

```text
B=2.24425770308123, beta=4
B/beta=0.561064425770308 <= g=0.655555555555556
       <= F^(1/4)(B/2)^(3/4)=1.21650800530241
2ag=1.31111111111111 <= alpha=1.53333333333333
       <= 2(g^2F)^(1/3)=1.74668086757118
```

This confirms both the reported `[theorem]` formulas on this example and the Atlas witness's rounded numbers.

### S1.10 -- B131's bare `F=<K>` (**INCOMPARABLE** as written)

B131's main Hölder formulas are correct, but its `eqsub` adds `F = <K> (oscillator budget)` without defining this `K`. Neither primary source defines the budget as the expectation of WPMK's probe. The common primary definition is

`F = integral t dmu = 1/2 <0|[D,[H,D]]|0>`.

A concrete typing witness is `H=diag(0,1)`, `D=sigma_x`. Then `w=|D_10|^2=1`, `Delta=1`, so `F=S_+1=1`, while `<0|D|0>=0`. Because Atlas leaves its `K` undefined, this is best classified as **INCOMPARABLE**, not a formal contradiction between two well-typed theorems. The repair is to replace the shorthand by the integral/double-commutator definition. Under the natural but unintended reading `K=D`, the displayed numerical inconsistency is exactly `1 != 0`.

## Grade and hypothesis reconciliation

| Claim | Light primary/current Lean | WPMK | Atlas | Audit judgment |
|---|---|---|---|---|
| General log-convex ladder | No generic `S_k` in old `LightSpectral`; special finite inequalities are Lean | `[C; T]`, `[L]` explicitly only middle rung | Not needed for B131 | Grades accurately layered, except zero-support log wording needs a domain clause |
| `alpha_0 <= 2(g^2F)^(1/3)` | `[T]` general measure in (4.M5); current repo explicitly lacks general Lean theorem | `[T; N]` | B131 `[theorem]`, numerical witness | No grade conflict; two Holder proofs agree. Do not upgrade it to `[L]` from the oscillator theorem |
| `alpha_0^2 <= 4F M_-3 <= 2FB` | `[T]`; finite pieces are actual Lean declarations | Follows as a different ladder step plus `B>=2M_-3` | B131 `why` | Consistent hypotheses and factors |
| Rung +1 finite identity | Written spectral definition | `[T; C; N]` | B131 budget shorthand needs typing | Finite `[T]/[N]` supported; bare expectation notation is not |
| Continuum canonical TRK value | `[T]` plus explicit domain warning and an oscillator derivation | Broad `[T; C]`, only formal commutator in A.4 | -- | WPMK must import ground-state/domain hypotheses; its general `[T]` currently over-credits a formal calculation |
| Oscillator saturation | Light `[T]`; current Lean checks formulas only | `[T; N]` via single gap | -- | Same result; analytic physics and finite algebra must keep their distinct evidence grades |

The old paper's section 4.9e prefatory statement that it adds “no ... fresh Lean certificates” describes that paper's older proof snapshot. The current repository later adds `LightSpectral`; `PAPER_SCOPE.md` and `LIMITATIONS.md`, not a contrary claim by WPMK, give the accurate present scope.

### Load-bearing guards: counterfactual checks, not conflicts

The rerun script also confirms why the gap and weight hypotheses cannot be dropped:

```text
signed gaps t=[-100,1], w=[1,50]:
  alpha=99.98, 2(g^2F)^(1/3)=-100.000133333289, alpha<=rhs is False
signed weights t=[1,2], w=[1,-3]:
  alpha^2=1, 4FM_-3=-12.5, alpha^2<=rhs is False
```

The first example deletes WPMK's positive ground-gap assumption (and also makes `S_+1=-50`, so its real logarithm fails). The second deletes old Lean's `w>=0` / WPMK's modulus-squared weight. Neither is a counterexample to either correctly stated theorem.

## Scope not checked

No full text of *The Ledger Outlives the Metric*, *Beyond the Event Horizon*, *Universal Projector Geometry*, FOFT, IQGT, or *Non-Normality Is Connection Energy* was used or inferred. B25's Reference row names Gravity Ledger Ed. 6, but that source is absent, so I make no verdict on its Proposition 15. This report is confined to S1, including B131 because it restates Light's optical bounds. I did not audit the remaining seams or the MatterGas census/Gram/peel libraries; those need separate treatment and cannot be certified or rejected by the gap-ladder calculations above.
