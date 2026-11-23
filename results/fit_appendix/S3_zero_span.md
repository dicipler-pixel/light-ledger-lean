# S3 fit report: Zero/Span, affine transformations, and the contour ledger

## Outcome

Zero/Span is **not one invariance statement** across these documents. The spectral geometry of a Hermitian generator is preserved by a positive affine change **when the selected sector/contour is carried along**. The selected trace-log is not preserved: it changes by the two explicit formulas in WPMK (7). A direct affine change of a covariance is a different operation and does not preserve the fixed-threshold boundary census. A Gibbs covariance does remain fixed, but only after transforming inverse temperature and chemical potential too.

The proposed Atlas citations B24/B61/B83 do not state the Zero/Span theorem. B24 is a second-order full-log-determinant perturbation formula, B61 a Coulomb/Bohr-radius mass scaling law, and B83 an adiabatic frame comparison. The genuinely relevant Atlas statement located during this audit is B78, the Riesz–Dunford functional calculus.

### Verdict table

Each row is a separate sub-seam and has exactly one verdict.

| Sub-seam | Statements compared | Verdict | Decisive reason |
|---|---|---|---|
| S3.1 | MTOD §1 positive-scale spectral geometry vs WPMK Prop. 10(a) | **COROLLARY** | Put $s>0,c=0$ in WPMK. Principal angles and the pure-projector fixed-window census then follow from the unchanged projector. |
| S3.2 | WPMK Prop. 10(a) vs the audit's generator row | **SAME** | Dictionary $H\leftrightarrow H$, $s\leftrightarrow a$, $c\leftrightarrow b$; a selected sector is carried with the transformation, and a numerical Fermi threshold moves to $a\theta+b$. |
| S3.3 | MTOD's unqualified physical “span is free” reading vs fixed-time dynamics in WPMK Prop. 10(b) / the audit's physical-typing paragraph | **EXTRA-HYPOTHESIS** | Static spectral geometry is invariant, but fixed-time dynamics needs the clock rescaling $t\mapsto st$ (and an ignorable phase for $c$). An explicit two-level witness gives survival $1/2$ for $H$ and $0$ for $2H$ at $t=\pi/2$. |
| S3.4 | WPMK Prop. 10(c) vs the holomorphic-contour requirement exemplified by Atlas B78 | **EXTRA-HYPOTHESIS** | The formulas are correct after adding strict positivity and branch-admissibility of the **shifted** contour. Printed positivity of $\lambda_j+c$ and spectral separation alone do not ensure that $\Gamma+c$ avoids the principal-log cut. |
| S3.5 | WPMK generator invariance vs the audit's direct-covariance $C\mapsto aC+bI$ row | **INCOMPARABLE** | $H$ is a generator; $C$ is a positive contraction. For $C$, $B_C\mapsto aB_C$ and $X=B_CB_C^*\mapsto a^2X$, so a fixed-threshold count can change under dilation, although it is invariant under the offset. |
| S3.6 | Transfer of generator Zero/Span to a state/covariance | **EXTRA-HYPOTHESIS** | It works with the audit's Gibbs assumption $C=f_{\beta,\mu}(H)$ **and** $\beta'=\beta/a$, $\mu'=a\mu+b$. Fixed $\beta,\mu$ give a different state; mixed need not mean Gibbs. |
| S3.7 | MTOD §1 “Only ratios are observable” vs WPMK Prop. 10(c)'s directly read contour constant | **CONFLICT** | Literal universal readings cannot both be true. For $K=(2)$, $Z=\log2$ changes by $\log3$ under $K\mapsto3K$ and by $\log(3/2)$ under $K\mapsto K+I$. The conflict vanishes only by explicitly narrowing “observable” to a designated ratio/projective instrument class. |
| S3.8 | WPMK Prop. 10(c) vs Atlas B24 | **INCOMPARABLE** | WPMK studies exact scalar affine transport of a **selected** $Z_\Gamma=\sum_{j\in J}\log\lambda_j$; B24 studies the second derivative of the **full** $\log\det(A+\epsilon E)$ for a general perturbation $E$. Scalar $E=I$ is only a special overlap. |
| S3.9 | MTOD/WPMK Zero/Span vs Atlas B61 | **INCOMPARABLE** | B61's $a_0=\hbar/(\alpha mc)$ relates a Coulomb bound-state length to mass and fixed constants. Its $m$ is not the scalar $s$ or offset $c$ in $sH+cI$, and $a_0$ is neither a projector nor a contour ledger. |
| S3.10 | MTOD/WPMK Zero/Span vs Atlas B83 | **INCOMPARABLE** | B83 compares fixed and instantaneous bases along an adiabatic path. A moving frame is not the algebraic transformation $H\mapsto sH+cI$ with a carried spectral sector. |
| S3.11 | WPMK's scalar `[L]` ledger identity vs the full analytic contour claim / old Light repository | **EXTRA-HYPOTHESIS** | The shipped Lean theorem proves only a real scalar logarithm identity. A full contour certificate additionally needs resolvent integration, holomorphic branches, algebraic multiplicity, change of contour, and Riesz-projector transport. Light expressly excludes analytic contour integrals from Lean coverage. |

## Primary statements and notation

Short names used below refer to these files in the project root:

- **WPMK**: `attachments/we-are-going-to-vt2t/what_the_present_must_keep_v1_1 (1).pdf`, with derived text `.scratch/fit/txt/what_the_present_must_keep_v1_1 (1).txt`.
- **MTOD**: `attachments/we-are-going-to-vt2t/matter_then_on_down_v1.pdf`, with derived text `.scratch/fit/txt/matter_then_on_down_v1.txt`.
- **Audit**: `attachments/we-are-going-to-vt2t/Matter_Source_Reading_and_Zero_Span_Checks.html`, with derived text `.scratch/fit/txt/matter_source_reading.txt`.
- **Atlas**: `attachments/we-are-going-to-vt2t/operator_first_atlas_continuous_v4 (3).html`, read through `.scratch/fit/atlas_bridges.json` / `.md`; bridge ids are the locators.

MTOD §1, printed p. 1, states:

> “difference observables are unchanged by $K\mapsto K+cI$, and spectral projectors, principal angles and the infrared boundary census are unchanged by $K\mapsto cK$ with $c>0$ [T]. Only ratios are observable.”

WPMK §5, Prop. 10(a)–(b), printed p. 5, states:

> “Let $s>0$ and $c\in\mathbb R$. (a) The spectral projectors of $H$, and the tensor $Q$ of Section 3, are unchanged by $H\mapsto sH+cI$. (b) Every expectation value in a single branch is unchanged by $H\mapsto H+cI$; two branches with constants $c_1,c_2$ acquire the relative phase $-(c_1-c_2)t$.”

The Audit, section **“Zero/Span: the decisive correction”**, generator row, states:

> “$H\to aH+bI$, $a>0$ — A selected spectral projector stays fixed when its spectral sector is carried with the transformation. A fixed numerical Fermi threshold must also move. Negative $a$ reverses ordering.”

The Audit's covariance and Gibbs rows state, respectively:

> “$C\to aC+bI$ — $B_C\to aB_C$; $X=B_CB_C^*\to a^2X$. The fixed-threshold count is offset-invariant but generally not dilation-invariant. Stay inside the positive-contraction domain when interpreting $C$ as a covariance.”

> “$C=f_{\beta,\mu}(H)$ — Preserved under $H\to aH+bI$ if $\beta\to\beta/a$ and $\mu\to a\mu+b$. Keeping temperature and chemical potential fixed changes the state. Mixed need not mean Gibbs in the first place.”

WPMK §5, Prop. 10(c), printed p. 5, defines

$$Z_\Gamma(K)=\frac1{2\pi i}\oint_\Gamma \log z\,\operatorname{Tr}(z-K)^{-1}\,dz$$

and, for a selected cluster of $k$ positive eigenvalues $\lambda_j$, gives equation **(7)**:

$$Z_{\Gamma+c}(K+cI)=Z_\Gamma(K)+\sum_j\log(1+c/\lambda_j),\qquad
Z_{\alpha\Gamma}(\alpha K)=Z_\Gamma(K)+k\log\alpha,$$

“while the projector does not move.” The printed conditions are $\alpha>0$, $\lambda_j+c>0$, and “the shifted contour still separating the cluster”; the original contour is kept away from the negative axis. Appendix **A.6**, printed p. 13, proves

$$Z_\Gamma(K)=\sum_j\log\lambda_j$$

by holomorphic functional calculus and then uses the transformed eigenvalues and the same Riesz projector.

Atlas B78 `[theorem]` gives the more general formula

$$f(A)=\frac1{2\pi i}\oint_\Gamma f(z)(zI-A)^{-1}dz,$$

with “$f=1$: the block projector · $f=\log$: the ledger,” and says $f$ must be holomorphic near the spectrum. Its Reference row is “Gravity Ledger Ed. 6 · Gravity Ledger Ed. 6 Theorem 13 · trapezoidal contour quadrature.” WPMK instead cites Gravity Ledger ed. 6 Prop. 30 for Prop. 10(c). The full Gravity paper is absent, so I do not equate its Theorem 13 and Prop. 30; only the Atlas card and WPMK primary text are compared here.

## Derivations and seam-specific evidence

### S3.1–S3.2: generator geometry — COROLLARY and SAME

For a spectral subset $J$, write its Riesz projector as

$$P_J(H)=\frac1{2\pi i}\oint_\Gamma(zI-H)^{-1}dz.$$

Let $H'=sH+cI$, $s>0$, and use $\Gamma'=s\Gamma+c$. The substitution $z=sw+c$ gives

$$dz=s\,dw,\qquad (zI-H')^{-1}=s^{-1}(wI-H)^{-1},$$

so the factors $s$ cancel and $P_J(H')=P_J(H)$, with $J$ understood as the carried eigendata rather than membership in a fixed numerical interval. This is also WPMK A.6's eigenvector/order argument. It gives:

1. **S3.1 COROLLARY:** MTOD's positive-scale projector invariance is WPMK with $c=0$.
2. **S3.2 SAME:** the audit's carried-sector row is the same statement under $s=a,c=b$. For a Fermi threshold $\theta$, choose $\theta'=a\theta+b$:
   $$aH+bI<a\theta+b\iff H<\theta\quad(a>0).$$
3. An orthogonal projector has fixed cross blocks and singular values, hence fixed principal angles. If the global pure-state correlation matrix is that projector, its restriction to a fixed region and every fixed-window eigenvalue census are fixed too. This supplies the few lines from the projector statement to MTOD's pure-projector infrared census. It does **not** establish the direct mixed-covariance statement in S3.5.
4. WPMK's $Q$ is built from those projectors and derivatives, so its invariance follows as well; it is not a claim that every scalar made from $H$ is invariant.

The positivity of $s$ is necessary specifically for a projector selected by spectral order. My rerun with $H=\operatorname{diag}(-1,2)$ returned

```text
low projector(H) = [[1,0],[0,0]]
low projector(-H)= [[0,0],[0,1]]
```

This is consistent with, rather than contrary to, invariance of a sector followed by eigenvalue label.

### S3.3: dynamics needs a clock hypothesis — EXTRA-HYPOTHESIS

For the actual unitary, WPMK A.6's phase calculation extends to

$$U_{s,c}(t)=e^{-i(sH+cI)t}=e^{-ict}U_H(st).$$

Thus a scalar offset does not change a one-branch expectation, while two branches see the relative phase exactly as WPMK states. A positive scale changes the clock rate. The audit's **“Source-derived bridge: the predictive quotient passes Zero/Span”**, “Physical typing” paragraph, says the same thing: “a positive scaling rescales that Liouvillian … its induced dynamics need not have the same clock rate.”

Explicitly, take $H=\operatorname{diag}(0,1)$ and $(|0\rangle+|1\rangle)/\sqrt2$. The initial-state survival probability at time $t$ is $\cos^2(st/2)$. My rerun printed

```text
single-branch survival at t=pi/2:
H 0.5000000000000001   2H 3.749399456654644e-33   H+7I 0.5000000000000001
```

Therefore “span is free” is correct for the declared static spectral geometry, or for dynamics after declaring $t\mapsto st$; it is too strong as unrestricted fixed-time physics.

### S3.4: contour formulas, necessary transport, and missing branch premise — EXTRA-HYPOTHESIS

Under branch-admissibility, residue calculus gives $Z_\Gamma(K)=\sum_{j\in J}\log\lambda_j$, counting algebraic multiplicity. Then

$$Z_{\Gamma+c}(K+cI)=\sum_j\log(\lambda_j+c)
=Z_\Gamma(K)+\sum_j\log(1+c/\lambda_j),$$

because $\lambda_j>0$ and $\lambda_j+c>0$ make all logarithms real and satisfy
$\lambda_j+c=\lambda_j(1+c/\lambda_j)$. Similarly,

$$Z_{\alpha\Gamma}(\alpha K)=\sum_j\log(\alpha\lambda_j)
=Z_\Gamma(K)+k\log\alpha.$$

The same change of variables used for $P_J$ proves that the transported Riesz projector is unchanged. These are exact consequences of B78's $f=\log$ functional calculus once its holomorphic-domain condition is imposed.

My independent quadrature used a non-diagonal positive $K$ with spectrum $\{1,2,6\}$, selected $\{1,2\}$, and contour $|z-1.5|=0.9$. It did not reuse the corpus's scripts or outputs:

```text
Z0 contour = 0.6931471805599458; closed log(2) = 0.6931471805599453
P idempotence error = 1.1220984194005153e-15; Tr P = 2.000000000000001
c=+0.4: formula error=2.220e-16, P change=1.346e-16
c=-0.3: formula error=1.355e-16, P change=1.598e-16
alpha=2.7: formula error=3.109e-15, P change=3.587e-16
```

**The contour transport is load-bearing.** With $K=\operatorname{diag}(1,5)$, original contour $|z-1|=0.4$, and offset $c=2$ or scale $\alpha=3$, the rerun returned

```text
base:                    Z≈0,        P00≈1
shift, transported:      Z=1.098612288668111,  P00≈1
shift, fixed contour:    Z≈0,                  P00≈0
scale, transported:      Z=1.098612288668108,  P00≈1
scale, fixed contour:    Z≈0,                  P00≈0
```

Here $\log3=1.0986122886681098\ldots$. Holding the contour fixed loses the selected eigenvalue; transporting it gives the formula.

**Counterexample when the shifted-branch hypothesis is dropped.** Take $K=\operatorname{diag}(1,10)$, select $\lambda=1$, and let $\Gamma$ be the ellipse

$$z(\theta)=1.1+0.9\cos\theta+0.2i\sin\theta.$$

Its real range is $[0.2,2]$; it is principal-log admissible and encloses $1$, not $10$. Put $c=-0.8$. Then:

- $K+cI=\operatorname{diag}(0.2,9.2)$ is still strictly positive;
- every selected eigenvalue satisfies $\lambda_j+c=0.2>0$;
- $\Gamma+c$ encloses $0.2$, excludes $9.2$, and therefore still separates the same eigendata;
- but its real range is $[-0.6,1.1]$, so it passes through $z=-0.6$ on the principal branch cut and winds around the origin.

The left side of WPMK (7) is consequently not defined by the printed principal-log integral, despite the explicit positivity and separation conditions. The needed repair is: **$\Gamma+c$ (and hence its enclosed integration domain) must remain in the chosen simply connected logarithm domain; the same condition for $\alpha\Gamma$ is automatic for $\alpha>0$.** If WPMK intends “contour ledger” to include continuing admissibility by definition, this premise is implicit; it is not implied by “separating” alone and should be explicit in a merged statement. Also, “positive” must mean strictly positive on the selected cluster, since $\log\lambda_j$ and $1/\lambda_j$ occur.

As printed, the umbrella `[T]` is too high for the unrestricted “every $c$” wording: Appendix A.6 applies functional calculus without writing down this shifted-domain check. Adding that one premise makes the proof complete.

### S3.5: direct covariance is a different transformation — INCOMPARABLE

For a positive contraction in a fixed orthogonal block decomposition,

$$C=\begin{pmatrix}A&B_C\\B_C^*&D\end{pmatrix},\qquad X=B_CB_C^*.$$

Under $C'=aC+bI$, the off-diagonal block is $aB_C$ and $X'=a^2X$. Thus a fixed-threshold count of eigenvalues of $X$ is unchanged for $a=1$ (an offset), but not generally for $a\ne1$. This does not contradict S3.1: the latter transforms a generator and follows its spectral projector; it does not directly replace $C$ by $aC+bI$.

The audit's two witnesses were independently recomputed:

```text
C=[[.5,.35],[.35,.5]]: eig(C)=[.15,.85], X00=.1225,  count X>=.09 = 1
C/2:                   eig=[.075,.425],       X00=.030625,count X>=.09 = 0

C=[[.3,.2],[.2,.3]]:       X00=.04, theta||C||^2=.025, count = 1
C+0.2I=[[.5,.2],[.2,.5]]:  X00=.04, theta||C||^2=.049, count = 0
```

All matrices in these witnesses satisfy $0\le C\le I$. The second pair also verifies the audit's warning that the proposed $\theta\|C\|^2$ normalization is not a joint Zero/Span repair.

For completeness, the audit's replacement shape observable is a two-line corollary of the block calculation. If $\sigma(C)=\lambda_{\max}(C)-\lambda_{\min}(C)>0$ and $a>0$, then $\sigma(aC+bI)=a\sigma(C)$, hence

$$\frac{X(aC+bI)}{\sigma(aC+bI)^2}=\frac{a^2X(C)}{a^2\sigma(C)^2}=\frac{X(C)}{\sigma(C)^2}.$$

My three evaluations all returned $X_{00}/\sigma^2=0.250000000000000$. This is a new shape observable, not the original unnormalised count; zero span leaves $0/0$ unless an extension is declared.

The raw occupation census is yet a third object. With window $[0.1,0.9]$, my explicit diagonal example changed from occupations $[0.2,0.8]$ and count 2 to $[0.35,0.95]$ and count 1 under $C\mapsto C+0.15I$. That does not contradict offset invariance of the cross-Gram count; it shows why “census” must be typed.

### S3.6: Gibbs is the bridge with added hypotheses — EXTRA-HYPOTHESIS

Under the audit's Gibbs assumption, use

$$f_{\beta,\mu}(H)=\left[e^{\beta(H-\mu I)}+I\right]^{-1}.$$

For $H'=aH+bI$, $\beta'=\beta/a$, $\mu'=a\mu+b$,

$$\beta'(H'-\mu'I)=\frac\beta a\bigl(aH+bI-(a\mu+b)I\bigr)=\beta(H-\mu I),$$

so $C'=C$ exactly. Dropping either the Gibbs form or the parameter transformation breaks the bridge. On the audit's noncommuting $2\times2$ example, my independent eigensolver computation printed

```text
covariant-parameter error 2.7755575615628914e-16
fixed-parameter difference 0.17142265272868204
```

Accordingly, generator Zero/Span and covariance Zero/Span can be joined only through a declared state law and transformed parameters, not by identification of $H$ and $C$.

### S3.7: the literal ratio slogan — CONFLICT

The exact pair is:

- MTOD §1, p. 1: **“Only ratios are observable.”**
- WPMK §5 immediately after Prop. 10, p. 5: **“The operator’s own contour ledger reads the constant directly.”**

For one selected mode $K=(2)$, WPMK's definition gives $Z=\log2$. Equation (7), rerun above, gives

$$Z_{3\Gamma}(3K)-Z_\Gamma(K)=\log3,\qquad
Z_{\Gamma+1}(K+I)-Z_\Gamma(K)=\log(3/2).$$

The nonzero numerical values were $1.0986122886681096$ and $0.4054651081081645$. Therefore the contour ledger is an admitted observable which reads more than ratios. This is a genuine conflict only at the literal universal wording; if “observable” is restricted to projective/dimensionless readings, that restriction is an added scope declaration and the mathematical invariance rows above are unaffected. The clean merged wording is: **“Projector geometry is affine-invariant; the contour ledger is affine-covariant by the displayed log shifts; clocks read offsets as differences.”**

## Why the three nominated Atlas cards do not close this seam

### S3.8 B24 — INCOMPARABLE

Atlas B24 `[measured]`, “The gaps cancel in the ledger,” gives

$$c_2=-\tfrac12\operatorname{Tr}(RERE)
=-\tfrac12\sum_{n,m}\frac{|E_{nm}|^2}{(\lambda_n+\eta)(\lambda_m+\eta)},
\qquad R=(H+\eta)^{-1},$$

inside the expansion $\log\det(H+\eta+\epsilon E)=\log\det(H+\eta)+\epsilon\operatorname{Tr}(RE)+\epsilon^2c_2+\cdots$. Its Reference row is “Operator-First Atlas v5 · Atlas v5 L1/L6 · finite differences.”

The formula is correct: at $\epsilon=0$ the second derivative of $\log\det(A+\epsilon E)$ is $-\operatorname{Tr}(A^{-1}EA^{-1}E)$, so $c_2$ is half of it. But it differentiates a full determinant along a general matrix direction $E$, whereas WPMK (7) exactly transports a selected contour along scalar identity directions. There is no change of notation making those statements identical.

An independent exact overlap check used $A=\operatorname{diag}(2,5)$ and $E=[[0,1],[1,0]]$. Then $\log\det(A+\epsilon E)=\log(10-\epsilon^2)$, so $c_2=-0.1$. The script found

```text
B24 c2=-0.1; finite second derivative/2=-0.10000000472132342;
exact logdet=log(10-eps^2) gives c2=-.1
```

Thus B24 is valid as a separate log-det perturbation fact, but is not evidence for or against affine contour covariance. Its `[measured]` versus WPMK's theorem/citation tags is not a grade conflict: they are different claims. B24's own “why” already supplies the elementary analytic derivation, so `[measured]` is conservative rather than an over-grade.

### S3.9 B61 — INCOMPARABLE

Atlas B61 `[theorem]`, “Size and mass cannot scale the same way,” gives $a_0=\hbar/(\alpha mc)$ and its “why” balances $\hbar^2/(ma^2)$ against $\alpha\hbar c/a$. Its Reference row is “Operator-First Atlas v5 · Atlas v5 L0/L6 (CODATA 2018) · arithmetic.” This is a Coulomb-model calibration with fixed physical constants, not a statement that a spectral sector survives $H\mapsto sH+cI$. No notation dictionary identifies $m$ with $s$ or $c$. I therefore make no fit use of its numerical Bohr-radius witnesses.

### S3.10 B83 — INCOMPARABLE

Atlas B83 `[measured]`, “The frame is part of the instrument,” has equation “same trajectory, same data; only the frame changes” and compares propagation in starting and instantaneous bases. Its Reference row is “Operator-First Atlas v5 · Atlas v5 L0/L2 · time-sliced propagation.” A time-dependent change of basis can change coordinates while leaving the represented trajectory fixed; Zero/Span instead changes the operator by scalar addition/multiplication and follows its spectrum. Neither implies the other. None of B24, B61, B83 names MTOD, WPMK, *Matter at a Scale*, or Zero/Span in its Reference row, so these cards should not be cited as three independent confirmations of S3.

## Grade and formal-evidence reconciliation

| Common claim | Grades actually attached | Reconciliation |
|---|---|---|
| Positive affine spectral-projector invariance | MTOD §1 `[T]`; WPMK Prop. 10(a) overall `[T]`, with external “[L] in dirac-time-lean for (a) and (b)”; audit finite checks, no new Lean | Mathematical grades agree at `[T]`. The external Dirac Time Lean project is not in this workspace, so its `[L]` could not be inspected. The shipped WPMK `Memory.lean` does not prove the spectral-projector or $Q$ statement. |
| Selected contour affine formulas | WPMK Prop. 10 overall `[T]`, part-specific “(c) C [4, Prop. 30]”, `[N]`, and `[L] … for the eigenvalue identity”; Atlas B78 `[theorem]` | `[C]` is WPMK's “cited result, restated,” while A.6 also gives a proof and B78 states the general theorem. This is scope/tag layering, not conflicting mathematics. The branch-admissibility repair in S3.4 is required before calling the fully general printed wording proved. |
| Full contour theorem in Lean | WPMK explicitly limits `[L]` to the eigenvalue/log identity; Light has no such claim | No over-grade if WPMK's qualifier is retained. Any merged summary saying “Prop. 10(c) is Lean-certified” without that qualifier would be too high. |
| Direct mixed-covariance dilation | Audit finite checks; explicitly “no new Lean declarations” and not experimental validation | This does not inherit MTOD's `[T]` for generator/pure-projector scaling. The two census objects and grades must remain distinct. |
| B24/B61/B83 | `[measured]`, `[theorem]`, `[measured]`, respectively | There is no same-claim grade mismatch to reconcile because all three are **INCOMPARABLE** with the Zero/Span statements above. |

The shipped declaration at `.scratch/fit/corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/lean/Memory.lean`, lines 89–99, is exactly

```lean
theorem ledger_reads_constant (lam c : ℝ) (hl : 0 < lam) (hlc : 0 < lam + c) :
    Real.log (lam + c) = Real.log lam + Real.log (1 + c / lam)
```

followed by an elementary `Real.log_mul` proof. I ran

```text
lean .scratch/fit/corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/lean/Memory.lean
```

against the configured Lean environment; it exited 0 with only four locations of tactic-linter warnings (lines 34–37). This verifies that declaration as installed, not the omitted analytic statement.

On the old side, `PAPER_SCOPE.md` says: “The general spectral-measure/matrix versions of Theorem 4.9, Corollary 4.10, **analytic contour integrals**, and the physical interpretation are **not** Lean-certified here.” `LIMITATIONS.md` likewise excludes “analytic contour integrals” and “entropy functional calculus,” and `LightBridges/Ledger.lean` says the analytic passage is supplied in the written note, not encoded. Consequently, the two formal libraries cannot share a full contour-ledger theorem merely by translating notation; S3.11 needs a new analytic layer. They can already share the scalar real-log lemma and the elementary algebraic affine transformations.

## Numerical artifact and exact rerun scope

The independent script is `zero_span_checks.py`, and its complete captured output is `zero_span_checks.out.txt`, both beside this report. It uses deterministic NumPy/SciPy code, direct resolvent quadrature with 2048 points per contour, exact block algebra, and fresh eigensolver computations. Its final line is `ALL ASSERTIONS PASSED`; exit status was 0 after correcting an initial quadrature-step bug (the corrected script and output are the only versions relied on here).

I did **not** rerun Atlas B61's CODATA values or B83's adiabatic simulations: those numerical claims were not needed for their object-type verdicts and are not repeated as evidence here. I did rerun every numerical value used to support my own verdicts.

## Unavailable primary sources and limits of this audit

The full texts of *Matter at a Scale* v5, FOFT, *The Ledger Outlives the Metric* ed. 6, *Dirac Time*, and the external `dirac-time-lean` project are not supplied as primary documents in this workspace. I therefore:

- use MTOD and WPMK primary text for their own claims;
- use the independent Audit only for its displayed affine table, proofs, and explicit checks;
- quote Atlas cards as Atlas claims, not as verified quotations from the absent source papers;
- do not assert what Gravity Ledger Theorem 13 or Prop. 30 proves beyond WPMK's citation and Atlas B78's card;
- do not verify the external Dirac Time `[L]` claim;
- do not extrapolate these finite positive-contraction results to the opened non-Hermitian chain or to the asymptotic infrared coefficient in MTOD (1).

## Merge recommendation

Use three non-interchangeable constructors in the programme's notation: **generator affine transport**, **direct covariance affine transformation**, and **contour transport**. Put their admissibility conditions in the statements:

1. $s,a,\alpha>0$ for spectral order and contour orientation/domain; a numerical threshold becomes $s\theta+c$.
2. $0\le C\le I$ and $0\le aC+bI\le I$ for direct covariance transformations; declare whether a census is raw occupations, cross Gram $X$, or a normalised shape observable.
3. $\lambda_j>0$, $\lambda_j+c>0$, no extraneous spectrum inside, and a logarithm branch holomorphic on the transported contour and its interior.
4. For Gibbs transfer, transform $\beta,\mu$; for dynamics, declare the time rescaling.
5. Replace “Only ratios are observable” with the scoped projective/clock/ledger trichotomy above, and do not use B24/B61/B83 as supporting equivalents of Zero/Span.

With those repairs, the generator, clock, and contour claims fit cleanly; without them, the merge silently turns a correct invariant geometry into false covariance invariance and an over-broad observability claim.
