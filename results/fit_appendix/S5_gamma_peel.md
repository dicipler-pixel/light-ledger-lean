# Fit report S5: the $\Gamma$/peel coordinate

## Outcome

The **scalar Cayley algebra fits very well and is already present on the old Light side**. The positive-ladder composition law is the same theorem in MTOD, VOTKP, and Atlas. The Ising, helium-gas, and nuclear examples check out numerically within their stated domains. The main defects are at the joins:

1. MTOD's displayed complex-log equivalence omits $z=0$ from its domain. Its `[T]` is too broad until $z\ne0$ is added.
2. VOTKP's real rapidity and MTOD's complex rapidity are different objects; the latter is a new extension, not something proved by Atlas's positive-threshold cards.
3. The optical, atomic, and nuclear applications share a formula, not a derived physical reflection mechanism.
4. Helium's algebra is exact, but its two physical threshold inputs have evaluated/theoretical (`E/T`) provenance, not theorem-grade physical exactness.

No numerical **CONFLICT** was found among the checked statements. The domain defect below is **EXTRA-HYPOTHESIS**, because the corrected statement has a short valid proof after adding $z\ne0$.

## Verdict table

| ID | Precisely typed seam | Verdict | Main locators |
|---|---|---|---|
| S5-A | Light scalar Smith power versus MTOD's $|\Gamma(x+iy)|^2$ | **SAME** | `LightBridges/ScalarOptics.lean:11-23`; MTOD p.5 "The half-turn" |
| S5-B | Positive threshold chart, inverse, and $\oplus$ composition | **SAME** | MTOD Thm.2/p.4 and §4; VOTKP Thm.8.1, Thm.15.1, Cor.15.2; Atlas B97, B98, B102 |
| S5-C | Exact odd-multiple Ising spectrum implies one constant peel step | **COROLLARY** | MTOD §3/p.4 and `s02_ladder.py`; composition theorem above |
| S5-D | Helium threshold coordinate recovered from the fixed-partition ideal Saha model | **COROLLARY** | MTOD §§2.4,4 and `s08`; G8 in `gas/gas_peel_inverse.md`; Atlas B97/B102 for the chart only |
| S5-E | The three unbound nuclear placements lie outside the disk | **SAME** | VOTKP §15.4/Fig.28; MTOD §5/p.5; `VOTKP/Smith.lean:206-212` |
| S5-F | VOTKP real logarithmic rapidity versus MTOD complex principal-Log rapidity | **INCOMPARABLE** | VOTKP §15.4; MTOD p.5 "The half-turn" |
| S5-G | Full chain $|\Gamma|<1\Leftrightarrow\Re z>0\Leftrightarrow|\Im\Log z|<\pi/2$ for every stated $z\ne-1$ | **EXTRA-HYPOTHESIS** | MTOD p.5; required additional assumption $z\ne0$; witness below |
| S5-H | Treating the complex film formula itself as a Poincare-disk isometry | **EXTRA-HYPOTHESIS** | VOTKP Cor.15.3 and following qualification; Atlas B98 closed note; exact counterexample below |
| S5-I | A common physical optical/atomic/nuclear reflection mechanism inferred from the shared chart | **INCOMPARABLE** | Light file scope header; VOTKP §§8.1,15.4; Atlas B97 closed note |

"MTOD" below means `attachments/we-are-going-to-vt2t/matter_then_on_down_v1.pdf`, read through `.scratch/fit/txt/matter_then_on_down_v1.txt`. VOTKP primary text was found inside the shipped archive at:

```text
.scratch/fit/corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/
  archive/preceding_review_reproduction.zip!/
  Matter_Gases_VOTKP_Reproduction_20261103/sources/votkp_v2_9_math.txt
```

Thus the VOTKP quotations below are primary text, not Atlas gloss. The same nested `sources/` directory contains `VOTKP_v2_9_Code_Proofs_Data_20261013.zip`; citations to the original `mass_gaps_smith.py` refer to its internal path `VOTKP_v2_9_Code_Proofs_Data_20261013/work/v10/checks/mass_gaps_smith.py`.

Unless a longer path is shown, `VOTKP/Smith.lean` below means `.scratch/fit/corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/incoming_disk/github/votkp-lean_881386a_source.zip!/votkp-lean-881386a/VOTKP/Smith.lean`; `gas/` and the matter-disk scripts are under `.scratch/fit/corpus/Matter_Gases_VOTKP_Formal_Reproduction_20261103/gas/` and the same VOTKP source ZIP's `matter-disk/scripts/`, respectively.

## S5-A — SAME: the old Light theorem is literally the new modulus identity

Light defines and proves:

```lean
def smithPower (x y : ℝ) : ℝ :=
  ((x - 1)^2 + y^2) / ((x + 1)^2 + y^2)

theorem smith_power_identity (x y : ℝ)
    (hd : (x + 1)^2 + y^2 ≠ 0) :
    1 - smithPower x y = 4*x / ((x + 1)^2 + y^2)
```

It also proves `smith_passive`, namely `smithPower x y ≤ 1` when `0 ≤ x`. These are `LightBridges/ScalarOptics.lean:11-23`.

The dictionary is immediate. Put $z=x+iy$ and $\Gamma=(z-1)/(z+1)$. Then

$$|\Gamma|^2=\frac{(x-1)^2+y^2}{(x+1)^2+y^2}=\texttt{smithPower}(x,y),$$

so, for $z\ne-1$,

$$1-|\Gamma|^2=\frac{4\Re z}{|z+1|^2}.$$

Since $|z+1|^2>0$ on that domain, this gives the complete trichotomy

$$\Re z>0\iff|\Gamma|<1,\qquad
\Re z=0\iff|\Gamma|=1,\qquad
\Re z<0\iff|\Gamma|>1.$$

My independent SymPy check printed:

```text
expanded |z+1|^2 - |z-1|^2 = 4*x
|Gamma(z)|^2 numerator, denominator = y**2 + (x - 1)**2 , y**2 + (x + 1)**2
z=-1 makes D zero; otherwise D is strictly positive
```

This is a real reusable fit: no new physical postulate is needed to share the scalar lemma. The one-dimensional case of `LightBridges/Boundary.lean:67-109` also matches it: `cayleyWith Z W = (Z-1)W` with `(Z+1)W=1`; at $n=1$, $W=(z+1)^{-1}$. The matrix theorem does not itself prove the new logarithmic, threshold, Ising, helium, or nuclear claims.

**Compilation actually run.** `lean LightBridges/ScalarOptics.lean` and `lean LightBridges/Boundary.lean` both returned `exit=0` (linter warnings only); log: `light_lean_rerun.txt`. The header of `ScalarOptics.lean:3-4` still says "STATUS: uncompiled candidate formalization", whereas root `PROVENANCE.md:9` lists the LightBridges files as verified. That is stale status text, not a current mathematical failure; the local run resolves it in favour of compilation.

## S5-B — SAME: positive chart, scale blindness, inverse, and composition

VOTKP Thm.8.1 states

> $\Gamma_k=(z_k-1)/(z_k+1)=\tanh(\tau_k/2)$, $\tau_k=2\operatorname{artanh}\Gamma_k$.

Atlas B97 uses $I,I'$ and $\tau=\ln(I'/I)$. The dictionary is

$$I=I_k,\qquad I'=I_{k+1},\qquad z_k=I'/I,\qquad \tau=\tau_k.$$

With $z=e^\tau>0$,

$$\frac{z-1}{z+1}=\frac{e^{\tau/2}-e^{-\tau/2}}{e^{\tau/2}+e^{-\tau/2}}
=\tanh(\tau/2),\qquad z=\frac{1+\Gamma}{1-\Gamma}.$$

The last equality proves both inversion and scale blindness: $(\lambda I')/(\lambda I)=I'/I$. Positivity gives $-1<\Gamma<1$, so the inverse denominator is nonzero. This also supplies MTOD §4's anchored reconstruction

$$I_q=I_0\prod_{j<q}\frac{1+\Gamma_j}{1-\Gamma_j},$$

which is Atlas B102's reverse-peel equation.

For composition, MTOD Thm.2 and VOTKP Thm.15.1 both use $u\oplus v=(u+v)/(1+uv)$. Let $\tau_j=\ln(I_{j+1}/I_j)$ and $\Gamma_j=\tanh(\tau_j/2)$. The real logarithm telescopes and

$$\tanh\left(\frac{\tau_j+\tau_{j+1}}2\right)
=\frac{\tanh(\tau_j/2)+\tanh(\tau_{j+1}/2)}
{1+\tanh(\tau_j/2)\tanh(\tau_{j+1}/2)}
=\Gamma_j\oplus\Gamma_{j+1}.$$

Iteration gives $\Gamma_{k\to l}=\Gamma_k\oplus\cdots\oplus\Gamma_{l-1}$. Positive thresholds are enough; VOTKP's physical atomic ladders further have $z_k>1$, but that stronger assumption is unnecessary for the algebra. All intermediate $\Gamma$ lie in $(-1,1)$, so $1+uv>0$ in a real two-step composition.

The shipped `VOTKP/Smith.lean` has precisely these hypotheses: `smith_identity (z : ℝ) (hz : 0 < z)` at lines 41-45, and `block_succ (IE) (hpos : ∀ j, 0 < IE j)` at lines 87-103. I compiled the extracted file unchanged: `lean` returned `0`, warnings only.

My fresh computation checked both ordered ladders and the examples used by the cards:

```text
0.25 (+) 0.5 = 0.6666666666666666; rapidity-sum error = -1.110e-16
ladder [1.0, 2.0, 6.0] steps [1/3, 1/2] composite-block error 1.11e-16
ladder [1.0, 3.0, 6.0] steps [1/2, 1/3] composite-block error 1.11e-16
scales 0.125 and 7.25: maximum step change 0.0
```

Full script/output: `verify_s5.py` and `verify_s5_output.txt`.

## S5-C — COROLLARY: one constant Ising step, but only conditionally exact

MTOD §3 takes single-particle entanglement energies $\varepsilon_0,3\varepsilon_0,5\varepsilon_0,\ldots$ and writes $\Gamma_j=\tanh(\varepsilon_j/2)$. If the odd-multiple relation is exact, the previous theorem gives, in one line,

$$\frac{\varepsilon_{j+1}}2=\frac{\varepsilon_j}2+\varepsilon_0
\quad\Longrightarrow\quad
\Gamma_{j+1}=\Gamma_j\oplus\tanh(\varepsilon_0).$$

That proves the exact constant-step statement from the stated spectral assumption. It does not prove the spectral assumption, and Atlas B98 says nothing about the Ising spectrum.

The finite numerical ladders are only approximately odd-multiple. I reran the shipped `s02_ladder.py`, obtaining:

```text
xi=20.5  uniformity dev 0.0221; max Gamma-composition residual 7.99e-06
xi=50.5  uniformity dev 0.0113; max Gamma-composition residual 5.45e-06
xi=125.5 uniformity dev 0.0062; max Gamma-composition residual 3.23e-06
```

These reproduce the printed values. MTOD correctly grades the measured finite-chain statement `[V]` and warns that disk saturation makes the rapidity uniformity error more informative. The exact theorem must not be used to upgrade those three numerical rows to `[T]`; the missing proof would be exact odd multiplicity for that finite chain, not a better floating-point residual.

## S5-D — COROLLARY: helium and the ideal Saha inversion

### Direct threshold coordinate

The archived NIST-derived record contains

```text
He q=0: IE=24.587389011 eV, uncertainty 2.5e-08, grade E, reference L17714
He q=1: IE=54.4177655282 eV, uncertainty 1e-09,  grade T, reference L19200
```

Recomputing rather than quoting $\Gamma_0$ gives

```text
D=I1-I0=29.830376517200 eV
B=I0+I1=79.005154539200 eV
Gamma0=D/B=0.377575066983750
```

This confirms MTOD §4's printed $0.377575066984$ and binding sum $79.0051545392$ eV. Here VOTKP's `E` means an unflagged **evaluated** threshold and `T` means **theoretical**, not MTOD's theorem tag. VOTKP §2 explicitly says evaluated is not a detector-level raw measurement, and neither flag certifies exact physical energies.

The tabulated uncertainties give a linearized sum-of-absolute-sensitivities estimate $4.43791\times10^{-10}$ for $\Gamma_0$ (with no covariance assumed). This is a deterministic envelope only if the tabulated uncertainties are treated as absolute bounds; otherwise it is a conservative linearized uncertainty sum, not a confidence bound. Either way, twelve printed digits are digits of the displayed arithmetic, not twelve independently certified physical digits.

### Fixed ideal Saha read-back

For $q=0,1$, let

$$\frac{n_{q+1}n_e}{n_q}=S_q,\qquad
S_q=2\frac{U_{q+1}}{U_q}\lambda_e^{-3}e^{-\beta I_q},\qquad \beta=(k_BT)^{-1}.$$

For helium's fixed ground-state weights $U=(1,2,1)$ and $D=I_1-I_0$, $B=I_0+I_1$,

$$\frac{n_0n_2}{n_1^2}=\frac{S_2}{S_1}=\frac14e^{-\beta D},
\qquad
\frac{n_0}{n_2n_e^2\lambda_e^6}=\frac1{S_1S_2\lambda_e^6}=\frac14e^{\beta B}.$$

Hence two distinct inverse temperatures recover $D$ and $B$ from the slopes, and $\Gamma_0=D/B$. Charge neutrality is needed to infer $n_e$ from a pure-helium population solve, not for the two ratio identities themselves. This is Theorem G8 in `gas/gas_peel_inverse.md:15-49` and makes the density-independent recovery a short corollary of the fixed Saha model.

I reran MTOD's `s08_gas_carries_the_peel.py`. Both the root solve and independent cubic passed; at every nucleus density $10^{18},10^{20},10^{22},10^{24},10^{26}\,\mathrm{m}^{-3}$ the run recovered the same $D$, $B$, and $\Gamma_0$, with

```text
worst |Gamma0(gas) - Gamma0(VOTKP)| = 2.2e-16 PASS
```

**Scope where the corollary stops.** With temperature-dependent partition functions, the uncorrected finite-difference slopes include partition derivatives. G9's synthetic control gives naive $\Gamma=0.36614943350748$, while applying the known correction restores $0.37757506698375$. The package itself states that this does not validate a real helium excitation spectrum, non-LTE closure, or laboratory inversion. MTOD's `[R]` is therefore appropriate; the mathematical identity can additionally be called `[T]` **inside the fixed model**, with `[V]` for these reruns.

## S5-E — SAME: negative nuclear ratios and the placements outside the disk

VOTKP §15.4 states the negative extension explicitly: $z=S_{\rm next}/S_{\rm first}$, $z\ne-1$; a negative separation energy gives $z<0$ and $|\Gamma|>1$. It also warns that the real logarithmic rapidity is not extended across the pole. MTOD repeats the same coordinate and lists the same cases. The formal statement is exactly `VOTKP/Smith.lean:206-212`:

```lean
theorem negative_ratio_leaves_disk (z : ℝ)
    (hz : z < 0) (h1 : z + 1 ≠ 0) :
    1 < |(z - 1) / (z + 1)|
```

Indeed $|z-1|^2-|z+1|^2=-4z>0$ when $z<0$, and $z+1\ne0$ makes the denominator nonzero.

I did not merely copy MTOD's table. The original `mass_gaps_smith.py`, shipped in the VOTKP v2.9 code archive, pins `pynucastro==3.1.0`. I installed that pinned dependency with `python3 -m pip install --no-deps --target .scratch/pkgs pynucastro==3.1.0`, set `PYTHONPATH` to that local target, and reran the original script. Its output was:

```text
case                                                  S first (keV)  S next (keV)  |Gamma|  half-life (NUBASE)
5He: remove n, then n from 4He                               -734.8       20577.6    1.074  602     ys
5Li: remove p, then p from 4He                              -1966.1       19813.9    1.220  370     ys
8Be: remove alpha (12C ladder: 12C -> 8Be -> 4He)             -91.8        7366.6    1.025  81.9   as
7Li (bound, for contrast): remove n, then n from 6Li         7251.1        5664.4    0.123  stbl
4He (bound): remove n, then p from 3He                      20577.6        5493.5    0.579  stbl
```

Full output: `nuclear_rerun.txt`. Independent arithmetic from the rounded inputs gives $z=-28.0043549265$ and $|\Gamma|=1.074062128329$ for $^5\mathrm{He}$; the paper's simpler example $z=-28$ gives $\Gamma=29/27=1.074074074074$, consistent at the intended precision.

There is one orientation detail a merged library should retain. The $^8\mathrm{Be}$ script uses $z=S_{\rm first}/S_{\rm next}$ because it orders the physical ladder as $^{12}\mathrm C\to{}^8\mathrm{Be}\to2\alpha$, unlike the other rows. Reciprocation sends $\Gamma\mapsto-\Gamma$ but leaves $|\Gamma|$ and the outside/inside verdict unchanged. It does change the signed coordinate; only the modulus is orientation-blind here.

This rerun checks the original script against its pinned NUBASE2020 data dependency. It is not an independent evaluation of NUBASE itself or of a half-life law. VOTKP calls the placement exact but the three-point half-life ordering post-hoc, and MTOD similarly disclaims a literal nuclear Smith reflection.

## S5-F — INCOMPARABLE: real versus complex rapidity

VOTKP §15.4 says, in primary text:

> "The real logarithmic rapidity applies only to positive ratios and is not extended across this pole."

MTOD p.5 instead defines $W=\Log z$ with the principal complex logarithm and uses $\Gamma=\tanh(W/2)$. These definitions agree on $z>0$, but they are not the same object on $z<0$: VOTKP's real $\tau$ is undefined there, while MTOD's $W=\ln|z|+i\pi$ is a new complex choice. Consequently, the "half-turn" is MTOD's extension, not a consequence that Atlas B97/B98 proves from VOTKP.

This is not a contradiction. It is a required type distinction in the merge: `real_log_rapidity` on positive ratios versus `principal_complex_log_rapidity` on a specified complex domain. Calling both simply $\tau=\ln z$ would manufacture a false source/grade inheritance.

## S5-G — EXTRA-HYPOTHESIS: the complex equivalence needs $z\ne0$

MTOD p.5 states verbatim (notation normalized only):

> "For $z\ne-1$, $|z+1|^2-|z-1|^2=4\Re z$, so $|\Gamma|<1\iff\Re z>0\iff|\Im W|<\pi/2$ [T]", with $W=\Log z$.

The first equivalence follows from S5-A. For the second, on $z\ne0$ write $z=re^{i\theta}$ with principal $\theta\in(-\pi,\pi]$ and $W=\ln r+i\theta$. Then $\Re z=r\cos\theta$, whose sign on the principal angular range is positive, zero, or negative exactly when $|\theta|<\pi/2$, $|\theta|=\pi/2$, or $|\theta|>\pi/2$. Thus the corrected domain $z\in\mathbb C\setminus\{0,-1\}$ proves the full chain and also the corresponding rim/outside trichotomy.

The stated domain allows $z=0$, for which $\Log0$ has no finite principal value and $\Gamma=-1$. If one follows NumPy's extended arithmetic through the published numerical test, the mismatch is explicitly visible rather than merely an undefined-expression objection:

```text
4000 Gaussian complex draws, original comparison mismatches: 0
z=0: Log(z)=(-inf+0j); direct Gamma=(-1+0j); tanh(Log(z)/2)=(-1-0j)
z=0: |Gamma|<1, Re(z)>0, |Im Log(z)|<pi/2 = (False, False, True)
z=0 chain agrees in all three entries: False
```

The 4000-draw rerun does reproduce zero mismatches; continuous random draws simply miss this measure-zero domain hole with probability one. The added hypothesis $z\ne0$ is therefore essential. The same repair is needed before calling every rim point a quarter-turn: $z=iy$ with $y\ne0$ has $|\Im W|=\pi/2$, but $z=0$ has $\Gamma=-1$ on the rim and no finite rapidity.

For negative nonzero real $z$, the repaired statement gives $\Im W=\pi$ (using the paper's $(-\pi,\pi]$ convention), so the three nuclear ratios do have the claimed complex half-turn. Representative checked points were $z=-2$: $|\Gamma|=3$, $\Im W/\pi=1$; $z=i$: $|\Gamma|=1$, $\Im W/\pi=1/2$; and $z=1-10^6i$: $|\Gamma|<1$, $\Im W/\pi\approx-1/2$.

## S5-H — EXTRA-HYPOTHESIS: complex $\oplus$ algebra is not itself disk hyperbolicity

VOTKP Cor.15.3 gives the complex film expression $r=(\Gamma+x)/(1+\Gamma x)$ and then explicitly says that this map is **not** a hyperbolic isometry for complex $\Gamma$; the denominator for the isometry contains $\bar\Gamma x$. Atlas B98's closed note says the same. MTOD Thm.2 stays on a positive real ladder, where the Poincare-diameter interpretation is valid.

An exact dropped-hypothesis counterexample makes the distinction concrete. Take $\Gamma=i/2$ and $x=i$, both in the closed unit disk. Then

$$\frac{\Gamma+x}{1+\Gamma x}
=\frac{3i/2}{1-1/2}=3i,$$

which is outside the disk. Replacing $\Gamma$ by $\bar\Gamma$ in the denominator instead gives $(3i/2)/(3/2)=i$, on the rim as required for a disk automorphism. Thus rational composition is **SAME** as in S5-B, but hyperbolic/geodesic interpretation requires the real-diameter hypothesis (or a different, conjugated map). The source documents already carry this caveat; there is no internal conflict to report.

## S5-I — INCOMPARABLE: a shared scalar function does not derive a shared mechanism

The primary texts themselves prevent the strongest possible over-merge:

* VOTKP §8.1: "no atomic interface or reflected wave is derived"; the chart alone constrains no atomic dynamics.
* VOTKP §15.4: a nuclear resonance "is not a literal atomic or nuclear Smith reflection derived from the threshold coordinate"; leakage requires channel couplings and barriers.
* Atlas B97 closed note: a chart point "is not a measured electromagnetic reflection coefficient".
* `LightBridges/ScalarOptics.lean:2-4`: the equations are conditional optical-model equations, not a derivation of material permittivity.

An impedance, an occupation odds ratio $z=(1-\nu)/\nu$, an atomic threshold ratio, and a nuclear separation-energy ratio can all be fed into the same Cayley function. That makes their scalar map comparable and reusable; it does not make the physical denominators, interactions, or responses the same object. A merged report should label "one chart" as a common parametrization, not a unified physical reflection law.

## Grade and hypothesis reconciliation

| Claim | Grades/status found | Fit judgment |
|---|---|---|
| Positive Cayley identity and $\oplus$ law | VOTKP `[Theorem]`; Atlas B97/B98 `[theorem]`; MTOD `[T]`; matching real Lean theorems | Consistent. Positivity is explicit in the Lean statements. |
| Complex modulus half-plane identity | Light machine-checkable algebra; MTOD `[T]` | Consistent for the modulus; the separate principal-Log conjunct has the $z=0$ defect. |
| Ising constant peel step | MTOD `[V]`; no Atlas/VOTKP Ising theorem found | Correct as finite numerics. Exact odd multiples would be an extra input for a theorem. |
| Helium physical $\Gamma_0=0.377575\ldots$ | MTOD §4 attaches `[T]`; source endpoints are `E/T`; gas sentence is `[R]` | `[T]` proves only the rational map. Physical precision inherits evaluated/theoretical inputs; uncertainty/provenance must accompany the digits. |
| Fixed Saha recovery of $\Gamma_0$ | MTOD `[R]`; matter-disk claims `[T] in model,[V]`; G8 analytic theorem | Different labels are reconcilable, but must be written together as model theorem + reproduction + numerical check. No real-gas theorem follows. |
| Nuclear outside placements | VOTKP `[Exact placement; post-hoc ordering]`; MTOD `[T],[V][lit]` | The sign-to-radius algebra and script rerun agree. VOTKP does not grade or state the new complex half-turn. |
| Complex half-turn | MTOD `[T]`; no corresponding VOTKP or Atlas theorem | Currently too broad: add $z\ne0$. After that, the proof above justifies `[T]`. |

The most important grading rule for the merge is therefore to grade the **statement actually proved**, not the union of its algebraic and empirical parts. In particular, the Atlas's `[theorem]` on B97/B98 cannot upgrade source-data accuracy, the finite Ising spectrum, a laboratory Saha gas, or NUBASE phenomenology.

## Integration consequences and limits

1. Reuse Light's `smithPower`/`smith_power_identity` for the scalar modulus and add only a small definition bridge $z=x+iy$, $\Gamma=(z-1)/(z+1)$. Do not duplicate it as a new atom-specific theorem.
2. Reuse the positive-real `VOTKP.Smith` definitions for $I_k,\tau_k,\Gamma_k,\oplus$. Keep their positivity and denominator hypotheses; the file compiles as shipped.
3. Use separate types/wrappers for `real_log_rapidity` ($z>0$), `principal_complex_log_rapidity` ($z\ne0$, with the negative-axis convention stated), real positive threshold ladders, and complex film composition.
4. Preserve oriented $z$ even when a table displays only $|\Gamma|$; otherwise reciprocated cases such as $^8\mathrm{Be}$ lose the sign.
5. Preserve input grades (`E/S/T`, NUBASE) and `[V]` finite-ladder evidence alongside algebraic `[T]`. An exact Lean wrapper around empirical numbers does not make their physical inputs exact.

I checked the Light Lean sources, MTOD, Atlas cards, the full VOTKP v2.9 primary text in the nested archive, its `Smith.lean`, the fixed-gas analytic notes, and the original Ising/helium/nuclear scripts. The companion gravity-paper full texts are absent; I therefore make **no** claim that they independently assert or contradict any $\Gamma$/peel result. I used Atlas Reference rows only as source pointers, not as substitutes for those missing papers.

Artifacts in this directory:

* `fit_S5.md` — this report;
* `verify_s5.py`, `verify_s5_output.txt` — independent symbolic/numerical checks, including the $z=0$ witness;
* `nuclear_rerun.txt` — original mass-gap script rerun with its pinned dependency;
* `light_lean_rerun.txt` — direct current Lean checks of the two old Light files;
* `verification_reruns.txt` — bundled fresh Ising, Saha, nuclear, and Lean outputs.
