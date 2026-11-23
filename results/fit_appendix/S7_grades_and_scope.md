# S7 — Grade, hypothesis, scope and provenance reconciliation

## Outcome

The mathematical cores are mostly portable, but the claims are **not yet safely mergeable at their printed grades**. The strongest repeated formulas—the optical moment dictionary, the neutral idempotent form, the wall chart, source insertion, the pure-projector census, and the Cayley/peel algebra—fit as `SAME` after a short dictionary. The failures are concentrated at the boundaries between object types and evidence types:

* one Atlas prose numerical assertion is false (`CONFLICT`, R4);
* several printed `[T]` statements omit a load-bearing hypothesis: Gaussian independence, orthogonality, branch admissibility, or $z\ne0$ (`EXTRA-HYPOTHESIS`, R10/R11/R14/R16);
* Atlas B126's headline positivity needs positive $K$, although its own proof paragraph supplies that hypothesis and WPMK supplies the oblique counterexample (R6);
* WPMK's general $\alpha_0$ bound is not proved by the old repo's `LightSpectral.lean`; the oscillator equality is only the equality witness (R2);
* the WPMK ledger archive reproduces $0.5124$ (“about half”) but also reproduces the preregistered K2 failure, $0.100686>0.05$. The measured ratio and the proposed memory interpretation must retain different grades (R20–R22).

There are **207** Atlas cards, graded `theorem` 149, `measured` 34, `conjecture` 10, `reading` 8, `derived` 6. **No Reference row names either new primary paper**, *What the Present Must Keep* or *Matter, Then On Down*. Thus an Atlas card is not independent confirmation of the November papers: it points to their earlier sources. See `atlas_source_audit.out`.

## Sources, locators and checks

Abbreviations below:

* **WPMK:** `.scratch/fit/txt/what_the_present_must_keep_v1_1 (1).txt`, primary v1.1 text; page and proposition/equation numbers are the paper's.
* **MTOD:** `.scratch/fit/txt/matter_then_on_down_v1.txt`, primary v1 draft; page and equation/proposition numbers.
* **Atlas:** `.scratch/fit/atlas_bridges.json`; bridge id, grade and Reference row.
* **Audit:** `.scratch/fit/txt/matter_source_reading.txt`.
* **Old Lean:** repo-root `PAPER_SCOPE.md`, `LIMITATIONS.md`, `LightSpectral.lean`, `Rigidity.lean`, `LightBridges/Census.lean`.
* **MatterGas:** `.scratch/fit/corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/lean/`, especially `theorem_manifest.json` and `formalization_status.md`.
* **Numerical checks:** `grade_checks.py`; complete output in `grade_checks.out`.
* **Atlas provenance screen:** `atlas_source_audit.out`.

Grade dictionaries are not interchangeable. WPMK `[T]` means a written proof in Appendix A, `[N]` a computation with script, `[M]` a simulation with preregistered kill lines, `[H]` an interpretation, and `[L]` a **named finite** Lean statement. MTOD `[T]` includes results proved in a cited author paper, `[V]` is controlled numerics, `[R]` a reproduction, `[C]` conjecture, and `[H]` reading. Atlas `theorem` is not, by itself, an `[L]` certificate. MatterGas uses the explicit classification “kernel-checked mathematical statement; not an empirical claim.”

## Verdict register

Each row is one seam and has exactly one verdict. A row about formal certification is deliberately separate from the corresponding mathematical statement.

| id | Compared claim and locators | Grades compared | Verdict | Required qualification / reason |
|---|---|---|---|---|
| R1 | WPMK Cor. 7 and Appendix A.4 vs Atlas B131 optical moment bounds | WPMK `[T;N]`; Atlas `theorem` | **SAME** | $w_n=|K_{n0}|^2$, $t_n=\Delta_n>0$ gives $g=S_{-2}$, $\alpha_0=2S_{-1}$, $F=S_{+1}$. Both use the same Hölder moment step. Use B131's explicit $F=\int t\,d\mu$, not its unexplained shorthand $\langle K\rangle$ as a free-standing new object. |
| R2 | WPMK's general $\alpha_0\le2(g^2F)^{1/3}$ vs old `LightSpectral.lean` | Written `[T;N]` vs actual finite Lean declarations | **INCOMPARABLE** | Old Lean has finite sibling inequalities and the oscillator identity, not this general bound or its full finite-support Hölder form. Do not label Cor. 7 old-repo `[L]`. |
| R3 | WPMK Thm. 13, eq. (8) vs Atlas B124 chart and metric | WPMK `[C;T;N]`; Atlas `theorem` | **SAME** | Same $P,H$, same $g(0,y)$, same older Gravity Ledger source; theorem-number changes are renumbering, not disagreement. |
| R4 | Atlas B124 prose “eigenvalues stay three units apart” vs WPMK Thm. 13's exact separation | Atlas `theorem`; WPMK `[T]` | **CONFLICT** | Exact gap is $3+y/10$, not constantly $3$; at $y=1/5$ it is $3.02$. The chart equations themselves remain correct. |
| R5 | WPMK Thm. 15 eq. (9) vs Atlas B126 source derivative | Both written theorem grades | **SAME** | Same resolvent derivative $\partial_tZ=\operatorname{Tr}(P_\Gamma K^{-1}B)$, including the contour derivation. |
| R6 | Atlas B126 headline/eqsub positivity $q_C(b)\ge0$ vs WPMK Thm. 15's positive-$K$ clause and oblique example | Both theorem grades | **EXTRA-HYPOTHESIS** | Positivity requires $K=K^\dagger>0$ (and the corresponding self-adjoint spectral resolution). The stated oblique $K$ gives $q=-1$. |
| R7 | WPMK Thms. 11–12 vs Atlas B123 neutral form and overlap expansion | WPMK `[T;L;N]`; Atlas `theorem` | **SAME** | Same full rank-$k$ idempotent tangent space, signature $(2k(n-k),2k(n-k))$, and second-order overlap formula. External gravity Lean is unavailable here. |
| R8 | WPMK §4 census identity and Atlas B133 vs `projector_block_coupling` and MatterGas `boundary_projector` | WPMK `[T;L]`; Atlas/MTOD `[T]`; kernel-checked Lean | **SAME** | Dictionary $B=C_{AB}$, $B^\dagger=C_{BA}$, $X_A=BB^\dagger$: for a Hermitian idempotent, $C_A-C_A^2=X_A$. Pure/self-adjoint typing is essential. |
| R9 | Atlas B133's pure identity vs MTOD §2.3 warm covariance | Atlas/MatterGas theorem; MTOD `[V]` | **EXTRA-HYPOTHESIS** | The pure formula needs $C^2=C$. In general use MTOD's $C_A-C_A^2=(C-C^2)_{AA}+X_A$; warmth adds exactly $(C-C^2)_{AA}$. This is correctly distinguished in MTOD. |
| R10 | MTOD eq. (2)'s empty/full probability identity vs Atlas B151 | MTOD `[T]`; Atlas `theorem` | **EXTRA-HYPOTHESIS** | Add a Gaussian free-fermion/product-channel state. One-body $C$ alone does not determine $P(\text{empty})$ and $P(\text{full})$; explicit log-odds witness below. MTOD's `[T]` is too broad as printed. |
| R11 | WPMK Thm. 8 vs MTOD eq. (4), both $\dot\tau^2\le4gS$ | Both `[T]` | **EXTRA-HYPOTHESIS** | WPMK says “orthogonal projectors”; MTOD's displayed sentence only says “projectors.” An oblique idempotent violates the displayed bound. Add $P=P^\dagger$; MTOD's `[T]` is too broad as printed. |
| R12 | WPMK Thm. 8 vs Atlas B109/B180 | WPMK `[T]`; Atlas `theorem` | **INCOMPARABLE** | B109 is QFI of $\rho=P/k$; B180 is four-body shape QFI/kinetic energy. Neither states $\tau,C,S$, nor $4gS$. Shared $g$ is not the offset speed theorem. |
| R13 | MTOD §2.2 $E_B$ substitution vs WPMK eq. (2)'s generator coupling | Both marked `[T]` in surrounding text | **SAME** | MTOD explicitly says “with the correlation matrix in place of the generator.” That supplies the dictionary $H\mapsto C$ with the same kept split. It licenses no equality for unrelated $H,C$; the witness below guards that overreading. |
| R14 | WPMK Prop. 10(c)'s shifted contour ledger vs its Appendix A.6 | `[T]`, plus `[C;N;L]` on named fragments | **EXTRA-HYPOTHESIS** | Require the shifted contour/interior to remain admissible for the transported analytic log branch. Positivity of $\lambda_j+c$ and cluster separation alone do not keep $\Gamma+c$ off the principal log cut. |
| R15 | Atlas B97/B98 and MTOD Prop. 1/Thm. 2: positive-ratio $\Gamma$ and $\oplus$ | Atlas `theorem`; MTOD `[T]` | **SAME** | Put $z=I'/I=I_{k+1}/I_k$. Then $\Gamma=(z-1)/(z+1)=\tanh(\tfrac12\log z)$ and $\tanh(a+b)=\tanh a\oplus\tanh b$. Positive-threshold hypotheses suffice. |
| R16 | MTOD §5 complex principal-Log equivalence | MTOD `[T;V]` | **EXTRA-HYPOTHESIS** | Exclude $z=0$ as well as $z=-1$. On $\mathbb C\setminus\{0,-1\}$, the three assertions are equivalent; at zero, $\log z$ is undefined. Printed `[T]` needs this domain repair. |
| R17 | Atlas B102 and MTOD §4 anchored reconstruction vs MatterGas `gamma_inverse`, `gamma_anchor_reconstruction` | Atlas/MTOD theorem vs kernel-checked Lean | **SAME** | For $a,b>0$, $\gamma(a,b)=(b-a)/(b+a)$ and $a(1+\gamma)/(1-\gamma)=b$. Common-scale invariance needs $c\ne0$; positivity is used for the disk bounds/inverse. |
| R18 | MTOD eq. (1)'s logarithmic boundary census vs Atlas B141 area law | MTOD `[T]` for formula, `[V]` coefficients; Atlas `measured` | **COROLLARY** | Holding $\xi,a,\varepsilon,c$ fixed, MTOD's stated $N\sim|\partial A|(c/\pi^2)\log(\xi/a)\log(1/\varepsilon)$ immediately gives leading $N\propto|\partial A|$. Atlas's measured finite-model statement is weaker evidence, not the same coefficient theorem. |
| R19 | Atlas B104 finite transfer moments vs WPMK Thm. 1 finite future readings | Atlas `theorem`; WPMK `[T;L in dirac-time-lean]` | **SAME** | Dictionary $B=R,D=L,C=\delta,q=\dim V$. Both are Cayley–Hamilton: the first $q$ moments/readings decide all later ones. The external dirac-time Lean claim was not replayable here. |
| R20 | WPMK §7.4 eq. (13), K1/K2/K4/K5 vs shipped `neutrinos/ledger_test` artifacts | WPMK `[M;H]` | **SAME** | Recomputed predictor: instantaneous reading $0.015675170525$, ratio $0.512427935$; K2 fails with worst error $0.100686060460$. Numerical artifact agreement is not independent fresh simulation evidence. |
| R21 | WPMK §7.4 “not in the public repository … cannot replay” vs companion archive README's `neutrinos/ledger_test` raw results | Provenance statements | **INCOMPARABLE** | The PDF describes the older repository behind ref. [5]/the releases it identifies; the currently supplied WPMK companion archive is a different evidence bundle. Its raw JSON now permits postprocessing, so the PDF caveat is stale **for this bundle**, not refuted as a historical release statement. |
| R22 | WPMK abstract/summary “about half … the rest sits in angular moments” vs §7.4's K2 kill result | `[M;H]` | **EXTRA-HYPOTHESIS** | The half ratio is measured arithmetic. Allocating all remaining memory to angular moments requires the author's interpretation/additional model, not a successful linear-ledger predictor: K2 explicitly fails. Keep `[M]` and `[H]` separate. |
| R23 | Atlas B129's general pure-marker law vs old `orthogonal_marker_det` | Atlas `theorem` vs narrow Lean example | **INCOMPARABLE** | `LIMITATIONS.md` says this declaration proves only that the $2\times2$ identity has determinant 1; it does not formalize the general marker reading. A picture and a scalar example are not the same theorem. |

## Primary-text evidence and derivations

### R1–R2: optical bounds, and what Lean actually proves

WPMK Corollary 7, p. 3:

> “$\alpha_0 \leq 2(g_{KK}^2F)^{1/3}$, with equality if and only if all the coupling sits at a single gap value. [T; N …]”

Its Appendix A.4 states the actual step:

> “With $(a,b,c)=(-2,-1,1)$, $\theta=2/3$: $S_{-1}\le S_{-2}^{2/3}S_1^{1/3}$ … with equality iff one $\Delta$ carries all the weight.”

That is the same object as Atlas B131's spectral sums: its Reference row is “Light ed. 7.2 · Proposition 4.5a, Corollaries 4.7–4.8.” For the ground row, set $w_n=|K_{n0}|^2\ge0$ and $t_n=\Delta_n>0$. Then
$$g=\sum_n w_n/t_n^2=S_{-2},\qquad \alpha_0=2\sum_nw_n/t_n=2S_{-1},\qquad F=\sum_nt_nw_n=S_{+1}.$$
The displayed Hölder inequality proves R1 in one line. Atlas B131's own `why` field gives the usable definition $F=\int t\,d\mu$. Its bare parenthetical shorthand $F=\langle K\rangle$ should not be identified with WPMK's perturbation $K$ without WPMK's ground-state double-commutator definition; no such extra identification is used here. For a nontrivial equality discussion one should also state nonempty coupling support; if the support is empty, logarithmic rungs $\log S_k$ are undefined although the numerical inequality $0\le0$ survives.

My independent run of the Atlas example $t=(1,1.5,3)$, $w=(0.5,0.3,0.2)$, $a=1$, $y_1=0$, $y_2=0.5$ produced (`grade_checks.out`, CHECK 1):

```text
g=0.655555555556 F=1.550000000000 alpha=1.533333333333
B/beta=0.561064425770; two-sided metric:
0.561064425770 <= 0.655555555556 <= 1.216508005302
optical ladder ratio alpha/[2(g^2 F)^(1/3)]=0.877855458201
alpha^2/(2FB)=0.337939327568
```

The formal-certification boundary is explicit in `LIMITATIONS.md`:

> “`oscillator_attains_static_bound` proves the identity $\alpha_0^3=8g^2F$ for the oscillator's formulas. The general upper bound $\alpha_0\le2(g^2F)^{1/3}$ named in its docstring is not proved here.”

`PAPER_SCOPE.md` likewise restricts Corollary 4.8 to finite spectra and says the general spectral-measure results are not certified. I direct-compiled `Rigidity.lean` and `LightSpectral.lean` and checked all 27 `LightSpectral` declarations (`LightSpectralCheck.out`): all use only `propext`, `Classical.choice`, `Quot.sound`. This verifies the declarations present, not the missing Corollary 7. There were deprecation/linter warnings in the newer local toolchain, no compile errors and no extra axioms.

### R3–R4: one correct wall chart, one false Atlas gloss

WPMK Theorem 13, p. 6, says:

> “The eigenvalues of $H$ stay separated by $3+y/10$; the circle $|z-2|=0.4$ encloses one of them, giving count $N=1$ and ledger $Z=\log(2+y/10)$ …”

Atlas B124 has the same $P,H$ and $g(0,y)$, REF “Gravity Ledger ed. 6 · Theorem 16, Corollary 16A”, but its prose says:

> “the generator's two eigenvalues stay three units apart.”

These are not both true as stated. Using the primary eigenvalues $2+y/10$ and $5+y/5$:

```text
y=1/5: lambda1=101/50=2.020000,
lambda2=126/25=5.040000, gap=151/50=3.020000
```

This is CHECK 2. The repair is “stay separated, with gap $3+y/10$” (or “stay approximately three units apart”). The mathematical chart/metric comparison R3 is `SAME`; only R4 is a `CONFLICT`.

### R5–R7: source insertion and neutral idempotent geometry

WPMK Theorem 15, p. 7, is properly scoped:

> “For invertible $K$, a contour $\Gamma$ separating a cluster with an analytic logarithm, and a fixed $B$, … including clusters with Jordan blocks. … **If $K=K^\dagger>0$**, then $q(b)=b^\dagger P_\Gamma K^{-1}b=\sum_{\lambda\in\Gamma}\lambda^{-1}\|P_\lambda b\|^2\ge0$ …”

WPMK immediately gives the necessary counterexample for an oblique projector: $K=\begin{pmatrix}2&9\\0&5\end{pmatrix}$, $P_\Gamma=\begin{pmatrix}1&-3\\0&0\end{pmatrix}$, $b=(1,1)$, and $q(b)=-1$. Atlas B126's proof paragraph also says “For positive $K$,” but its headline and `EQSUB` present positivity without that qualifier. My exact multiplication (`CHECK 3`) is
$$P_\Gamma K^{-1}=\begin{pmatrix}1/2&-3/2\\0&0\end{pmatrix},\qquad b^\dagger P_\Gamma K^{-1}b=-1.$$
The derivative formula is therefore R5 `SAME`; headline positivity is R6 `EXTRA-HYPOTHESIS`, not a false derivative theorem.

Atlas B123 and WPMK Theorems 11–12 both reduce a tangent at $P=\operatorname{diag}(I_k,0)$ to $D=\begin{pmatrix}0&X\\Y&0\end{pmatrix}$, with $q(D)=\operatorname{Re}\operatorname{Tr}(XY)$. With $U=(X+Y^\dagger)/2$ and $V=(X-Y^\dagger)/2$, $q=\|U\|_F^2-\|V\|_F^2$, giving the same neutral signature and overlap expansion. This is R7 `SAME`. WPMK attributes its `[L]` tags to `gravity-ledger-lean`; that project is absent, so those external `[L]` claims remain unverified here.

### R8–R13: census, probabilities, speed and “weight between”

#### Pure versus warm covariance

MTOD eq. (3), p. 2, correctly uses
$$C_A-C_A^2=(C-C^2)_{AA}+X_A,\qquad X_A=C_{AB}C_{BA}.$$
Only when $C^2=C$ does this become Atlas B133's $C_A-C_A^2=BB^\dagger$. Old Lean's `LightBridges.projector_block_coupling` assumes exactly an idempotent `fromBlocks C B B.conjTranspose D`; MatterGas separates the general `block_defect_identity` from `boundary_projector` with hypotheses `hC : C.IsHermitian`, `hp : C*C=C`. Those are matching finite statements (R8), and the thermal correction is not optional (R9).

#### Empty/full odds are not determined by $C$ alone

MTOD p. 2, eq. (2), states
$$\tau=\operatorname{Tr}[\log(I-C)-\log C]=\log\det(I-C)-\log\det C
=\log\frac{P(N_A=0)}{P(N_A=|A|)},$$
under only “Let $C$ be the one-body correlation matrix of a region.” Atlas B151 instead explicitly begins “For a Gaussian fermion state” and derives independent mode occupations.

Take two modes and $C=\tfrac14I$. Then $\tau=2\log3=\log9$. An independent Gaussian ensemble has $P(00)/P(11)=(3/4)^2/(1/4)^2=9$. But the correlated ensemble
$$\rho=\tfrac34|00\rangle\langle00|+\tfrac14|11\rangle\langle11|$$
has the same one-body $C$, while its empty/full log-odds is $\log((3/4)/(1/4))=\log3$. CHECK 8 reproduced all three values. Hence R10 is `EXTRA-HYPOTHESIS`; MTOD's unqualified `[T]` must add Gaussian free-fermion independence (or an equivalent factorization assumption).

#### Orthogonality is load-bearing in the speed theorem

WPMK Theorem 8, p. 4, explicitly says “For a differentiable family of orthogonal projectors.” MTOD §2.2, eq. (4), says “for a family of projectors with $C=E^\dagger PE$.” These are not equivalent hypotheses if “projector” includes oblique idempotents. My exact witness is
$$P(c)=\begin{pmatrix}c&10\\c(1-c)/10&1-c\end{pmatrix},\qquad c=1/5,\quad \dot c=1.$$
It satisfies $P^2=P$ and $0<C=c<I$ for the one-coordinate compression. CHECK 10 gives
$$g=\frac{5009}{5000},\quad S=\frac{25}{4},\quad \dot\tau^2=\frac{625}{16}=39.0625,
\quad 4gS=\frac{5009}{200}=25.045.$$
Thus the literal MTOD display fails without $P=P^\dagger$; R11 is `EXTRA-HYPOTHESIS`, not a conflict with WPMK's correctly stated theorem.

Atlas B109 explicitly discusses $\rho=P/k$, an SLD, and $F_Q=4g/k$; B180 discusses shape kinetic energy and $F_Q=8K$. Neither is an offset speed bound. R12 is `INCOMPARABLE`; neither card supplies an independent `theorem` grade for Theorem 8.

#### Generator coupling is not automatically correlation coupling

WPMK eq. (2) defines $B=PH(1-P)$ and $E_B=\|B\|_F^2$. MTOD §2.2 identifies $\operatorname{Tr}X_A$ with this “with the correlation matrix in place of the generator.” That substitution must be declared, not inferred from a shared letter. For $P=H=\operatorname{diag}(1,0)$ but $C=\frac12\begin{pmatrix}1&1\\1&1\end{pmatrix}$, both are orthogonal projectors, while
$$\|PH(1-P)\|_F^2=0,\qquad \operatorname{Tr}(C_{AB}C_{BA})=\frac14.$$
CHECK 9 verifies this boundary case. R13 itself is `SAME`, because MTOD prints the substitution “with the correlation matrix in place of the generator”; under that dictionary its algebraic identity is immediate. If merged prose drops the substitution and asserts equality for arbitrary $H,C$, the claim becomes `EXTRA-HYPOTHESIS` and fails in this witness. Any stronger identification of the *physical* energies remains a reading, not a consequence of purity.

### R14: affine contour shifts need branch admissibility

WPMK Proposition 10(c), p. 5, gives
$$Z_{\Gamma+c}(K+cI)=Z_\Gamma(K)+\sum_j\log(1+c/\lambda_j),\qquad
Z_{\alpha\Gamma}(\alpha K)=Z_\Gamma(K)+k\log\alpha,$$
for positive $K$, positive $\alpha$, $\lambda_j+c>0$, and “the shifted contour still separating the cluster.” Appendix A.6 uses holomorphic functional calculus and $Z_\Gamma(K)=\sum_j\log\lambda_j$.

The eigenvalue deduction is valid only after the shifted contour supports the same analytic functional calculus. Here is a concrete gap. Let $K=\operatorname{diag}(1,10)$ and let the original ellipse be
$$\gamma(t)=1.1+0.9\cos t+0.2i\sin t.$$
Its $x$-range is $[0.2,2.0]$: it encloses $1$, excludes $10$, and stays off the negative axis. Take $c=-0.8$. Then $K+cI=\operatorname{diag}(0.2,9.2)>0$ and $\gamma+c$ still encloses only $0.2$. But its $x$-range is $[-0.6,1.2]$, and at $t=\pi$ it passes through $-0.6\in(-\infty,0]$, the principal logarithm's cut. All the displayed positivity/separation conditions hold, but $Z_{\Gamma+c}$ is not defined with the required analytic principal branch. CHECK 12 records this geometry. Add transported contour-and-branch admissibility; then A.6's two lines prove R14. The printed `[T]` is too broad until that step is added.

### R15–R18: positive peel algebra, complex domain, Lean anchor, area law

Atlas B97 and MTOD Proposition 1 use the same Cayley map. Atlas B98 and MTOD Theorem 2 use the same composition. With $z=I_{k+1}/I_k>0$,
$$\Gamma=\frac{z-1}{z+1}=\tanh(\tfrac12\log z),\qquad
\Gamma_{j\to\ell}=\tanh\!\left(\tfrac12\sum_{k=j}^{\ell-1}\log(I_{k+1}/I_k)\right),$$
so $\Gamma_{j\to\ell}=\Gamma_j\oplus\cdots\oplus\Gamma_{\ell-1}$, where $u\oplus v=(u+v)/(1+uv)$. This is R15 `SAME`; the Atlas caveat that an atomic coordinate is not automatically a measured electromagnetic reflection coefficient should be retained.

MTOD §5 states, for $z\ne-1$ and $W=\operatorname{Log} z$,
$$|\Gamma|<1\iff\Re z>0\iff|\Im W|<\pi/2.$$
The proof needs $z\ne0$ for $W$ to exist. On $\mathbb C\setminus\{0,-1\}$,
$$|z+1|^2-|z-1|^2=4\Re z,$$
and $\Im\operatorname{Log} z=\operatorname{Arg} z\in[-\pi,\pi)$. Cosine is positive exactly when $|\operatorname{Arg} z|<\pi/2$, so the repaired equivalence follows. At $z=0$, $\Gamma=-1$ but $\operatorname{Log} z$ is undefined; the original three-way statement is not even well-formed there. R16 is `EXTRA-HYPOTHESIS`, and MTOD's `[T]` needs the domain correction. Random draws almost surely miss this point, so its `[V]` random check cannot repair the statement.

MatterGas gives the matching positive scalar formalization:

```lean
noncomputable def gamma (a b : ℝ) : ℝ := (b - a) / (b + a)
theorem gamma_anchor_reconstruction (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * ((1 + gamma a b) / (1 - gamma a b)) = b
```

That is exactly Atlas B102/MTOD §4 after $a=I_k,b=I_{k+1}$. R17 is `SAME`, not merely numerical agreement.

For R18, MTOD eq. (1), p. 1, states
$$N=|\partial A|\frac{c}{\pi^2}\log(\xi/a)\log(1/\varepsilon)+\cdots.$$
At fixed model, correlation length and window this immediately yields leading area scaling. Atlas B141 reports finite gapped two-band measurements, not this asymptotic coefficient. Hence the area-law headline is a `COROLLARY` of MTOD's stronger stated formula; the earlier Matter v5 full text is absent, so I am not certifying MTOD's cited `[T]` provenance.

### R19: finite memory is the same Cayley–Hamilton argument

Atlas B104 says the transfer $B(zI-D)^{-1}C$ vanishes identically iff $BD^jC=0$ for $j=0,\ldots,q-1$. WPMK Theorem 1 says $RL^n v=RL^n w$ for all $n$ iff the equalities hold for $n<\dim V$. Put $B=R$, $D=L$, $C=\delta=v-w$, $q=\dim V$. Expanding the resolvent and applying Cayley–Hamilton gives both. This is R19 `SAME`. WPMK's `[L in dirac-time-lean]` is not locally checkable because that library is not shipped.

## Numerical evidence and the neutrino grade boundary (R20–R22)

The preregistration `neutrinos/ledger_test/PREREGISTERED_LEDGER.txt` defines K2 as all nine predicted $G$ values within $0.05$: “Fail on any -> first-principles readout not established.” I independently read the raw `full_results.jsonl`, `ledger_hist.json`, `ledger_burst.json`, and `fast_readout.json`, reimplemented eq. (13), and wrote only into this member directory. The complete output is in `grade_checks.out`.

Key recomputation:

```text
n6_1: G_measured=0.648, G_predicted=0.547313940,
      error=-0.100686060
int W L_inst=0.015675170525
printed instant shift=0.030590000000
ratio=0.512427935
worst |G_pred-G_meas|=0.100686060460; K2=FAIL at 0.05
```

Additional arithmetic checks:

```text
K1: single 1=0.000888888889; single 3=0.000444444444
    sum=0.001333333333; joint=0.001333333333
K4: worst fast/full relative error over seven probes = 13.416% < 20%
K5: GA=0.686416767432, GB=0.678892919522,
    difference=0.007523847911 < 0.03
```

K5 was checked from stored results, not by rerunning the simulation. The external McCormick simulation source and hours-long full threshold searches were not rerun. Thus the archive does support the **postprocessing numbers**: $0.01567517/0.03059=0.51243$, K1/K4/K5 and K2's failure. It does not independently regenerate the underlying physical runs.

This resolves the grading rather than flattening it:

* `[M]` is appropriate for the measured ratio and tabulated runs, subject to the simulation models and stored-run provenance.
* K2 is a failed preregistered test of the linear-ledger predictor, not a passed first-principles derivation of history dependence.
* WPMK §7.4 itself marks the concluding assignment “the other half is carried by light still in transit, in exactly the [angular] moments” as `[M; H]`. The `[H]` component is essential. The abstract/summary's categorical “the rest sits in angular moments” must not be promoted to a measured decomposition (R22).

The PDF also says the three scripts were not in the public repository behind ref. [5] and could not then be replayed. The companion README now explicitly lists `neutrinos/ledger_test/` with “burst runner, ledger, readouts, full searches, raw results.” R21 is `INCOMPARABLE` as a historical repository claim versus a new bundle, but readers of this corpus should use the archive and regard the PDF's replayability warning as outdated for postprocessing.

## Formal-grade audit

### MatterGas: narrow kernel claims replay successfully

`MatterGas/theorem_manifest.json` declares 34 theorems. `formalization_status.md` says exactly which objects are covered and explicitly excludes the general spectral, dynamic, general-$Z$, response, Petermann and empirical claims.

I checked the five positive source SHA-256 hashes against `logs/verification.json`: all matched. I copied the source into this member directory and used direct `lean`, not `lake build`, under local Lean 4.35.0. All four modules and the umbrella module compiled. `MatterGasCheck.lean` then issued `#check` and `#print axioms` for all 34 manifest declarations. Results in `MatterGasCheck.out`:

```text
34/34 declarations elaborate
34/34 axiom lists = [propext, Classical.choice, Quot.sound]
no errors, no sorry, no additional project axioms
```

This supports R8/R17 and the manifest's narrow kernel classification. It does not imply that the 34 declarations prove the MTOD manuscript's empirical gas, nucleus, opened-chain or asymptotic claims. The package's own scope disclaimer is accurate.

### WPMK Memory and old Light: precise fragments, not whole paper certificates

I also direct-compiled the shipped WPMK `Memory.lean` and its two negative controls. All eight positive declarations elaborate and use only the three standard axioms (`NeutrinosCheck.out`); both false controls fail mathematically (`MemoryGapFactor.out`, `MemoryWallNoBox.out`). The eight declarations are:

* `selfadjoint_line_iff`: in the stated box, $y^2=-y\iff y=0$;
* `rank_one_nilpotent`, `nilpotent_null`: named nilpotent/null lemmas;
* `offset_gap_identity`, `offset_gap_nonneg`: the one-mode exact gap and its sign;
* `one_mode_speed`: algebraic rearrangement of a supplied one-mode inequality;
* `ladder_middle_rung`: $S_0^2\le S_{-2}S_2$ for real finite data with $\Delta_i\ne0$;
* `ledger_reads_constant`: the scalar positive-eigenvalue logarithm identity.

This aligns with WPMK Appendix B's careful “part of claim” language. It does not formalize the general matrix Theorem 8, full Proposition 5, contour Proposition 10(c), or the entire wall Theorem 14.

For old Light, direct Lean replay covered 8 `Rigidity`, 27 `LightSpectral`, and 9 `LightBridges/Census` declarations (`RigidityCheck.out`, `LightSpectralCheck.out`, `LightCensusCheck.out`). All had only the same standard axioms. I did **not** claim a fresh all-122 build. `LightBridges/Census.lean` itself says the singular-value spectral mapping remains a written supplement argument. `LIMITATIONS.md` explicitly says the general $\alpha_0$ bound is not proved and `orthogonal_marker_det` is only the identity-matrix determinant (R23). These scope statements match the declarations I inspected.

The following WPMK `[L]` references were **not independently verified**, because their projects are not present as full sources: `dirac-time-lean` (Thms. 1–3 and Prop. 10(a,b)), `gravity-ledger-lean` (Prop. 4 and Thms. 11–12), and `iqgt-grassmannian-lean` (the QGT statement in §3). They should be imported as provenance claims, not as local kernel evidence.

## Reference-row reconciliation

The machine screen in `atlas_source_audit.out` reports:

```text
Light ed. 7.2: 9 cards — B17,B30,B127,B128,B129,B130,B131,B132,B133
Gravity Ledger ed. 6: 12 cards — B1,B25,B31,B78,B85,B90,B92,B123,B124,B125,B126,B184
VOTKP v2.9: 12 cards — B97–B108
Offset v31: 6 cards — B150,B151,B152,B153,B154,B204
Matter v5: 1 card — B141
What the Present Must Keep: NONE
Matter, Then On Down: NONE
```

For the compared cards, the source mapping is coherent:

* B123/B124/B126 point to Gravity Ledger ed. 6, which WPMK restates as Thms. 11–15 with fresh proofs in Appendix A. WPMK's new numbering does not conflict with the Atlas's older Theorem 16/26 references.
* B131/B133 point to Light ed. 7.2. Their written mathematical formulas match WPMK and the finite Lean fragments only after the scope restrictions above.
* B97/B98/B102 point to VOTKP v2.9 and match MTOD's positive threshold/peel algebra. They do not certify the complex extension, nuclear data, or opened-matter experiment.
* B141 points to Matter v5. Its measured finite area-law witness is not the same evidence as MTOD's cited asymptotic coefficient theorem.
* B151 points to Offset v31 and explicitly retains the Gaussian hypothesis that MTOD drops.

These are provenance links, not independent reproductions of the new papers.

## What remains unverified

1. **Absent primary papers.** Full texts of *The Ledger Outlives the Metric* ed. 6, *Beyond the Event Horizon*, *Universal Projector Geometry*, FOFT, IQGT, *Non-Normality Is Connection Energy*, Offset v31, and Matter v5 were not available in this audit. I did not infer their unstated hypotheses or reproduce their contents. Comparisons involving them use WPMK/MTOD's primary restatements and the Atlas card only, and say so above.
2. **Incomplete VOTKP source coverage.** The independent audit itself marks VOTKP as only partially read. I did not establish a complete independent reading from the reproduction package; my VOTKP-related verdicts cover MTOD's primary positive-ratio/peel statements and the corresponding MatterGas declarations, not every assertion in the original VOTKP paper.
3. **External Lean libraries.** `dirac-time-lean`, `gravity-ledger-lean`, and `iqgt-grassmannian-lean` were not replayed because their source libraries are absent.
4. **Full simulation.** The McCormick neutrino simulation was not rerun. Only the shipped raw artifacts and predictor arithmetic were independently recomputed.
5. **Complete old-library build.** Direct checks covered the 44 named old-Light declarations listed above, not a new all-122 verification. The supplied repo scope/run documentation remains the evidence for the rest.
6. **Every Atlas witness.** I screened all Reference rows and audited the repeated claims in the register; I did not rerun all 207 card witnesses. Unlisted cards receive no new fit verdict from this report.

## Bottom line for the merge

Use the shared algebra, but make hypotheses and evidence types part of the interface. In particular, ship R4's gap correction and the repairs R10/R11/R14/R16 before calling the merged claims `[T]`. Keep B126 positivity conditional, do not cite B109/B180 as the offset theorem, and do not cite old Lean for Corollary 7 or the general QGT/census interpretations. Preserve the successful narrow Lean replay as evidence for exactly the named declarations. Finally, present the neutrino result honestly as a reproducible stored-run ratio with a failed K2 linear predictor and an explicitly interpretive `[H]` account of the remaining memory.
