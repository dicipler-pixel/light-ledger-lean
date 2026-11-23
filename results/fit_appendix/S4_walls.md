# S4 fit report: walls, idempotent geometry, readout, and the opened-chain exit

**Scope.** Primary texts used are WPMK = *What the Present Must Keep* v1.1 (`attachments/we-are-going-to-vt2t/what_the_present_must_keep_v1_1 (1).pdf`) and MTOD = *Matter, Then On Down* v1 (`attachments/we-are-going-to-vt2t/matter_then_on_down_v1.pdf`), with the Atlas cards in `atlas_bridges.md` checked against those texts rather than used as substitutes. Page references below refer to the PDFs' printed pages. All scripts and complete outputs cited here are in this directory.

## Bottom line

There are **three distinct loci**, not one wall:

1. WPMK/Atlas B124's smooth **metric-sign wall** $y=0$, where the chart projector is self-adjoint and no generator eigenvalues meet;
2. MTOD's **band-metric/exceptional wall** $|v-w|=u$, where the occupied-band projector becomes singular;
3. MTOD's **finite-block census exit**, observed inside the gapped phase at $\langle K\rangle=2$ for the stated coupling, partition, and filter.

The first two share the *same kind of quadratic form* on their respective regular band projectors, but not the same locus or theorem. The third is a different observable. The Atlas's other “walls” (Gram branching, a failing transport pairing, and a horizon/fold analogy) are separate objects. The core chart algebra is sound. The main repair needed is scope discipline, plus two Atlas wording issues detailed below.

## Verdict index (exactly one verdict per comparison)

| # | Seam | Verdict | Weight and reason |
|---|---|---|---|
| A | WPMK Thm 11–12 vs Atlas B123 | **SAME** | [T]/[theorem]. Same $q$, block tangent, signature, and overlap expansion; dictionary and proof below. |
| B | WPMK eq. (8), Thm 13, Prop 14 vs Atlas B124 geometry | **SAME** | [T]/[theorem], [N]. Identical chart and metric. Exact symbolic residuals are zero. B124's constant-gap sentence is split out as C. |
| C | B124 “stay three units apart” vs WPMK separation $3+y/10$ | **CONFLICT** | Literal wording, not the no-EP conclusion: at $y=0.1$ the gap is $3.01$. |
| D | MTOD round-trip $Q$ vs WPMK $q$ on the regular occupied band | **COROLLARY** | Four lines give $\operatorname{Re}Q=\tfrac12\operatorname{Re}\operatorname{Tr}(dP^2)$. Independently checked to $2.31\times10^{-9}$. |
| E | WPMK/Atlas chart wall vs MTOD signature wall and census exit | **INCOMPARABLE** | Different parameter manifolds and observables. The MTOD signature wall is an EP; the WPMK wall is not; the exit precedes both. |
| F | Atlas B56 generic EP/wall separation applied to the PT-SSH class | **EXTRA-HYPOTHESIS** | Needs absence of a symmetry forcing a real discriminant. PT-SSH has a whole EP curve $v=1-u$, not isolated generic points. |
| G | Atlas B55 vs WPMK chart | **INCOMPARABLE** | Compatible but distinct examples of metric walls without EPs. B55's own formula, roots, and signatures do check. |
| H | Old Light positive-Gram principle → WPMK/Atlas orthogonal closed case | **COROLLARY** | Positivity follows after restriction to orthogonal projectors; the separately compared opened forms are oblique restrictions and need no longer be positive or neutral. |
| I | MTOD analytic $\langle K\rangle=2$ line vs its finite-block exit | **EXTRA-HYPOTHESIS** | The band identity is [T]; the exit also requires coupled chain, whole-cell partition, and filter. The implication itself remains [V]/[C], not [T]. |
| J | Atlas B66 Gram/coplanar wall vs WPMK sign wall | **INCOMPARABLE** | $\det G=(\det X)^2\ge0$ cannot change sign. Its two sides are covering branches, not inertia changes. |
| K | Atlas B86 pairing-divisor wall vs WPMK/MTOD walls | **INCOMPARABLE** | $B=\operatorname{diag}(t/g)$ and its domain of definition are not a projector tangent form. Its displayed divergence inference also needs $t_i/g_i$ bounded below. |
| L | Atlas B179 horizon/fold wall vs WPMK/MTOD sign walls | **INCOMPARABLE** | B179 is explicitly a [reading]. Only the differential normal form matches; its physical interpretation is outside this chart. |
| M | WPMK Thm 15–16 readout vs bare-ledger survival in B124/MTOD exit | **INCOMPARABLE** | Source-response tomography and Petermann/census rotation are different objects. B124 supports only the bare-ledger assertion. |
| N | Any universal “non-Hermitian generator ⇒ oblique projector/sign wall” reading | **EXTRA-HYPOTHESIS** | Requires a non-normal/oblique selected projector and moving tangent. A normal non-Hermitian family can have a constant orthogonal projector. |

## A. Neutral signature and overlap: SAME

WPMK p. 5, Thm 11 states

> “On the full real tangent space of rank-k idempotents in $M_n(\mathbb C)$, $q(D)=\tfrac12\operatorname{Re}\operatorname{Tr}D^2$ is nondegenerate with signature $(2k(n-k),2k(n-k))$.”

Thm 12 states

> “$\operatorname{Re}\operatorname{Tr}(P(0)P(t))=k-\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)t^2+o(t^2)$.”

Atlas **B123 [theorem]** uses the same two displayed equations and $D=[[0,X],[Y,0]]$. The dictionary is literally $P\leftrightarrow P$, $D\leftrightarrow P'(0)$, $q\leftrightarrow q$; no translation is needed.

The proof in WPMK Appendix A.7 is complete. At $P=\operatorname{diag}(I_k,0)$, differentiating $P^2=P$ forces the displayed off-diagonal form and
$$q(D)=\operatorname{Re}\operatorname{Tr}(XY)=\|U\|_F^2-\|V\|_F^2,\qquad U=(X+Y^\dagger)/2,\quad V=(X-Y^\dagger)/2,$$
because the remaining two trace terms are purely imaginary. Each of $U,V$ has $2k(n-k)$ real coordinates. Differentiating twice also gives $\operatorname{Tr}(PD)=0$ and $\operatorname{Tr}(PE)=-\operatorname{Tr}D^2$, $E=P''(0)$, which yields the overlap formula.

**Restriction warning.** Neutrality is on the *full* real tangent space. B123 itself says “a restricted family carries its own inertia.” Thus MTOD's $(+,-)$ and $(-,-)$ two-direction forms do not contradict Thm 11.

## B–C. The explicit chart: SAME geometry; one literal wording CONFLICT

WPMK p. 6, eq. (8) and Atlas **B124 [theorem]** both define
$$P=\frac1{1+zw}\begin{pmatrix}1&w\\z&zw\end{pmatrix},\qquad z=x+iy,\quad w=x+iy^2,\qquad |x|,|y|<1/4.$$
WPMK Thm 13 gives
$$g(0,y)=\frac{\operatorname{diag}(1,-2y)}{(1-y^3)^2}.$$

My `s4_checks.py` used independent complex coordinates $z,w$, not the shipped check. It found symbolically
$$P^2=P,\quad \operatorname{Tr}P=1,\quad(\partial_zP)^2=(\partial_wP)^2=0,\quad \operatorname{Tr}(\partial_zP\partial_wP)=(1+zw)^{-2}.$$
Consequently, for $D=1+zw$,
$$g_{xx}=\operatorname{Re}D^{-2},\qquad g_{xy}=\tfrac12\operatorname{Re}\{i(1+2y)D^{-2}\},\qquad g_{yy}=-2y\operatorname{Re}D^{-2}.$$
At $x=0$, $D=1-y^3$ is real, yielding exactly Thm 13. The same calculation reproduces Appendix A.8's global expression $\det g=-y\mathcal A\mathcal B/\mathcal D^4$ with residual zero.

Key output (`s4_checks.out`):

```text
idempotence_residual: Matrix([[0, 0], [0, 0]])
trace_minus_1: 0
Pz_squared: Matrix([[0, 0], [0, 0]])
Pw_squared: Matrix([[0, 0], [0, 0]])
Tr_Pz_Pw_minus_inverse_D2: 0
G_at_x_0: Matrix([[(y**3 - 1)**(-2), 0], [0, -2*y/(y**3 - 1)**2]])
global_det_factorisation_numerator_residual: 0
finite_difference_metric_error_y_0.1: 2.018e-10
```

For self-adjointness, $P=uv^\top/(v^\top u)$ is self-adjoint iff $v\propto\bar u$; the first components then force $w=\bar z$, equivalently $y^2=-y$. Inside the box this means $y=0$. My multiplied-out residual has the same obstruction:

```text
selfadjoint_polynomial_residual_factorised:
Matrix([[-2*I*x*y*(y + 1),
 -I*y*(y + 1)*(x**2 + I*x*y**2 - I*x*y + y**3 - 1)],
 [-I*y*(y + 1)*(x**2 - I*x*y**2 + I*x*y + y**3 - 1),
  2*I*x*y*(y + 1)]])
```

At $y=0$, $\partial_yP=i\partial_zP$ because $\partial_yw=2iy=0$; it is nonzero and squares to zero. Hence $g_{yy}=0$ while $\tfrac12\|\partial_yP\|_F^2>0$. The printed positivity bounds on $\mathcal A,\mathcal B$ also go through: $\mathcal A>0.96$ and $\mathcal B>1.9$ on the box. So the sign change and chart-specific self-adjoint-locus claim are proved. WPMK p. 10 correctly says the generalization to every analytic chart is untested.

**B124 overlap scope.** Its formula
$$\operatorname{Re}\operatorname{Tr}(P(0,y)P(0,y+h))-1=\frac{h^2(2y+h)}{(1-y^3)(1-(y+h)^3)}$$
also checked exactly, including $25000/7980973$ at $y=-1/10,h=1/4$. But that interval ends at $y+h=0.15$: it **crosses the wall**. It must not be used to claim a small positive-side overlap above the rank cap. For sufficiently small $h$ at $y=-0.1$, the numerator is negative, as Thm 12 requires.

**Literal conflict.** WPMK Thm 13 says the eigenvalues are separated by $3+y/10$. B124 says they “stay three units apart.” My script prints

```text
chart_spectral_separation_y_-0.1: 2.990000000000
chart_spectral_separation_y_0.1: 3.010000000000
```

These sentences cannot both be exact. Replace B124's phrase by “remain separated, by $3+y/10$ (exactly three at $y=0$).” This repair does not affect the contour or no-EP conclusion.

## D. MTOD's round-trip form is a restricted WPMK form: COROLLARY

MTOD p. 5, §6.1 defines (in its source script `matter-disk/scripts/s03c_metric_raw.py`) the direction form
$$Q(V)=\frac{M_{+-}M_{-+}}{(E_+-E_-)^2},\qquad M_{ab}=\langle L_a|V|R_b\rangle,$$
and polarizes $a=Q(dk)$, $c=Q(dv)$, $b=Q((dk+dv)/\sqrt2)-(a+c)/2$.

On a simple occupied rank-one band, perturbation of $P=|R_-\rangle\langle L_-|$ gives, with $\Delta=E_+-E_-$,
$$D_{+-}=-M_{+-}/\Delta,\qquad D_{-+}=-M_{-+}/\Delta.$$
Since the diagonal blocks of $D$ vanish,
$$\operatorname{Tr}D^2=2D_{+-}D_{-+}=2Q(V),\qquad \operatorname{Re}Q(V)=\tfrac12\operatorname{Re}\operatorname{Tr}D^2.$$
Polarization therefore gives exactly the WPMK form restricted to the $(k,v)$ plane. This is the dictionary; no overall sign or scale is missing.

`s4_roundtrip_dictionary.py` independently rebuilt both forms. Output:

```text
v=0.300, u=0.500, k=0.400000: max|q-ReQ|=6.266e-12; det(q)=-0.004907761
v=0.300, u=0.500, k=3.141593: max|q-ReQ|=2.303e-09; det(q)=-1.130280673
v=0.800, u=0.500, k=3.141593: max|q-ReQ|=1.041e-09; det(q)= 1.687182811
v=1.200, u=0.500, k=0.400000: max|q-ReQ|=7.252e-13; det(q)=-0.000155553
```

This is a real merge point. It does **not** identify the Petermann average or finite-block census with $q$.

**Non-Hermitian is not sufficient by itself (N).** Take $H(k)=\operatorname{diag}(e^{ik},2i)$ near $k=0$. It is analytic, normal, and non-Hermitian, but a contour selecting the first eigenvalue has the constant orthogonal projector $P=\operatorname{diag}(1,0)$, so $dP=0$ and there is no sign wall. The extra requirement is an oblique/non-normal selected projector with a nontrivial tangent direction. MTOD subsequently chooses the particular PT-SSH model, so this is a scope guard on its phrase “opening matter means a non-Hermitian generator,” not a conflict with its computed example. `s4_checks.py` prints zero normal commutator and nonzero Hermitian defect for this witness.

## E–F. The walls and exits are different; generic EP codimension needs a scope condition

MTOD p. 5 says its determinant changes sign at $|v-w|=u$ [V]. At $k=\pi$ and fixed $w=1,u$, this is an exceptional locus $E^2=|v+e^{ik}|^2-u^2=0$, and the band formula is singular there. By contrast, WPMK's $P(x,y)$ is smooth and $H$ has separated eigenvalues throughout its chart. The WPMK self-adjoint wall cannot be the MTOD EP wall.

I extracted only the two relevant MTOD scripts into my own directory and actually reran `s03d_metric_rank_checked.py`. It reproduced the paper's numerical evidence:

```text
u=0.0: Lorentzian 0.000  definite 0.000  degenerate 1.000
u=0.5: Lorentzian 0.932  definite 0.068  degenerate 0.000
...
v=0.49 ... det=-1.517e+04
v=0.51 ... det=+1.610e+04
...
v=1.49 ... det=+1.610e+04
v=1.51 ... det=-1.517e+04
```

These values, including the four sign flips, agree with the PDF's printed output; only roundoff-sized off-diagonal entries differ between BLAS/eigensolver runs.

The PT-SSH census outcome is separate again. MTOD Prop 3 analytically gives
$$\langle K\rangle=1+\frac{u^2}{\sqrt{A^2-B^2}}=1+\frac{u^2}{E(0)E(\pi)},\qquad A=v^2+w^2-u^2,\quad B=2vw.$$
My pointwise and quadrature checks had maximum errors $4.44\times10^{-16}$ and $5.56\times10^{-15}$. Solving $\langle K\rangle=2$ afresh gives:

```text
u=0.25: v_exit=0.7474014254276887, v_critical=0.75
u=0.45: v_exit=0.5291502622129179, v_critical=0.55
u=0.50: v_exit=0.46821319246213555, v_critical=0.50
u=0.65: v_exit=0.2357262078920140, v_critical=0.35
```

All predicted exits are strictly before the EP. They are not coordinates of WPMK's $y=0$ line, nor of the MTOD metric signature wall.

**B56's extra hypothesis.** Atlas B56 [theorem] argues that EPs require two real equations and hence generically are isolated from a codimension-one wall. That is valid for unrestricted complex perturbations. In the PT-SSH class $E^2=|v+we^{ik}|^2-u^2$ is **real**, so only one real equation remains. The exceptional set $v=1-u$ at $k=\pi$ is a curve in the $(v,u)$ plane and coincides with the signature wall. Applying B56 to this class requires “no symmetry/constraint making the discriminant real.” This is EXTRA-HYPOTHESIS, not a conflict with B124's deliberately existential “can sit where no eigenvalues meet.”

## G. Atlas B55: different example; its own mathematics checks

B55 [theorem] uses $s=k^2+(m+i\gamma)^2$ and
$$\det g=\frac1{16}\operatorname{Re}(1/s)\,[\operatorname{Re}(1/s)-k^2\operatorname{Re}(1/s^2)].$$
This is not WPMK's $(x,y)$ chart, so the exact comparison is INCOMPARABLE rather than SAME. It is nevertheless compatible independent evidence for the shared existential phenomenon.

The formula follows directly for $P=(I-d\cdot\sigma/\sqrt{s})/2$, $d=(k_x,k_y,m+i\gamma)$. Put $v_i=\partial_i(d/\sqrt{s})$. Using $\tfrac12\operatorname{Re}\operatorname{Tr}(dP_i dP_j)=\tfrac14\operatorname{Re}(v_i\cdot v_j)$, at $(k_x,k_y)=(r,0)$,
$$g_{rr}=\tfrac14\operatorname{Re}(1/s-r^2/s^2),\qquad g_{k_yk_y}=\tfrac14\operatorname{Re}(1/s),\qquad g_{rk_y}=0.$$
Their product is B55's expression. Also $\operatorname{Im}s=2m\gamma=0.7\ne0$, so $s=0$ cannot occur.

`s4_atlas_b55.py` recomputed the roots and inertia from finite differences:

```text
r=0.4: ... eig=[-0.17949978 -0.178517  ]
r=0.85: ... eig=[-0.07538544  0.24316044]
r=1.2: ... eig=[ 0.17438481  0.27048601]
r=2.0: ... eig=[-0.01207733  0.07623286]
closed-form roots: 0.735161861744, 0.936749699760, 1.526874635930
middle root target sqrt(gamma^2-m^2)=0.936749699760; |s| there=0.700000000000
```

The determinant/finite-difference absolute errors were $1.62\times10^{-12},6.35\times10^{-12},7.65\times10^{-12},1.19\times10^{-14}$. Thus B55's [theorem] formula and numerical witnesses are well supported.

## H. Old Light's Gram principle gives the orthogonal closed case, not an opened-wall theorem

The old repo's `LightBridges/Gram.lean` states `gram_posSemidef` for $B^*B$ and `filtered_gram_posSemidef` for $(FB)^*(FB)$ (lines 18–24 and 96–100). Its header explicitly warns these are “NOT assertions about positivity of arbitrary oblique Riesz projectors or indefinite intrinsic pairings.” I ran `lean LightBridges/Gram.lean`; it exited 0 with linter warnings only (`old_light_gram_check.out`).

For orthogonal $P$ and Hermitian tangent $D$, $q(D)=\tfrac12\operatorname{Tr}D^2=\tfrac12\|D\|_F^2\ge0$, a two-line instance of the same Gram positivity. This explains MTOD's closed degenerate plane and the Atlas's closed notes. It does not prove B123's neutral signature on all idempotents, B124's chart, or any MTOD opened statement. Conversely, an oblique counterexample does not falsify the Light lemmas.

`PAPER_SCOPE.md` also says analytic contour integrals are not Lean-certified in this repo. Therefore B124/WPMK's ledger regularity cannot be assigned an old-repo [L] grade. The WPMK package's `Memory.lean` only formalizes $y^2=-y\iff y=0$ in the box, the rank-one nilpotent square, and nilpotent nullity for this seam. It elaborated here with exit 0 (`wpmk_memory_lean_check.out`). The no-box false control failed for the intended reason once its module was built locally (`wpmk_memory_wall_no_box_check.out`); independently, $y=-1$ satisfies $y^2=-y$ but $y\ne0$.

## I. Which part of MTOD's “exit line” is actually a theorem: EXTRA-HYPOTHESIS

MTOD p. 6 labels Prop 3 “the exit line ... [T],” but its proof establishes the band formulas and the equivalence
$$\langle K\rangle=2\iff E(0)E(\pi)=u^2,$$
not convergence of finite-block eigenvalues to a disk boundary at that line. The same page then gives the missing hypotheses and says “why it does is open [C]”:

1. a mass term in the second model kills the $\langle K\rangle=2$ exit rule;
2. the massive exit changes with endpoint filter;
3. $w=0,v^2=2u^2$ gives band average exactly 2 while no block level leaves $\{0,1\}$.

Therefore the band-average identity is correctly [T], the measured coupled-chain coincidence is [V], and the mechanism is [C]. The summary table on MTOD p. 7 does separate these grades. The proposition title/abstract shorthand should not be promoted to a universal theorem in the merged programme. Required assumptions are exactly the coupled PT-SSH chain, whole-cell blocks, stated endpoint filter, and the appropriate ring/block/limit protocol.

## J–L. Other Atlas “walls” are different objects

### B66: INCOMPARABLE

For square $X$, $G=X^\top X$ gives immediately $\det G=(\det X)^2\ge0$. If $g_{11}+g_{22}=1$,
$$\left(\frac{g_{11}-g_{22}}2\right)^2+g_{12}^2+\det G=\frac{(g_{11}+g_{22})^2}{4}=\frac14.$$
This proves the algebraic sphere identity on B66. Unlike WPMK's $\det g$, which changes sign, $\det G$ cannot. The sign of $\det X$ labels cover branches. “Coplanar wall” is not “indefinite projector-form wall.”

### B86: INCOMPARABLE plus a missing hypothesis

The displayed reciprocity identity is elementary: for $B=\operatorname{diag}(t_i/g_i)$, $Bg=t$, so $B(gt^\top)=t t^\top=(gt^\top)^\top B$, while $BD^t=D^tB$. Thus $M^\top B=BM$ for $M=2(D^t-gt^\top)$, on $g_i\ne0$. This is a transport-pairing domain wall, not WPMK's metric-sign wall.

But the Atlas sentence that $\|B\|$ diverges “exactly where” a $g_i$ vanishes needs an additional lower bound on the relevant $|t_i/g_i|$. Take $g=t=(\varepsilon,1)$ and $0<\varepsilon<1$. Then $B=I$, $\|B\|=1$ as $\varepsilon\to0$, and
$$M=2\begin{pmatrix}\varepsilon-\varepsilon^2&-\varepsilon\\-\varepsilon&0\end{pmatrix}=M^\top,$$
so $M^\top B=BM$ throughout. The [theorem] grade is too high **for the general divergence wording displayed on the card**; name the missing nondegeneracy hypothesis or restrict the claim to a source theorem that proves it. The absent Ladder/Three-Body full text might supply such a hypothesis, but that cannot be verified here.

### B179: INCOMPARABLE

With $X=\lambda^2$, the local algebra is correct:
$$\frac{dX^2}{4c^2X}=\frac{d\lambda^2}{c^2}.$$
The dictionary $X=N,c=\kappa$ versus $X=w_3,c=1$ is only the shared normal form B179 claims. It says “nothing on our side goes null” and carries **[reading]**, not [theorem]. The Schwarzschild and four-body physical identifications are not consequences of WPMK's projector chart or MTOD's census.

## M. Source insertion/readout: supported numerically, but not the same as bare-ledger survival

WPMK p. 7, Thm 15 gives $dZ_\Gamma(K+tB)/dt|_0=\operatorname{Tr}(P_\Gamma K^{-1}B)$ and complex polarization. Prop 16 distinguishes full complex readout from $\operatorname{Re}q$, which sees only $\tfrac12(PK^{-1}+K^{-1}P^\dagger)$. MTOD's Petermann average and census rotation do not measure this object, and B124 says only that the count and trace-log stay regular. The comparison is INCOMPARABLE.

For completeness, the Thm 15 differentiation step is sound: with $R_t=(z-K-tB)^{-1}$,
$$\partial_t R_t=R_tBR_t,\qquad \partial_t Z=\frac1{2\pi i}\oint\log z\,\operatorname{Tr}(R_tBR_t)\,dz.$$
Integrating by parts on the closed contour replaces this by $(2\pi i)^{-1}\oint z^{-1}\operatorname{Tr}(BR_t)\,dz$, whose value at $t=0$ is $\operatorname{Tr}(BP_\Gamma K^{-1})$. Cyclic trace gives the stated order $P_\Gamma K^{-1}B$. Also, for $A=P_\Gamma K^{-1}$ and $q(b)=b^\dagger Ab$,
$$\operatorname{Re}q(b)=b^\dagger\frac{A+A^\dagger}{2}b,$$
which is exactly why real-only tomography loses the non-Hermitian part.

I reran `checks/source_wall/source_wall_01.py` from the WPMK package. Selected fresh output (`source_wall_rerun.out`):

```text
S1 full readout: |P_rec-P| 9.4e-10, |g_rec-g| 7.7e-06,
  reconstructed wall at y=-3.76e-07 -> NOTICES
S2 real-only readout: Re q = Herm(A) to 0.0e+00;
  min eig of g_R over grid 9.280e-02 -> BLIND
S3 min eig Herm(A): grid min -1.100e-02 ... zero at 41 grid points
S4 |P-P^dag| on y=0 max 0.0e+00; off y=0 min 9.989e-03
S5 dZ/dy 0.050000 (exact 0.05); d2Z -0.002500 (exact -0.0025)
OPPOSITE orthogonal family: min eig g 1.967e-01 ... real-only = full to 1.6e-11
```

These support Prop 16's conclusions and reported rounding. The shipped JSON has $1.3125\times10^{-11}$ for the last orthogonal-control discrepancy, versus $1.6030\times10^{-11}$ on this rerun. That small finite-difference/contour-noise discrepancy should be reported as a numerical reproducibility range, not as $1.3\times10^{-11}$ with false determinism.

## Grade and hypothesis reconciliation

| Claim | Grades found | Fit assessment |
|---|---|---|
| Neutral full idempotent tangent / overlap expansion | WPMK Thm 11–12 [T; L elsewhere; N]; B123 [theorem] | Grades agree. The cited `gravity-ledger-lean` is not the old repo and was not locally available for audit. |
| Explicit chart / self-adjoint line / nilpotent direction | WPMK Thm 13 [C cited; T A.8; N], Prop 14 [T; L for only stated finite steps; N]; B124 [theorem] | Core grades agree. Do not turn the chart-specific locus into a universal analytic-chart theorem. |
| Full vs real-only wall readout | WPMK Prop 16 [N], generic interpretation [H] | Numeric conclusions reran successfully. No corresponding [T] in MTOD/Atlas target cards. No upgrade warranted. |
| MTOD signature map | MTOD §6.1 [V] | Rerun gives 0.932 Lorentzian and the stated sign flips, with values matching the PDF. “Exactly” remains numerical, not a proved classification theorem. |
| MTOD $\langle K\rangle$ formula | Prop 3 [T] | Algebra and quadrature pass. |
| Actual finite-block census exit | MTOD [V]; reason [C] | Correctly downgraded in the limitations and summary. Keep coupling, partition, filter, and order-of-limits hypotheses attached. |
| B55 determinant and no-EP wall | Atlas [theorem] | Closed form derived above; roots/signatures rerun. Source “Atlas v5” was not separately available. |
| B86 norm divergence | Atlas [theorem] | Displayed inference omits a nondegeneracy hypothesis, as the $g=t$ witness shows. Do not import the wording without it. |
| B179 horizon analogy | Atlas [reading] | Properly low grade; do not promote because the fold algebra is exact. |

## What could not be checked honestly

The full texts of *The Ledger Outlives the Metric* ed. 6, Ladder v4, Three-Body v3, Black Hole v8.4, and the other gravity-side manuscripts named in the Reference rows are not in the workspace. Consequently I did **not** verify their theorem numbering, whether B86's missing nondegeneracy is supplied elsewhere, or their physical spacetime/shape claims. In particular, WPMK's complete Appendix A proof—not an invented reading of the absent Gravity Ledger paper—is the basis for verdicts A–C. The old Light paper itself is represented here by its Lean repository/scope documents, so section 4.9b source-readout provenance was not independently checked from full Light text either.

## Reproduction inventory

- `s4_checks.py`, `s4_checks.out`, `s4_results.json`: chart, determinant, self-adjointness, overlap, SSH Petermann/exit roots, counterexamples.
- `s4_roundtrip_dictionary.py`, `s4_roundtrip_dictionary.out`: MTOD $Q$ versus WPMK $q$.
- `s4_atlas_b55.py`, `s4_atlas_b55.out`: B55 roots, signatures, determinant checks.
- `mtod_metric_rerun.out`: fresh run of MTOD's two signature scripts; scripts are under `mtod_metric/`.
- `source_wall_rerun.out`, `source_wall_01.json`: fresh WPMK source-readout run.
- `wpmk_memory_lean_check.out`, `wpmk_memory_wall_no_box_check.out`: positive and negative Lean checks.
- `old_light_gram_check.out`: old Light Gram module elaboration.

No `lake build` was run. Direct `lean <file>` checks only establish elaboration in this environment, not the external CI/provenance claims or a fresh axiom audit.
