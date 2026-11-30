---
title: "VOTKP: The Vector of Traits Kept under Peeling"
subtitle: "Elemental Peeling of Atoms and Knots — Topology, Field Loading, Geometry, and What Survives Controlled Removal"
author: "Jeromie Beasley"
date: "Version 2.1 — 8 October 2026 — Claude's version, written from Jeromie Beasley's research programme"
---

# Abstract

Atoms and knots are usually summarized by a single number: atomic number or first ionization energy for an atom, crossing number or a complexity score for a knot. Each carries structure that such a number discards. This paper treats both as layered records and asks one question of both: **when a layer is peeled away, which records change and which survive?**

Six results organize the answer.

**1. Records are vectors.** We call such a record a VOTKP, a *vector of traits kept under peeling*. A knot's topology, field loading and geometry vary independently:

- the torus knot $T(3,4)$ carries Hopf charges $7,10,11,13,15$ under five rational-map numerators with the same denominator knot;
- 354 pairs of distinct prime knots through twelve crossings are identical on HOMFLY, Alexander and Jones, and hyperbolic volume separates 253 of them.

An atom's ionization record splits the same way. The **shape** of the peel, $\ln(IE_{k+1}/IE_k)$, recovers periodic group with held-out accuracy 0.95. The **level**, $\ln IE_1$, carries the response: polarizability $\alpha\propto IE_1^{-3.04}$ ($R^2=0.91$), together with radius and hardness.

**2. Peel shape is a reflection coordinate.** Read the ratio $z_k=IE_{k+1}/IE_k$ as an impedance, and the peel coordinate is exactly the Smith-chart log-impedance, with reflection

$$\Gamma_k=\tanh\!\big(\tfrac12\ln(IE_{k+1}/IE_k)\big).$$

This is an exact change of coordinates, not a mechanism: the ionization onion becomes a reflection atlas whose content is the tabulated ratios. On the same disk, a metal film's thinning peel is governed by its surface reflection $\Gamma=(1-N)/(1+N)$:

- a film reflects more than its bulk exactly when its back-surface echo $x=r_{12}e^{4\pi iNd/\lambda}$ lies outside one circle through the origin, fixed by $\Gamma$ alone;
- the first-order echo $2\,\mathrm{Re}[\bar\Gamma(1-\Gamma^2)x]$ is the tangent line of that circle at the thick-film point; on tabulated optical constants it gives the same rise-before-fall label as the exact thin-film formula in 171 of 171 metal, wavelength and substrate cases;
- across those cases a single Smith radius near $|\Gamma|\approx0.92$, chosen after the run, separates the two regimes in the 5–200 nm window: 99.4% in sample (170 of 171; the cases hold 57 distinct front surfaces), and 96–98% when each metal's threshold is set without that metal; the threshold frozen from calibration, 0.856, scores 87%;
- computed with each of the 15 experiment-based gold optical-constant datasets available, the film rises before it falls at 450 nm and never at 650 nm (two show rises below $10^{-3}$ at 550 nm); these are computed curves, not measured thickness series, and gold samples differ in bulk reflectance by more than the rise itself; computing real films of 4–117 nm with their own measured constants moves the model's reflectance by a median 0.010–0.014, and both registered expectations of that test failed;
- at the thin end of the peel a film is a shunt admittance on its substrate, $y=-i(2\pi d/\lambda)(N^2-n_0^2)$ to first order in thickness with the reflection referred to the substrate face: the familiar thin-sheet formula, with the film's conductance counted against the ambient it replaces. The last nanometres are one step on the same chart, and predicting a film from its atoms therefore needs its optical sheet response, which a level spectrum does not fix.

The same gold separates two spectra that the CIE observer matches exactly ($\Delta E^*_{ab}=8.6$ after reflection, computed from tabulated constants). On a common flat baseline, a pair chosen from the top singular vector of $CMP$ separates 3.5 times as far as the four-band difference.

**3. Failures resolve on ladders.**

- On knots, 21 pairs whose ordinary and 3-coloured Jones polynomials are identical, certified coefficient by coefficient (7 of them after mirroring one knot), are all separated by the 4-coloured one.
- On atoms, the period-6 elements a short peel window misclassifies are exactly those whose outer shell lies beyond the window. Ten peel steps classify all 18 on NIST's compiled values, most of which are theoretical or semi-empirical for these ions; with independent Gaussian errors of the stated size the median is 17 of 18, and a median of 18 of 18 when each element's errors are taken as shared (post-hoc).
- HOMFLY first separates knots that Alexander and Jones cannot at 13 crossings: 19 pairs there, none through 12.
- Khovanov homology, which carries maps along cobordisms, and knot Floer homology separate a HOMFLY-blind pair only when signature differs or a knot is thick. Of 2,525 thin, same-signature blind pairs through 13 crossings, they separate none. The full Levine–Tristram signature function separates exactly one, $13a_{3542}$ against the mirror of $13a_{4018}$, certified in exact arithmetic; inside that window the two knots' SU(2) representations also turn their longitudes at different rates (numerically; not interval-certified).

**4. One addition law, and what changes with the particles.**

- Peel steps compose by Einstein's velocity-addition law, $\Gamma_{k\to l}=\Gamma_k\oplus\cdots\oplus\Gamma_{l-1}$, so the peel coordinate is a hyperbolic length on the Smith disk. The thin film obeys the same law. At zero phase a stack telescopes exactly as the ladder does, and only the phase accumulated between its surfaces makes the inner layers and their order visible.
- Replacing the particles moves the coordinate only through charges, mass ratios and statistics (H⁻, D⁻, Ps⁻).

The last peel step of every element is derived: the helium-like ion costs $Z^2-\tfrac54 Z$ Rydberg to first order, the 5/8 being the Coulomb repulsion of the two 1s electrons, and with the three correlation coefficients of the $1/Z$ expansion the step is reproduced to 1 meV at helium with no fitted number; the remainder grows as $Z^{4.3}$ and is relativity. Both ends of the peel coordinate are now closed forms, the thin end of the film as a shunt admittance and the last rung of the atom as $5/(8Z)$.

The middle of the peel has a proved law. The energy to remove $m$ electrons from a neutral atom tends to $a_{\rm TF}m^{7/3}$, with $a_{\rm TF}=1.2875$ eV, as $m$ and $Z/m$ both grow [Cited: OpenAI 2026; machine-checked in Lean, not yet refereed]. In the peel coordinate its limiting step is $\Gamma_k=\tanh\big(\tfrac23\ln\tfrac{k+1}{k}\big)\approx2/(3k)$.

- Tabulated ladders sit 2.7–2.9 times above the bare limit at $m=4$–20. The finite-$Z$ Thomas–Fermi ion, whose limit the theorem certifies, carries the cost of the middle of every ladder from $Z=30$ to 86 to a median 21% at $m=20$, with no fitted number.
- That envelope carries none of the family: with it removed the peel shape still classifies 0.951 of the groups, and alone it classifies none (registered).
- Steps inside a shell sit on the limiting step to a median 4–9% for $Z=50$–86 (post-hoc) and 5% for $Z=87$–103 (registered), on NIST's mostly theoretical middle stages.
- Four pre-registered extensions asked for more, and each failed its kill condition:
  - nuclear peel shape beyond valence counting;
  - tabulated transition strengths beyond the level;
  - the relativistic echo weight as a separator;
  - tight-knot lengths as the pure-gauge glueball spectrum, an extension of the published fit: against the 1999 lattice it fails with the published curvature-corrected lengths (3.1σ) and passes with uncorrected ones (2.4σ); against the 2020 continuum spectrum, on a transcription of its table, both registered arms fail with both length sets (median misses 9–10% in the $J^{++}$ sector and 24–26% on the $0^{++}$ tower, against a 5% kill). The masses spread faster than the lengths; of five one-parameter changes fitted on the first ratio and compared after the run, none comes within 5% of both later $J^{++}$ ratios, though a per-loop correction of flux-tube form comes within 0.6–1.5% of the next (post-hoc).

- On the same chart the nuclear mass-5 and mass-8 gaps are the peels that leave the disk: a negative separation energy gives $|\Gamma|>1$, and $^5$He, $^5$Li and $^8$Be sit at 1.074, 1.220 and 1.025, which restates their negative separation energies.
- SU(2) loop states of lattice gauge theory map into hydrogen's state space but do not carry its energies, and on one SU(3) plaquette the magnetic term mixes loop states: a loop label is not a particle label.

**5. Refraction is not reflection.** An independent orbital-subspace (Snell) geometry does not reproduce the classification failures or the deep-ion shell hierarchy. The two geometric layers share a global trend but not their step-by-step structure.

**6. Rows and columns.**

- Each peel step splits exactly into a screening part and a shell part. At a shell wall the shell part depends on the principal quantum number alone, $\Gamma^{\rm sh}=(2n-1)/(n^2+(n-1)^2)$: $\tfrac35,\tfrac5{13},\tfrac7{25},\ldots$. The shell part alone explains most of the step: $R^2=0.70$ to $Z=86$, and 0.59 for $Z=87$–110 in NIST's mostly theoretical values (as a ratio of variances, the measure registered for $Z=87$–110: 0.75, exploratory, and 0.85). The screening step is not one quantum.

The screening part of a wall is fixed by what lies under it. At the first valence wall of every main-group element in rows 2–6 the screening residue falls monotonically from the alkali metal to the noble gas (rank correlation $-1$ in all five rows), and the jump in $Z_{\rm eff}$ comes in two kinds: onto a closed p core it is of order 1–3 and grows down the table, onto a filled d shell it is below 1 and shrinks along the row, with the same shell part either way. At the 4f shell of row 6 the jump is negative on NIST's theoretical stages: a filled f shell in a highly charged ion is not a wall of either kind.
- Down a column, a line in $\ln IE$ against period predicts the measured period-6 stages to a median 7.5%. It misses Ir, Au, Os and Hg by 18–21% and francium and radium by 0.55 and 0.99 eV, and it falls 1.6–2.1 eV below relativistic calculations for elements 119 and 120. Where a column line under-predicts, the step to that element has slipped a filled inner shell of a new kind, d or f, under the outer electron (the sign follows this in 20 of 22 cases, post-hoc): the pattern of the d-block and lanthanide contractions, with relativistic contraction of the outer s shell adding in the sixth and seventh rows.
- A fixed octave of eight (Newlands 1865) fails beyond calcium; Russell's octaves (1926) are the rows of the table relabelled.
- In the atomization enthalpy of a long row, one wave per row has 2.2 times the median error of a main-group octave plus a transition-metal insert (130 against 59 kJ/mol). The octave-plus-insert model in turn loses to interpolation between neighbours. The two heights move in opposite directions down the table.
- After the fact, the octave's fitted height is about a third of the free atom's swing from alkali metal to noble gas in every row (3% spread). Held out one row at a time it predicts each row within 6.5%, and NIST-JANAF gas-atom enthalpies move the two rows they cover by 0.2% and 0.1%. This is a candidate relation between a row's two ends and its interior. Carried to melting point and stiffness it fails, and it has not been tested on independent measurements.

The knot-side geometry is reproduced exactly where it is known:

- the A-polynomial returns the figure-eight volume to $4\times10^{-16}$ and the $5_2$ volume to $10^{-10}$, and meets the abelian line $L=1$ (for $M\neq0$) exactly at the Alexander roots and at $M^2=-1$ for $3_1$, $4_1$ and $5_2$;
- the Melvin–Morton–Rozansky numerator $P_1$ has the integer coefficients Rozansky's theorem requires;
- the one-phase adjoint-Jones volume law of Hughes et al. is reproduced on an independent engine and extended, with no refit, to unseen 11- and 12-crossing knots.

No element-to-knot correspondence is claimed. Every test ran against a condition fixed beforehand, or is marked as a census, a reproduction or post-hoc; the ledger is in Appendix D.

**Grades.** **[Exact]** computed here, script named: counts and integer, rational or symbolic results are exact; floating-point results carry their stated precision and are not interval-certified; fits are statements about the data named. **[Theorem]** proved in the text or Appendix A. **[Cited]** a published result; Appendix E says which were read at source. **[Reproduction]** a known result recovered in our coordinate; not a finding. **[Open]** not yet computed.

---

# Part I — The question and the peel

# 1. Central question

At the scale of matter: **how does fermionic exclusion organize occupied states and correlations, and how do their spacings, couplings and geometry set the response of a surface when the specimen is changed?**

At the scale of the periodic table: **does periodic structure reappear in how measured records change under controlled peels?**

At the scale of knots: **can topology, field loading, geometry and physical response be measured as distinct layers, and which layer changes under each peel?**

The separations kept throughout are

$$\text{knot topology}\neq\text{field loading}\neq\text{geometric volume}\neq\text{physical volume}\neq\text{energy / response},$$

$$\text{chemical identity}\neq\text{isolated-ion record}\neq\text{surface record}\neq\text{response},$$

and, from Part II, the two geometric layers of a boundary:

$$\text{subspace refraction}\neq\text{boundary reflection}.$$

# 2. What a peel is

A peel is operational, not a cartoon of spherical shells. It can remove an electron, change oxidation state, attenuate a channel, eliminate hidden coordinates, change a surface, thin a film, change the outside dielectric, cross a pressure boundary, change a crossing, perform a band move, change a field numerator, or Dehn-fill a cusp. A peeling sequence $\mathcal X_0\xrightarrow{\mathcal I_0}\mathcal X_1\xrightarrow{\mathcal I_1}\cdots$ carries records $\mathcal R_s$, and the object of study is

$$\Delta\mathcal R_s=\mathcal R_s-\mathcal R_{s+1}.$$

**Peel classes** are always declared:

- channel peel: fixed response directions lose weight;
- coordinate peel: hidden coordinates are eliminated exactly;
- physical peel: the specimen changes.

A mathematical channel peel is not automatically electron removal, and a knot skein move is not automatically a physical process.

**Knot moves** are declared by what they preserve:

- Reidemeister and Markov moves leave every invariant fixed;
- skein changes, band surgery, cobordism and Dehn filling change topology.

**State labels** $(Z,\text{state},\text{environment},T,P,\text{charge})$ replace $Z$ alone. A compound's Berry curvature is not a bare-element property, and a nanoparticle plasmon is not an atomic observable.

**Evidence levels** say how far a datum stands from the detector:

- 0: detector counts;
- 1: calibrated energy, wavelength, angle, directly measured phase;
- 2: linewidth, fitted peak, transfer coefficient, group delay;
- 3: reconstructed Berry curvature, band structure, effective mass, quantum metric;
- 4: theory variables (peel coordinate, spectral stress).

**Data grades** say how directly a datum belongs to the element:

- A: direct measurement on the element;
- B: direct measurement on a compound or material containing it;
- C: indirect, extrapolated or model-dependent;
- D: unavailable.

Missing data stay missing. Data are sparse for Tc, Pm, Po, At, Rn, Fr, Ra, Ac and the superheavy elements.

**The state of the record.** The successive ionization energies used throughout are NIST ASD 5.12 (data content November 2024) as distributed in mendeleev 1.3.0. A pass over the 2024–2026 literature for $Z=1$–80 found no new measurement or revision of any ground-state ionization energy, neutral or ion; the one new ionization energy of the period is of an excited level (helium $2\,^3S_1$ [Cited: Clausen et al. 2025]) and is not a rung of any ladder. Static dipole polarizabilities are the Schwerdtfeger–Nagle table in its 2025 edition (1 September 2025); for $Z\le60$ it is unchanged from the edition mendeleev carries, and the fit of §8.5 is unchanged. Electron affinities are the Ning–Lu compilation [Cited: Ning and Lu 2022] with the measurements that postdate it (Sc and Y [Cited: Zhang et al. 2023]; Cl [Cited: Maier et al. 2025]); three entries of the earlier column (Sc, Y, Cr) were older by up to 0.010 eV and are replaced. Covalent radii are Cordero et al. 2008 [Exact; the per-element source table is in the data package].

NIST flags the hydrogen-like and helium-like stage of every element as theoretical, the two stages of helium included, because those energies come from bound-state theory rather than a lamp. A "measured-only" ladder in the sense of §8.3 would therefore drop the two most precisely known rungs of every element. In this paper *measured-only* means measured or exactly computed; §15.10 says why the computed rungs are exact.

# 3. Records and what a record can predict

**Theorem 3.1 (finite linear predictive quotient) [Theorem].** Let $L$ be a linear evolution on $V$ ($\dim V=n$), $R:V\to Y$ an observation, $\mathcal O v=(Rv,RLv,\ldots,RL^{n-1}v)$ and $N=\ker\mathcal O$. Then:

1. two states give identical futures iff $v-w\in N$;
2. $N$ is $L$-invariant;
3. $\dim V/N=\operatorname{rank}\mathcal O$, so $\operatorname{rank}\mathcal O-\operatorname{rank}R$ extra coordinates are needed beyond the present observation;
4. among output-preserving autonomous summaries, maps $F:V\to W$ with $FL=AF$ and $R=QF$ for some $A$ and $Q$, every one has $\ker F\subseteq N$, and the quotient $V/N$ is one of them: it is the minimal such summary;
5. the present observation closes autonomously iff $\ker R$ is $L$-invariant.

Proof in Appendix A.1.

A real peel-memory result needs a reduced record that agrees, a richer record that differs, and a later outcome that differs, with the richer record predicting the difference **before** the outcome is revealed. This is stronger than calling ordinary hysteresis memory. Every exact witness in this paper has that shape:

| Side | Reduced record agrees | Richer record differs | Grade |
|---|---|---|---|
| Knot | HOMFLY, Alexander, Jones (354 pairs through 12 crossings) | volume; coloured Jones | Exact (§§11–13) |
| Knot | ordinary and 3-coloured Jones (21 pairs) | 4-coloured Jones; volume | Exact (§13.4) |
| Knot | denominator knot $T(3,4)$ | Hopf charge 7, 10, 11, 13, 15 | Exact (§12) |
| Knot | HOMFLY, Alexander, Jones, Khovanov and knot Floer homology ($13a_{3542}$ / mirror of $13a_{4018}$) | signature function on one window; longitude angle there | Exact (signature, §11.5); numerical (longitude, §13.7) |
| Transport | $T_\pm(0)=T_\pm(\sqrt2)=\tfrac12$ | later transmission $T_\pm(1)$: 0 against $\tfrac45$ | Exact (§5.9) |
| Transport | conductance and Fano factor | third cumulant | Exact (§5.8) |
| Optics | CIE XYZ | XYZ after gold | Exact (§6.2) |
| Atoms | a 6-step peel window | a 10-step window (period 6: 12/18 → 18/18 on compiled values) | Exact (§8.3) |

*Table 1. Reduced-equal, rich-different witnesses.*

---

# Part II — The Elemental Peel

# 4. Exclusion, spacing and allowed coupling

**Exclusion as a correlation.** For a Slater state, the same-spin pair density is

$$n^{(2)}_\sigma(\mathbf r,\mathbf r')=n_\sigma(\mathbf r)n_\sigma(\mathbf r')-|\gamma_\sigma(\mathbf r,\mathbf r')|^2,$$

which vanishes at coincidence [Theorem]. This is a correlation hole, not a hard-sphere radius. Its spin-integrated relative, the exchange–correlation hole of solid beryllium, has now been measured: about 2 Å in the base response, widening to 4–5 Å near the ~21 eV plasmon [Cited: Bista et al., arXiv 2601.20814]. That measurement sums both spins and includes correlation in the solid; it is not the isolated same-spin hole written above.

**Spacing is not enough.** The quantum metric

$$g_{ij}=\sum_{n\in{\rm occ}}\sum_{m\in{\rm unocc}}\frac{\operatorname{Re}[\langle n|\partial_iH|m\rangle\langle m|\partial_jH|n\rangle]}{(E_m-E_n)^2}$$

needs both a gap and a coupling. The relevant threshold for a probe $O$ is the allowed spacing

$$\Delta_{\rm allowed}(O)=\min\{|E_m-E_n|:\langle m|O|n\rangle\neq0\},$$

and, with partial occupations, the absorbing one, $\Delta_{\rm abs}(O,\rho)$, which restricts to transitions with $\rho_{nn}>\rho_{mm}$. The complete quantum metric has been reconstructed in an elemental solid [Cited: Kim et al., Science 2025].

**Conductance is even in a symmetric perturbation.** Near a time-reversal-symmetric point, $G(b)=G_0+g_2b^2+O(b^4)$ while structure can move at first order [Theorem].

Two checked examples [Exact]:

- In a side-coupled contact, lowering the side coupling from 0.8 to 0 raises conductance from $0.180144\,G_0$ to $G_0$. Exact elimination with its energy-dependent self-energy agrees with the full model; bare deletion loses it.
- In a two-level sheet over 65 orientations, the levels stay at $\pm1$ eV and the metric at $1/4$, while optical strength runs from 0 to 1 and conductance from 0 to $0.147929\,G_0$.

**Theorem 4.1 (occupation sets a response curvature) [Theorem].** Take $H_M(a)=\delta I+\delta\sigma_x+ca\,\sigma_z$, a population-preserving occupation $r$ of the lower level, and bare energy $\mu_ba^2/2+\lambda a^4/4$. Then

$$\mu_{\rm eff}(r)=\mu_b+\frac{c^2}{\delta}(1-2r)=\mu_{\rm base}-\chi r,\qquad \chi=\frac{2c^2}{\delta}=8\delta\,g_{aa}(0),\qquad r_c=\tfrac12\Big(1+\frac{\mu_b\delta}{c^2}\Big).$$

Proof in Appendix A.2. Response is a curvature, set jointly by gap, coupling and occupation. Static polarizability is such a curvature, with $\alpha=2\sum_m|\langle m|d|0\rangle|^2/(E_m-E_0)$.

# 5. Finite peel theorems

Each statement was also checked by explicit construction.

**5.1 Positive-channel peel.** If $G_s=\sum_iw_i^{(s)}v_iv_i^{\mathsf T}$ with $0\le w_i^{(s+1)}\le w_i^{(s)}$, then $0\preceq G_{s+1}\preceq G_s$ and $\ker G_s\subseteq\ker G_{s+1}$ [Theorem]. Rank never rises, but redundant removal need not lower it.

**5.2 Form tomography.** A real form is recovered from basis and pair-sum readings, $G_{jk}=\tfrac12[Q(e_j+e_k)-Q(e_j)-Q(e_k)]$ [Theorem]. Many channel factorizations share one form.

**5.3 Schur boundary memory.** For $H=\begin{pmatrix}A&B\\C&D\end{pmatrix}$, the retained resolvent is $S(z)^{-1}$ with $S(z)=zI-A-B(zI-D)^{-1}C$. The hidden layer survives in the self-energy $\Sigma(z)=B(zI-D)^{-1}C$ [Theorem; this is the Feshbach projection, Cited: Feshbach 1958]. The same split into a retained part and an environment underlies active-space and embedding methods in quantum chemistry [Cited: localized active spaces, Nat. Commun. 2025; multi-resolution embedding, Nat. Commun. 2025].

**5.4 Memory kernel.** A peeled layer leaves a memory kernel and a forcing term [Theorem]:

$$\dot x=Ax+\int_0^tBe^{(t-u)D}Cx(u)\,du+Be^{tD}y(0).$$

**5.5 Transfer silence.** $B(zI-D)^{-1}C\equiv0$ iff $BD^jC=0$ for $j<q$, and the bound is sharp [Theorem]. For a nilpotent shift with $q=5$, $BD^jC=0$ for $j\le3$ and $BD^4C=1$ [Exact].

**5.6 Four-reading optical certificate.** Let channels $m=1,\dots,M$ have positive semidefinite transition forms $K_m$, transition frequencies $\Delta_m>0$ and weights $s_m\ge0$, and read the response $\mathcal R(s,y)=\sum_m2\Delta_m^3s_mK_m/(\Delta_m^2-y)$ at two values $y_1<y_2$ of the squared probe frequency. A peel lowers weights, $\delta s_m=s_m^{\rm before}-s_m^{\rm after}\ge0$; a channel is active when $\delta s_m>0$. From the four readings form

$$D=\frac{\mathcal R(s^{\rm before},y_2)-\mathcal R(s^{\rm before},y_1)-\mathcal R(s^{\rm after},y_2)+\mathcal R(s^{\rm after},y_1)}{y_2-y_1},\qquad L=\sum_m\delta s_mK_m .$$

Then [Theorem] $D=\sum_mc_m\,\delta s_mK_m$ with $c_m=2\Delta_m^3/\big((\Delta_m^2-y_1)(\Delta_m^2-y_2)\big)$, and with $\beta_{\min}$ and $\beta_{\max}$ the least and greatest $c_m$ over active channels,

$$\beta_{\min}L\preceq D\preceq\beta_{\max}L .$$

If both probes lie on the same side of every active pole, every active $c_m$ is positive; then $D\succeq\beta_{\min}L\succeq0$ and $\ker D=\ker L=\bigcap_{\rm active}\ker K_m$, so $D$ vanishes on exactly the directions the peel left untouched and lies between $\beta_{\min}L$ and $\beta_{\max}L$. Proof in Appendix A.14. The side condition is needed: an active channel whose pole lies between the probes has $c_m<0$ and can make $D$ indefinite. In 2,000 random cases (four active rank-one forms in six dimensions) $D$ was positive semidefinite, with the predicted kernel, in all 2,000 with both probes below every pole; with the three lowest poles between the probes the bounds still held but $D$ was never positive semidefinite [Exact, `proof_checks_3_1_and_5_6.py`].

**5.7 Phase reference.** With a known real reference $a$, four intensity readings recover $z$, with error at most $\epsilon/(\sqrt2a)$ [Theorem; attained to $10^{-16}$]:

$$z=\frac{I_0^+-I_0^-}{4a}+i\frac{I_{\pi/2}^+-I_{\pi/2}^-}{4a}.$$

**5.8 Cumulants.** The cumulants are power-sum combinations: $c_1=p_1$, $c_2=p_1-p_2$, $c_3=p_1-3p_2+2p_3$. Three cumulants fix up to three transmissions [Theorem]. Conductance and Fano factor alone do not:

$$\Big\{\tfrac15,\tfrac12,\tfrac45\Big\}\quad\text{and}\quad\Big\{\tfrac3{10},\tfrac{6+\sqrt6}{10},\tfrac{6-\sqrt6}{10}\Big\}\approx\{0.3,0.845,0.355\}$$

share $c_1=\tfrac32$ and $c_2=\tfrac{57}{100}$, with $c_3=0$ against $\tfrac3{50}$ [Exact]. The last two members of the second set have sum $\tfrac65$ and product $\tfrac3{10}$, so every equality is rational arithmetic.

**5.9 A reduced-record impossibility bound.** Take $H_s=\begin{pmatrix}0&1\\1&s\end{pmatrix}$, $s=\pm1$, with the first site between two wide-band leads of unit broadening. Eliminating the second site (§5.3) leaves the self-energy $\Sigma_s(x)=1/(x-s)$, and the transmission is

$$T_s(x)=\frac{1}{1+\big(x-\Sigma_s(x)\big)^2}=\frac{(x-s)^2}{x^4-2sx^3+2}.$$

It is 1 at the two levels of $H_s$, where $x^2-sx-1=0$, and 0 at $x=s$, where the hidden site blocks the channel. The two states have the same level spacing $g_s=\sqrt{s^2+4}$; only the sign of the hidden site's energy, which the self-energy carries, separates them.

- *A transmission and the spacing.* The record $R(s)=\big(T_s(0),\,1/g_s^2\big)$ is $(\tfrac12,\tfrac15)$ for both signs. The later transmission at $x=\tfrac1{10}$ differs by $\Delta=79{,}600{,}000/400{,}039{,}601\approx0.19898$.
- *Two transmissions.* $T_s(0)=T_s(\sqrt2)=\tfrac12$ for both signs, because $2(x-s)^2=x^4-2sx^3+2$ at $x=\sqrt2$. The later transmission at $x=1$ is 0 for $s=+1$ and $\tfrac45$ for $s=-1$.

A record shared by two states forces any prediction from it to miss one of them by at least half the gap: $\Delta/2\approx0.0995$ for the first record and $\tfrac25$ for the second [Exact].

**5.10 One-energy snapshots.** $\Sigma_\lambda(E)=c\lambda/(E-\lambda)$ gives $\Sigma_\lambda(0)=-c$ for every $\lambda$, but $\Sigma'_\lambda(0)=-c/\lambda$ [Theorem].

# 6. The two-sided surface and its reflection layer

## 6.1 Inside, surface, outside

The interface operator is

$$K_\Sigma=D-CA^{-1}B-GE^{-1}F.$$

The outside is part of the problem, not a condition to forget. The gold–air interface now has a directly measured quantum surface-response centroid over 2–6 eV [Cited: PNAS 2025].

## 6.2 Receiver geometry and the gold metamer

A colour record is linear in the spectrum because colour matching obeys Grassmann's laws of additive mixture [Cited: Grassmann 1853]. For a reflectance $\rho(\lambda)$ under illuminant $S$, the record is $C\rho$, where $C$ holds the three matching functions weighted by $S$. Here $C$ is the CIE 1931 2° observer under D65, normalized so that the perfect reflector has $Y=1$. A match is a match for that standard observer and illuminant; a real person's matching functions differ (observer metamerism).

**Surviving matches [Theorem, elementary].** Let $M$ be a later linear map (a surface, a filter) and $P$ the orthogonal projector onto $\ker C$, the spectral differences the first receiver cannot see. The following are equivalent:

1. $M$ preserves every equivalence of $C$;
2. $\ker C\subseteq\ker(CM)$;
3. $CMP=0$;
4. $CM=TC$ for some $3\times3$ matrix $T$.

Proof in Appendix A.13.

**The gold metamer [Exact].** The construction:

- four Gaussian bands at 430, 510, 580 and 650 nm (width 12 nm), with amplitudes 0.5 plus and minus a null direction of $C$, each at most 0.95;
- the two spectra share $(0.19508427,0.20942135,0.20031418)$;
- after Johnson–Christy gold they become $(0.15340748,0.16429085,0.08396012)$ and $(0.15895741,0.15556920,0.08525305)$.

In CIELAB, with the D65 white $(0.9504,1,1.0886)$ of the same matching functions, they differ by $\Delta E^*_{ab}=8.60$ ($\Delta E_{00}=8.27$) after gold, against $10^{-13}$ before. This is a target computed from tabulated constants, not a measured or perceived difference. Across the 14 experiment-based gold datasets in the local database that cover the visible range (two are model fits to experimental data) it spans 7.4–9.2; the one derived from electron energy-loss spectra gives 3.0 [post-hoc].

The first observation discarded a distinction to which the next surface stayed sensitive.

**Choosing the strongest pair [Exact].** The largest singular value $\sigma_{\max}(CMP)$ is the largest change in the post-surface record per unit of spectral difference the first receiver cannot see, and its top singular vector is the optimal witness. For gold, on a 1 nm grid from 380 to 780 nm:

- $\sigma_{\max}=5.38\times10^{-3}$ and $\sigma_2=1.19\times10^{-3}$ per unit 2-norm of reflectance difference;
- the published four-band pair reaches 43% of $\sigma_{\max}$;
- placed on a flat 0.5 baseline at full physical amplitude (every reflectance within $[0,1]$), the singular-vector pair separates after gold by $\Delta E^*_{ab}=18.4$ ($\Delta E_{00}=15.6$), against 5.3 for the four-band difference: about 3.5 times the separation in XYZ, 0.040 against 0.0116 (Figure 1);
- a neutral filter $M=cI$ has $CMP=0$ and leaves the match intact to $10^{-16}$, which makes it the negative control.

This is a tool for choosing a test pair before any observation, not a new law. A larger singular value is not a perceived distance, and no distance defined on the first record can restore what $C$ discarded. Whether people see the post-surface difference is a separate question, in which perceived colour distance is not even Riemannian at large differences [Cited: Bujack et al. 2022].

![**Figure 1.** The gold metamer and the strongest test pair. Left: two reflectance differences that the CIE 1931 observer under D65 cannot see: the published four-band pair (gold) and the top singular vector of $CMP$ for Johnson–Christy gold (blue), with gold's reflectance for reference. Right: the colour difference each pair acquires after reflection from gold. On a common flat baseline the singular-vector pair separates about 3.5 times as far as the four-band difference; a neutral filter separates nothing.](fig_metamer_design.png)

## 6.3 The reflection coordinate

At normal incidence a surface between media of index $1$ and $N$ reflects

$$\Gamma=\frac{1-N}{1+N},$$

a point of the Smith disk $|\Gamma|\le1$. We keep this **reflection layer** separate from the **refraction layer** (how a subspace or ray turns across the interface). Part II tests both.

## 6.4 The thinning peel and its back-surface echo

For a film of index $N$ and thickness $d$ on a substrate $n_s$, with $\Gamma=r_{01}$, $r_{12}=(N-n_s)/(N+n_s)$ and $p^2=e^{4\pi iNd/\lambda}$,

$$r(d)=\frac{\Gamma+r_{12}p^2}{1+\Gamma r_{12}p^2}.$$

**Theorem 6.1 (echo expansion) [Theorem].** For $|\Gamma r_{12}p^2|<1$,

$$r(d)=\Gamma+(1-\Gamma^2)\sum_{m\ge1}(-\Gamma)^{m-1}(r_{12}p^2)^m,$$

and hence

$$R(d)=|\Gamma|^2+2\,\mathrm{Re}\big[\bar\Gamma(1-\Gamma^2)r_{12}p^2\big]+O(|p|^4).$$

The factor $1-\Gamma^2=t_{01}t_{10}$ is the round trip through the front surface. Proof in Appendix A.8.

The theorem names the mechanism. Thinning does not simply lower reflection. When the front surface lets enough of the field through ($1-\Gamma^2$ not small), the echo from the back surface interferes with the front reflection and can lift $R$ above its bulk value before it falls. Gold at 450 nm on glass ($n_s=1.5$, Johnson–Christy constants, normal incidence) shows it: $R=0.408191$ at 200 nm, $0.426742$ at its maximum at 58.21 nm, and $0.163082$ at 10 nm, a rise of 0.018551 before the fall [Exact, `gold_film_450.py`].

**What counts as a bump.** A film *bumps* when its reflectance over 5–200 nm has an interior maximum more than $10^{-6}$ above its bulk value $|\Gamma|^2$. The window and the threshold are part of the definition (Theorem 6.2 shows why). All reflectances here come from the exact formula above with tabulated optical constants, so these are checks of the mechanism in the model, not reflectance measurements.

**Tests [Exact]:**

- *Calibration* (conditions fixed in advance), Cu, Ag, Au, Pt × 450/550/650 nm on $n_s=1.5$:
  - 6 of 12 bump: Cu 450 and 550, Au 450, Pt at all three;
  - the first-order term reproduces the bump heights to 0.6% and the bump/no-bump split 12/12;
  - $|\Gamma|$ alone separates the two groups with zero errors, while $\arg\Gamma$ cannot.
- *Generalization* (threshold and source rule fixed before loading), 19 further metals (Al, Be, Cr, Co, Fe, Ir, Mo, Nb, Ni, Os, Pd, Rh, Ta, Ti, V, W, Zn, Mg, Pb) × 3 wavelengths × substrates 1.0, 1.5, 2.0, i.e. 171 cases:
  - the frozen calibration threshold $|\Gamma|\le0.856$ scores 87% against the registered 85%, and every error is a bump at larger $|\Gamma|$;
  - after the run, the first-order term was found to reproduce bump/no-bump in **171 of 171**, with heights within 3.1%;
  - bumps and non-bumps meet in a narrow band, $|\Gamma|=0.926$–$0.935$; any threshold between 0.918 and 0.926 scores **99.4%** in sample (170 of 171; the miss is Zn at 650 nm on $n_s=2$, a bump at 0.935), and 0.96–0.98 with each metal held out while the threshold is chosen (the 171 cases hold 57 distinct $\Gamma$ values; always predicting a bump scores 0.725);
  - the substrate index almost never changes the outcome;
  - measuring the rise against $R(200\text{ nm})$ instead of $|\Gamma|^2$ changes no label; the two baselines differ by at most $5\times10^{-6}$.

**Theorem 6.2 (the exact boundary is a circle) [Theorem].** Write $a=\Gamma$ with $|a|<1$ and $x=r_{12}p^2$, so that $r=(a+x)/(1+ax)$. Then

$$|r|^2-|a|^2=\frac{(1-|a|^4)\,|x|^2+2\,\mathrm{Re}\big[\bar a(1-a^2)\,x\big]}{|1+ax|^2}.$$

Put $A=1-|a|^4$, $C=\bar a(1-a^2)$ and $x_c=-\bar C/A$. The film reflects more than its bulk exactly when

$$|x-x_c|>|x_c|,$$

that is, when the echo lies outside a circle through the origin whose centre and radius are fixed by the front surface alone. The back surface and the thickness only move the echo. A detection threshold $\varepsilon$ turns the condition into

$$(A-\varepsilon|a|^2)\,|x|^2+2\,\mathrm{Re}\big[(C-\varepsilon a)\,x\big]-\varepsilon>0.$$

Proof in Appendix A.11. Three consequences (Figure 2):

1. **The first-order echo is the tangent line.** Dropping $A|x|^2$ leaves the half-plane $\mathrm{Re}[Cx]>0$, whose boundary touches the circle at the origin. The two agree as the film thickens and $x\to0$, and since $A|x|^2\ge0$ a first-order rise is always an exact rise. This is consistent with the first-order term reproducing all 171 labels, a result found after the run.
2. **One radius cannot decide in general.** With $a=\tfrac12$, the echo $x=\tfrac15$ gives $R=\tfrac{49}{121}>\tfrac14$ and $x=-\tfrac15$ gives $R=\tfrac19<\tfrac14$. The phase of the echo decides. The 0.92 radius is an empirical boundary for these metals, wavelengths and window.
3. **Without a window and a threshold, "bump" is not a property.** In an absorbing film the echo spirals into the origin, which lies on the circle, so it crosses in and out infinitely often with vanishing amplitude. In the 5–200 nm window, 167 of the 171 films rise above bulk somewhere; for 43 of them the excess stays below $10^{-6}$. With $\varepsilon=10^{-6}$ the criterion reproduces all 171 labels [Exact].

At oblique incidence the same statements hold for each polarization, with the Fresnel coefficients built from the admittances $Y^{(s)}=n\cos\theta$ and $Y^{(p)}=n/\cos\theta$ and the phase $4\pi Nd\cos\theta_1/\lambda$ [Theorem, elementary; the Airy form agrees with the transfer-matrix solution to $6\times10^{-16}$ on 2000 random films in both polarizations].

![**Figure 2.** The exact boundary of the thinning peel, for films on glass ($n_s=1.5$). Top: the echo $x=r_{12}e^{4\pi iNd/\lambda}$ in the complex plane near the thick-film point $x=0$, with the circle of Theorem 6.2 (shaded inside) and the first-order boundary (dashed), which touches it at the origin. Gold: reflectance above bulk; blue: below. Bottom: the same films as $R(d)-|\Gamma|^2$ against thickness. Au at 450 nm leaves the circle at 41 nm and re-enters at 124 nm, so it rises before it falls; further crossings follow every 81 nm with extremes of 2×10⁻⁴, 3×10⁻⁶ and 4×10⁻⁸. Ag at 550 nm stays inside and falls without rising.](fig_film_circle.png)

In Au, Cu and Pt the bump appears where interband absorption lowers $|\Gamma|$. Free-electron Ag, with $|\Gamma|>0.99$, never shows it.

**Theorem 6.3 (the thin end is a shunt admittance) [Theorem].** Let a film of index $N$ and thickness $d$ lie between an ambient $n_0$ and a substrate $n_b$, with time dependence $e^{-i\omega t}$ so that $N=n+i\kappa$ (the convention of the Airy formula above; $n_b$ is the substrate index $n_s$ of §6.4), and write $k=2\pi/\lambda$. To first order in $d$ the film acts on the bare substrate as a shunt admittance. In units of the vacuum admittance,

$$Y=n_b+y+O(d^2),\qquad y=-ikd\,(N^2-n_0^2),\qquad r=\frac{n_0-Y}{n_0+Y},$$

with $r$ referred to the plane of the substrate face. In SI units $y=Z_0\sigma_s$ with $\sigma_s=-i\omega\varepsilon_0(N^2-n_0^2)\,d$: the film's optical sheet conductance, its current beyond the displacement current of the ambient it replaces. Referred to the film's top face (a factor $e^{2ikn_0d}$ on $r$), the same law reads $y=-ikd\,(N^2-n_b^2)$, and $Y$ is then the stack's input admittance. Proof in Appendix A.15.

![**Figure 3.** The thin end of the thinning peel. (a) The exact reflection of gold films on glass from 200 nm down to zero thickness at 450, 550 and 650 nm (Johnson–Christy constants), referred to the film's top face: each path leaves its bulk $\Gamma$ (circles) and ends at bare glass. (b) The last 3 nm at 450 and 650 nm, referred to the film's top face: the exact paths, the shunt step of Theorem 6.3 (dashed) and the sheet form that counts all of $N^2$ as conductance (dotted). (c) Their errors against the exact formula at the top face, and (d) at the substrate face, where Theorem 6.3 is the familiar thin-sheet formula: the errors of the first-order law fall as $d^2$ at either face, those of the whole-$N^2$ sheet as $d$.](fig_thin_end.png)

The theorem closes the thinning peel on the chart where it began:

- **Both ends on one chart.** The thick end is decided by one circle fixed by the front surface (Theorem 6.2). The thin end is a single shunt step from the bare substrate, the Smith-chart move of an element placed across a line (Figure 3).
- **The familiar sheet formula is this law.** Read at the substrate face, Theorem 6.3 is the thin-sheet formula $r=(n_0-n_b-Z_0\sigma_s)/(n_0+n_b+Z_0\sigma_s)$, and it is exact to first order for any $N$. The usual mistake is to count all of $N^2$ as conductance, $y=-ikdN^2$, which is right to first order only when $|N^2|\gg n_0^2,n_b^2$. For gold at 450, 550 and 650 nm $|N^2|$ is 5.6, 6.3 and 13, and for films of 0.5–2 nm that form misses 12–16%, 13–14% and 7–8% of the change of the complex reflection coefficient from bare glass at the substrate face (34–35%, 27% and 15% at the top face). The miss is all in the phase of $r$: the reflectance agrees to first order. Its error grows linearly in $d$, while Theorem 6.3's falls as $d^2$, to $4.5$–$6.8\times10^{-4}$ at 1 nm at either face [Exact, `thin_end.py`: both faces checked symbolically to order $d$, and numerically for Johnson–Christy gold on glass at 450, 550 and 650 nm].
- **What a prediction from the atom must supply.** The input at the thin end is $\sigma_s(\omega)$, or $N$ and $d$, at the optical frequency. The two-level sheet of §4 shows that a level spectrum does not fix it: its levels and metric stay fixed while its optical strength runs from 0 to 1. Ionization energies carry less still, and a DC conductance does not give the optical $\sigma_s$.


**Real films (THIN-01, pre-registered) [Exact].** The model treats a film as a homogeneous layer with bulk constants. Real gold films near 3–10 nm can be discontinuous at percolation [Cited: Hövel, Gompf & Dressel 2010], and even continuous ultrathin films carry interface layers [Cited: Kossoy et al. 2015].

The registered set was gold measured on real films of stated thickness by three groups, from 3.96 to 117 nm [Cited: Lemarchand; Yakubovsky et al. 2017, 2019; Rosenblatt et al. 2020]; two 35 nm films from a fourth group [Cited: Ciesielski et al. 2018] were missed and are reported after the run. Each film was computed on glass with its own measured constants and compared with the model's bulk constants at 450, 550 and 650 nm:

- **Continuous films (21–117 nm).** The model misses by a median $|\Delta R|=0.010$, but the film lies on the same side of the model's bulk reflectance in only 11 of 15 cases, so the registered kill (13 of 15) triggered. The misses are at 44 and 117 nm, and a reading made after the run explains them: there the samples' own bulk reflectance differs from the model's. Across seven measured gold datasets the bulk reflectance at 550 nm spans 0.79–0.85, three times the 0.0185 rise of gold at 450 nm.
- **The percolation range (3.96–9 nm).** The model misses by a median $|\Delta R|=0.014$. That is only 1.3 times the thick-film miss, so the registered expectation (more than twice) failed. In relative terms the miss is 12% below 10 nm against 1.6% above 20 nm (post-hoc).
- **Films of 11 and 11.7 nm** (registered, descriptive): median $|\Delta R|=0.014$, on the same side of bulk in 6 of 6.
- **The two 35 nm films** (post-hoc): misses of 0.02–0.07, the largest at 650 nm, on the same side of bulk in 5 of 6.
- **The model labels survive** (post-hoc). Computed with each of the 15 gold datasets in the local database that come from experiment (two are model fits to experimental data) and cover 450–650 nm, the film rises before it falls at 450 nm, by 0.0185–0.035 (the electron energy-loss set by 0.001). None rises at 650 nm. At 550 nm two show rises of $2\times10^{-5}$ and $2\times10^{-4}$, far below any practical detection but above the $10^{-6}$ of the definition (Figure 4 shows eight of the fifteen).
- **Where the rises sit.** Every rise-before-fall maximum among the 171 generalization cases lies between 25 and 108 nm, above the percolation range. The thin end of the window affects only the fall.

Two cautions apply. The thin-film constants were extracted with a homogeneous-layer model on their own substrates (Si, MoS₂ on SiO₂, or as sputtered), so using them in the same formula is partly circular. And none of this is a reflectance measurement: a decisive test needs measured $R(d)$ on films whose thickness and constants were measured independently (§17).

![**Figure 4.** The film model against gold films computed with their own measured optical constants; the points are computed reflectances, not measured reflectance-against-thickness curves. Left: reflectance of gold on glass against thickness at 450, 550 and 650 nm. Lines: the model with Johnson–Christy bulk constants. Points: each measured film computed with its own constants (Lemarchand, Yakubovsky et al., Rosenblatt et al.). Dotted: the model's bulk value. Shaded: the percolation range. Right: the rise above bulk at 450 nm for eight measured gold datasets; none of these eight rises at 550 or 650 nm.](fig_thin01.png)

# 7. Calibration set

| Element | Outer shell | IE₁ (eV) | Shell step $IE_{k+1}-IE_k$ (eV) | $R_{450}$ | $R_{550}$ | $R_{650}$ |
|---|---|---:|---:|---:|---:|---:|
| Cu | 3d¹⁰4s¹ | 7.726380 | 101.67 (k = 11) | 0.538 | 0.624 | 0.935 |
| Ag | 4d¹⁰5s¹ | 7.576234 | 83.46 (k = 11) | 0.980 | 0.983 | 0.990 |
| Au | 5d¹⁰6s¹ | 9.225554 | 79.80 (k = 11) | 0.408 | 0.792 | 0.957 |
| Pt | 5d⁹6s¹ | 8.95883 | 75.5 (k = 10) | 0.588 | 0.641 | 0.678 |

*Table 2. NIST ionization energies; normal-incidence reflectance from Johnson–Christy constants (Cu, Ag, Au) and the Rakić Lorentz–Drude fit (Pt) [Exact]. Isolated-ion and surface records are kept apart.*

# 8. The ionization onion as a reflection atlas

## 8.1 The identity

**Theorem 8.1 (peel shape is a Smith coordinate) [Theorem].** Define the successive impedance ratio $z_k=IE_{k+1}/IE_k$. Then the peel coordinate $\tau_k=\ln(IE_{k+1}/IE_k)$ is the Smith log-impedance, and

$$\Gamma_k=\frac{z_k-1}{z_k+1}=\tanh\frac{\tau_k}{2},\qquad \tau_k=2\,\operatorname{artanh}\Gamma_k.$$

Because every $z_k>1$, each $\Gamma_k$ lies on the positive real radius, so the atomic reflection chart has no phase.

- A small step inside a shell means low reflection. Most steps have $\Gamma<0.4$.
- A shell jump means a high-reflection layer: $\Gamma$ from about 0.5 up to 0.87 for the alkali first step (Figure 5).

**What the identity is.** It is exact once the ratio is read as an impedance, and it is nothing more: no atomic interface or reflected wave is derived. Any increasing ladder has such a chart (for targets $\Gamma_j\in(0,1)$ choose $z_j=(1+\Gamma_j)/(1-\Gamma_j)$), so the chart alone constrains no atomic dynamics. Its content is in the tabulated ratios, which §§8.2–8.4 test, and in the composition law it shares with films (§15.2).

![**Figure 5.** One disk for two peels. On the positive real radius: every atomic ionization step to Z = 86, with $\Gamma=\tanh(\tfrac12\ln IE_{k+1}/IE_k)$. Small grey points are steps inside a shell; cream points are shell jumps (Γ > 0.5). In the lower left: the surface reflection Γ = (1 − N)/(1 + N) of 23 metals at 450, 550 and 650 nm (substrate 1.5). Gold diamonds are films whose reflectance rises before it falls as they thin; blue circles thin monotonically. The dashed circle |Γ| ≈ 0.92 marks the threshold that separates bump from no-bump in 99.4% of the 171 generalization cases (19 metals, three substrates, films of 5–200 nm; 96–98% with each metal held out); the exact criterion is the circle of Theorem 6.2.](fig_smith_disk.png)

## 8.2 Run 01: the peel shape carries the family

**Pre-registered.** The hypothesis was that periodicity is sharper in peel transitions than in static coordinates. Record: NIST successive ionization energies, $Z\le86$, as distributed with NIST's own per-stage flags (measured, semi-empirical, theoretical), uncertainties and references in the mendeleev 1.3.0 database. Static $S_2=(\ln IE_1,\ldots,\ln IE_{K+1})$ against peel $T_1=(\tau_k)_{k\le K}$, both from the same data. Groups were used only for leave-one-out scoring.

| Held-out group accuracy | K = 3 | K = 6 | K = 10 |
|---|---:|---:|---:|
| atomic number alone | 0.00 | 0.00 | 0.00 |
| static $S_2$ | 0.41 | 0.42 | 0.51 |
| static, level removed | 0.53 | 0.57 | 0.70 |
| **peel $T_1$** | **0.51** | **0.74** | **0.95** |
| peel, shuffled | 0.04 | 0.04 | 0.04 |

*Table 3. Run 01 [Exact], with the feature scaling fitted inside each leave-one-out fold. The kill condition was passed; the peel-minus-static intervals exclude zero at K = 6 and 10; the result holds to Z ≤ 103. Atomic number alone scores zero because neighbouring elements sit in different groups, so it is a weak baseline here; the static record is the relevant control.*

**Robustness.** $T_1$ beats $S_2$ in 35 of 36 variants of metric, neighbour count and scaling (best 0.984) [Exact]. Drawing every energy from a Gaussian with NIST's stated uncertainty as its standard deviation (500 draws; the 14 stages with no stated uncertainty held fixed), the K = 10 accuracy has median 0.92 and 5th percentile 0.89 [Exact, DATA-01].

**What is new here.** Reading a group from the ionization record ("count the electrons before the big jump") is textbook chemistry. What this section adds is the measurement: the full-table, held-out accuracy of the log-ratio vector and its behaviour with depth.

## 8.3 The depth ladder

Train on $Z\le54$ and predict the period-6 groups at each depth $K$ [Exact]:

| K | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| accuracy | .22 | .33 | .39 | .50 | .67 | .67 | .78 | **1** | **1** | **1** | .94 | .89 |

For $K\le10$, every miss is an element with more outer electrons than the window holds:

- at $K=5$ and $6$ the misses are Re, Os, Ir, Pt, Au, Hg;
- at $K=7$ they are Os, Ir, Pt, Au.

Beyond $K=10$ two misses appear that the rule does not explain (Hf, Ta), when the window reaches estimated core stages. Pooled over depth, the rule explains 62 of 65 misses. **A short peel fails by resolution, and the failure disappears when the window reaches the outer shell** (Figure 6, left).

![**Figure 6.** Two resolution ladders. Left: period-6 group accuracy as the peel window deepens; the misses at 5–7 steps are exactly the elements whose outer shell the window has not reached, and 8–10 steps classify all 18 on NIST's central values. Right: knot pairs through 12 crossings identical on HOMFLY, Alexander and Jones; of those with computable different volume, 21 are also blind to the 3-coloured Jones polynomial, and none survive colour 4.](fig_ladders.png)

**What the ten steps stand on [Exact, DATA-01, pre-registered].** NIST flags every stage as measured, semi-empirical or theoretical. Of the 198 stages the period-6 window uses, 43 are measured, 46 semi-empirical and 109 theoretical (Figure 7). For these heavy ions the theoretical stages are estimates with uncertainties of electronvolts (Hf stages 6–11: 5–10 eV).

- A measured-only ladder is not possible with present data: it has no training elements beyond $K=5$ and no period-6 test element beyond $K=6$.
- Drawing every energy independently from a Gaussian with NIST's stated uncertainty as its standard deviation (500 draws; the 14 stages with no stated uncertainty held fixed), the period-6 accuracy at $K=10$ has median 17 of 18 and 5th percentile 15 of 18; 18 of 18 occurs in 14% of draws. At $K=8$ and 9 the medians are 15 and 16.
- Two other error models give the same or better [Exact, post-hoc, `data01_models.py`]. Uniform draws within ± the stated uncertainty give median 17 and 5th percentile 16. One shared error per element, as when an element's stages come from one calculation, gives median 18 and 5th percentile 17 (18 of 18 in 62% of draws).
- The registered kill (median below 16 of 18 or 5th percentile below 14 of 18 at $K=10$) did not trigger.

The ten-step result is therefore a result on NIST's compiled central values, most of them theoretical, and not a measured-only result. The depth law carries over in weakened form: under the Gaussian draws, 90% of the misses at $K\le10$ are elements whose outer shell lies beyond the window (all of them on the central values) [Exact, post-hoc].

![**Figure 7.** What the ten-step period-6 result stands on. Left: NIST's grade of every stage in the window for the 18 period-6 elements (M measured, S semi-empirical, T theoretical). Right: the number of period-6 elements classified at 8, 9 and 10 steps when every energy is drawn from a Gaussian with its stated uncertainty as standard deviation; on the central values all three give 18 of 18.](fig_source_grades.png)


## 8.4 The ridge census

In the atlas aligned by electrons remaining (Figure 8), the peel cost forms ridges at closed configurations. The prominence of each ridge (step minus its larger neighbour) by depth (Figure 9) [Exact]:

| Electrons left | near neutral | mid (5–20 removed) | deep (> 20) |
|---|---:|---:|---:|
| 10 | 1.011 | 0.905 | 0.772 |
| 18 | 0.533 | 0.191 | 0.052 |
| 28 | 0.284 | 0.487 | 0.478 |
| 36 | 0.571 | 0.244 | 0.086 |
| 46 | 0.266 | 0.358 | 0.149 |
| 54 | 0.338 | −0.028 | −0.004 |
| 68 | 0.252 | 0.268 | 0.149 |

- **Shrink.** The Ar-like and Kr-like closures stay ridges at every charge but shrink about tenfold.
- **Vanish.** The Xe-like closure vanishes in deep ions.
- **Grow.** The Ni-like closure grows with charge; the Pd-like one peaks at mid depth.

This follows the Coulomb filling order of highly charged ions, where a shell $n$ fills before $n+1$ [Cited: Lyu, Keitel, Harman, Phys. Rev. Research 2025]. That work does not analyse ionization-energy ridges; the prominence pattern of the compiled table is recorded here. The same filling rule predicts a closure at 60 ([Kr]4d¹⁰4f¹⁴). It appears only weakly, only for $Z\ge88$, and only in NIST-estimated stages. The deep columns rest mostly on NIST's theoretical stages, so the ridge pattern is a property of the compiled table.

**Janet's closures carry no ridge** [Exact, RHYTHM-20 T06; killed for Janet]. Janet's left-step table ends its periods at the alkaline earths. At those electron counts (4, 12, 20, 38, 56) the mean of the per-closure median ridges is 0.004, against 0.477 at the noble-gas counts 2, 10, 18, 36 and 54.

![**Figure 8.** The ionization onion: every element to Z = 86 peeled, aligned by electrons left in the ion. Colour is the peel cost $\ln(IE_{k+1}/IE_k)=2\,\mathrm{artanh}\,\Gamma$. Ridges mark closed configurations reached from above.](fig_onion_atlas.png)

![**Figure 9.** Which closures survive the peel. Ridge prominence near the neutral atom, at mid depth and in deep ions. The noble-gas closures 18, 36 and 54 fade; the Ni-like closure 28 grows with charge.](fig_ridges.png)

## 8.5 The level carries the response

**Run 02 (polarizability, pre-registered).** The peel shape loses to the static record in 9 of 9 settings. Least-squares held-out error in $\ln\alpha$:

- $S_2$: 0.202, 0.186, 0.150 at $K=3,6,10$;
- $T_1$: 0.729, 0.636, 0.503.

**Run 03 (pre-registered)** extends this [Exact]:

| Target | Peel beats static (of 9) | Significant for static |
|---|---:|---:|
| polarizability | 0 | — |
| covalent radius | 0 | 9 |
| atomic radius | 0 | 9 |
| hardness $(IE_1-EA)/2$ | 1 | 5 |
| electron affinity | 4 | 0 (2 significant for peel) |

The affinity column is that of §2; with it the hardness line reads 5 significant for static (6 with the earlier column), and no verdict changes [Exact, `run03_ea2026.py`]. The level alone carries most of the polarizability (Figure 10):

$$\ln\alpha=10.28-3.04\ln IE_1,\qquad R^2=0.906$$

over 86 elements [Exact]. This is consistent with known radius–ionization and $\alpha\propto r^3$ scalings [Cited: DeKock et al., Chem. Phys. Lett. 2012]. Electron affinity behaves partly like a family property.

**The level tracks the denominator (NUM-01, pre-registered) [Exact].** Polarizability is a sum over excitations,

$$\alpha=\sum_n\frac{f_n}{\Delta E_n^2}\quad\text{(atomic units)},$$

with the excitation energy $\Delta E_n$ as denominator and the oscillator strength $f_n$ as numerator. We used every neutral ground-level line in the Morton resonance-line compilations [Cited: Morton 2000, 2003]. These list lines for 80 elements (calcium is absent from the machine-readable table), and 66 of them have a tabulated $\alpha$ and lie outside the f-block. Held-out error in $\ln\alpha$:

| predictor | held-out error |
|---|---:|
| level, $\ln IE_1$ | 0.282 |
| denominator alone, energy of the strongest ground-level line | 0.267 |
| that line with its numerator, $\ln(f/\Delta E^2)$ | 0.392 |
| numerator-weighted sum over all listed lines | 0.374 |

The registered kill (the numerator must improve on the denominator) triggered. Adding tabulated numerators makes prediction worse by 0.12, with a 95% interval of 0.03–0.23. The same holds for the 58 elements with $IE_1<12$ eV, whose strongest lines all lie above 912 Å.

- The listed lines carry a median 49% of $\alpha$, from 2% (zirconium, one listed line) to 121% (scandium). Values above 100% reflect uncertainties in $f$ and $\alpha$.
- The slope of $\ln\alpha$ on the summed feature is 0.54, not the 1 the sum rule would give if the lists were complete.
- Resonance-line tables are incomplete, and the numerator information exists only in a complete oscillator-strength distribution, continuum included; $IE_1$ is not itself a term of the sum but a separate predictor. **The level tracks the dominant excitation energy** (Figure 11). Over the 66 elements, $\ln IE_1$ and the logarithm of the strongest ground-level line's energy correlate at 0.90, and $IE_1$ is a median 1.6 times that energy. They are not the same variable: each keeps a partial correlation of −0.57 with $\ln\alpha$ when the other is held fixed, and together they predict better than either, with held-out error 0.228 [Exact, post-hoc, `level_tracks_line.py`].

**Shape carries the family; level carries size and energy response.** Neither coordinate does both. The atomic record is a vector, as the knot record is.

![**Figure 10.** Left: static polarizability across the table; every noble gas is a strict minimum and the next element a maximum. Right: the double dissociation between peel shape (family) and static level (response).](fig_onion_run02.png)

![**Figure 11.** Polarizability against three predictors for 66 elements, with a least-squares line and its leave-one-out error. The energy of the strongest ground-level line does as well as the level; adding tabulated oscillator strengths increases the scatter. Gold: alkali metals.](fig_numerator.png)

**In the solid [Exact, RHYTHM-20, pre-registered].** The same question was asked of solid properties, leave-one-out, with scaling fitted inside each fold (Figure 12).

- **Data.** Resistivity, molar volume and bulk modulus are from the pymatgen 2024.8.9 element table (mostly WebElements values, without uncertainties). Radii are from mendeleev 1.3.0.

The results:

- **Resistivity.** The peel shape does not beat the level (0.970 against 0.709 in $\ln$; T11 killed, a verdict that depends on how bounded and approximate resistivities are handled). The family average does best (0.423).
- **Molar volume.** The shape beats the level (0.231 against 0.414; T12 passed), and the family average is best again (0.220).
- **Bond size.** A line in $\ln IE_1$ predicts metallic and covalent radii about twice as well as the hydrogen-like radius $r_h=n\sqrt{\mathrm{Ry}/IE_1}$ (0.087 and 0.104 against 0.164 and 0.220; T13 killed).
- **Stiffness.** For the nine group 1–2 metals with data, $\ln B$ rises with $\ln(\text{valence electrons}/\text{molar volume})$ at slope 1.31: inside the registered 1.2–2.2, and below the free-electron 5/3 (T14 passed).
- **The surface.** The reflection $|\Gamma(550\,\mathrm{nm})|$ of 34 elemental metals (the 23 of Figure 5 and 11 more), from refractiveindex.info optical constants, is predicted better by the solid's valence-electron density than by the atom's level: median error 0.0855 against 0.0993 (T15 passed; the metal list was fixed in the script). Without the Werner optical files the errors are 0.0807 against 0.0871 (post-hoc).
- **One key.** The pair $(n,Z_{\rm eff})$ beats both the level and the family average only on metallic radius (T20 killed, 1 of 4).

The family average was reported beside the registered comparisons (in T11, T12 and T20) without a pass/kill condition of its own, and the exploratory look had anticipated it.

**Among these predictors:**

- **the family average** did best on resistivity, volume and stiffness;
- **the level line** beat the hydrogen-like radius on bond size, though $(n,Z_{\rm eff})$ did better on metallic radius;
- **the solid's electron density** predicted $|\Gamma(550\,\mathrm{nm})|$ 14% better than the atom's level (7% without the Werner files).

![**Figure 12.** From the atom to the solid. (a) Leave-one-out errors for four solid properties from the level, the peel shape (for two of them), the family average and the pair $(n,Z_{\rm eff})$. The level error for metallic radius is 0.082 here (T20 sample) and 0.087 in (b) (T13 sample). (b) Bond size: the hydrogen-like radius against the level line. (c) Bulk modulus against valence-electron density for the group 1–2 metals, with the free-electron slope 5/3. (d) The surface reflection at 550 nm of 34 metals (the 23 of Figure 5 and 11 more), predicted from the atom's level and from the solid's electron density.](fig_solid_spacing.png)

## 8.6 Resets

| Quantity | Noble gases |
|---|---|
| polarizability | minimum 6/6 |
| first ionization energy | maximum 6/6 |
| no bound anion (neighbours bind one) | 6/6 |
| $\tau_1$ at the next element | the six largest values in the table: Li 2.641, Na 2.219, K 1.986, Rb 1.877, Cs 1.783, Fr 1.705 |
| covalent radius | minimum only 4/6 (fails at Ne, Kr): not a reset quantity |

*Table 4. Noble-gas resets [Exact]. These are textbook facts; the table fixes which quantities carry the reset and which do not.*

## 8.7 The step splits into a shell wall and a screening step

Write each ionization energy in hydrogen-like form, $IE_k=\mathrm{Ry}\,Z_{{\rm eff},k}^2/n_k^2$, where $n_k$ is the highest principal quantum number in the ground configuration of the ion ionized at stage $k$. This defines $Z_{{\rm eff},k}=n_k\sqrt{IE_k/\mathrm{Ry}}$ from the data; nothing is modelled.

**Theorem 8.2 (split of the peel step) [Theorem, elementary].** With $\Delta x=x_{k+1}-x_k$,

$$\tau_k=2\,\Delta\ln Z_{\rm eff}-2\,\Delta\ln n,\qquad \Gamma_k=\Gamma^{\rm scr}_k\oplus\Gamma^{\rm sh}_k,$$

with $\Gamma^{\rm scr}_k=\tanh(\Delta\ln Z_{\rm eff})$, $\Gamma^{\rm sh}_k=\tanh(-\Delta\ln n)$, and $\oplus$ the addition law of §15.2. Inside a shell $\Gamma^{\rm sh}=0$. At a shell wall (any step where the highest $n$ drops to $n-1$, including 4s→3d steps in d-block ions),

$$\Gamma^{\rm sh}=\frac{n^2-(n-1)^2}{n^2+(n-1)^2}=\frac{2n-1}{n^2+(n-1)^2}=\tfrac35,\ \tfrac5{13},\ \tfrac7{25},\ \tfrac9{41},\ \tfrac{11}{61},\ \tfrac{13}{85}\qquad(n=2,\ldots,7).$$

These are the odd leg over the hypotenuse of the Pythagorean triples $\big(2n-1,\ 2n(n-1),\ n^2+(n-1)^2\big)$. The form is Euclid's: $\tanh\ln(p/q)=(p^2-q^2)/(p^2+q^2)$ for any integers $p>q$. So the triples carry no physics beyond the hydrogen-like ratio $(n/(n-1))^2$.

*Proof.*

- By the definition of $Z_{\rm eff}$, $IE_{k+1}/IE_k=(Z_{{\rm eff},k+1}/Z_{{\rm eff},k})^2\,(n_k/n_{k+1})^2$.
- Taking logarithms and halving gives $\tau_k/2=\Delta\ln Z_{\rm eff}-\Delta\ln n$.
- By Theorem 8.1, $\Gamma_k=\tanh(\tau_k/2)$. The hyperbolic tangent of a sum is the $\oplus$-sum of the tangents, which gives the split.
- At a wall, set $z=(n/(n-1))^2$; then $\Gamma^{\rm sh}=(z-1)/(z+1)$. ∎

The split was checked on all 5,714 NIST steps to $Z=110$. It holds to $4\times10^{-16}$, and every wall from $n=2$ to 7 carries exactly its fraction [Exact, `split_theorem_check.py`]. In one step (gadolinium, stage 14) $n$ changes by other than 0 or $-1$.

**What it is.** A bookkeeping identity: $Z_{\rm eff}$ is read off the data. What it adds is a separation computed from the data. The shell part of a reflection is fixed by $n$ alone, and the rest is screening. At lithium's first step, for example, the wall $\Gamma_1=0.867$ is $\tfrac35\oplus0.556$ (Figure 14a).

**What the split shows [Exact, RHYTHM-20].**

- **The shell part carries most of the variation of the step.** The share is $\operatorname{var}(-2\Delta\ln n)/\operatorname{var}(\tau)$. The two parts covary negatively, so the shares do not add to one (Figure 14b).
  - It carries 75% of the variance of $\tau$ over the 3,655 steps to $Z=86$ (exploratory, before registration).
  - It carries 85% over the 2,059 steps of $Z=87$–110 (T01 passed). For $Z\ge87$ this rests on NIST's computed values: 96% of those stage values are theoretical.
  - As explained variance, the shell term alone gives $R^2=0.70$ for $Z\le86$ and 0.59 for $Z=87$–110. With no fitted constant ($\tau$ = shell part plus the median within-shell step) it gives 0.68 and 0.55, and a line fitted on $Z\le86$ predicts $Z=87$–110 with out-of-sample $R^2=0.52$ [Exact, post-hoc, `split_explained.py`].
- **The screening step is not one quantum.**
  - The median within-shell step in $Z_{\rm eff}$, over each element's first three removals, rises with period: 0.85, 0.92, 1.22, 1.33, 1.62 (T02 killed at max/min 1.90).
  - The step in $Z_{\rm eff}/n$ falls instead, from 0.46 to 0.30 (post-hoc), so neither scale is constant.
  - Nor is it twice Slater's same-shell constant (a heuristic comparison): for valence s and p removals the median is 1.16, against the 0.70 registered (T09 killed).
- **Madelung anomalies take a larger first step.** Elements whose ground configuration breaks the filling order (Cr, Cu, Nb, Mo, Ru, Rh, Pd, Ag, Pt, Au) have mean $\tau_1$ 0.854, against 0.713 for the other d-block elements of periods 4–6 (T17 passed). La, also anomalous, sits in the normal group; with Lu in its place the test still passes (0.726).
- **The half-filled p-shell dip fades down the table.** The dip in $IE_1$ (N above O) holds in periods 2–4 and not in 5–6 (T19 killed, 3 of 5). Post-hoc, $IE_1(p^3)-IE_1(p^4)$ falls steadily: 0.916, 0.127, 0.036, −0.401, −1.133 eV.

**Two kinds of wall [Exact, `wall_residue_01.py`].** The shell part of a wall is fixed by $n$ alone. Its screening part is not, and the ladder shows what fixes it.

Take, for each main-group element of rows 2–6, the first wall its peel reaches: the first step at which the highest principal quantum number drops by one. Write the step as $\Gamma=\Gamma^{\rm scr}\oplus\Gamma^{\rm sh}$ and read off the screening residue $x=\Gamma\ominus\Gamma^{\rm sh}=\tanh(\Delta\ln Z_{\rm eff})$, together with the plain jump $\Delta Z_{\rm eff}=Z_{\rm eff}(\text{after})-Z_{\rm eff}(\text{before})$.

Two statements were registered before the run (WALL-RESIDUE-01, Appendix D). First, that $x$ falls across every row from the alkali metal to the noble gas: it does, with rank correlation $-1$ in all five rows, 40 elements of 40 (Figure 13, left). Second, that $\Delta Z_{\rm eff}$ is constant across a row: it is in rows 2 and 3 ($1.02\pm3.6\%$ and $1.56\pm10.4\%$) and it is not in rows 4, 5 and 6, where the spread is 74–106%. The reason is in the data. In row 4 potassium and calcium reach a wall onto a closed p core ($4s\to3p$) and jump by 2.3 and 2.1; gallium through krypton reach a wall onto the filled 3d shell and jump by 0.46 falling to 0.25. The shell part is the same $7/25$ either way, because $n$ drops $4\to3$ either way. The screening part differs five- to ten-fold by what lies under the wall. Rows 5 and 6 repeat it (s-block 2.9 and 3.3; p-block $0.90\to0.59$ and $0.81\to0.39$).

So the first statement is not a separate fact: with $\Delta Z_{\rm eff}$ constant or falling and $Z_{\rm eff}$ rising along the row, $x\approx\Delta Z_{\rm eff}/Z_{\rm eff}$ must fall. What the data carry is the second statement in its corrected form: the wall has one shell part and two screening parts, a p-core kind of order 1–3 that grows down the table (1.10, 1.88, 2.31, 2.89, 3.31 at the alkali metals) and a d-shell kind under 1 that shrinks along the row. This is §8.8's "inner shell of a new kind" read at the wall rather than at $IE_1$, and with a size rather than a sign. That a filled d shell screens the next shell poorly is Slater's rule [Reproduction; Cited: Slater 1930]; the numbers are the ladder's own. Rows 2–5 rest on measured or semi-empirical stages at the wall; the row-6 p-block walls (Po, At, Rn) rest on NIST theoretical stages.

The f shell is not a third kind [Exact, `f_wall_01.py`; registered, killed]. At the $5\to4$ wall the jump onto a 4p core (Rb, Sr) averages 2.75 and onto a filled 4d shell (In–Xe) 0.76. It was registered that the jump onto the filled 4f shell, reached deep in the row-6 ladders, lies between the two in at least four of the six elements Tl–Rn (registered as six of eight; Tl–Rn are six). It lies between them in none: it is negative in all twelve row-6 elements that reach it, $-4.2$ to $-6.7$ (Hf, W, Os, Pt, Au, Hg, Tl–Rn), so the step at that wall is smaller than its shell part $9/41$ alone and the screening part is negative. In a highly charged ion the 4f electrons sit beside the 5s and 5p ones in energy, the $n$-before-$n+1$ filling order of §8.4, and the closure at 60 electrons is weak for the same reason. Eleven of the twelve rest on NIST theoretical stages; tungsten's two are semi-empirical.

![**Figure 13.** Same shell part, two kinds of wall. Left: the screening residue $x$ at the first valence wall against group, rows 2–6, on a log scale; gold, walls onto a closed p core; blue, walls onto a filled d shell. Right: the $Z_{\rm eff}$ jump at the same walls. The shell part is $3/5$, $5/13$, $7/25$, $9/41$, $11/61$ for rows 2–6 and does not appear, because it is the same for both kinds.](fig_two_kind_wall.png)

## 8.8 Down the column and into the next row

**The column rhythm [Exact, RHYTHM-20].** For each group, $\ln IE_k$ is close to linear in period. Fitted on periods 3–5, the line predicts the 32 measured period-6 stages ($k=1$–3) with a median error of 7.5% (T03 passed). It breaks at the bottom of the table:

- **The 5d metals.** At the first stage it misses Ir, Au, Os and Hg by 18–21%. The registered trio's mean miss (Pt 1.5%, Au 19.5%, Hg 17.5%) is 2.28 times the median miss of the others, among which are Ir and Os (T04 killed: the rhythm alone does not carry the 5d metals).
- **Francium and radium.** Fitted on periods 2–6, it misses francium by 0.55 eV and radium by 0.99 eV (T05 killed).
  - The measured columns turn upward at the bottom (post-hoc). Group 1 falls from Li 5.392 to Cs 3.894 eV and rises to Fr 4.073. Group 2 falls to Ba 5.212 and rises to Ra 5.278.
- **Elements 119 and 120.** The same lines give 3.23 eV for element 119 and 3.71 eV for element 120. These are 1.55 and 2.14 eV below the relativistic predictions of 4.784 eV [Cited: arXiv 2509.05509] and 5.851 eV [Cited: Borschevsky et al. 2013] (Figure 14d).

What sets these misses is taken up at the end of this section (Figure 15).

**Superheavy families [Exact, RHYTHM-20].** A nearest-neighbour classifier trained on the peel shape of $Z\le86$ places Rf, Db, Sg and Bh in their groups, and Hs in group 10 instead of 8. Mt and Ds lack the stages needed and were counted as misses (T16 killed, 4 of 7; the registration did not say how missing data count). All 35 input stages are NIST semi-empirical or theoretical.

![**Figure 14.** The split of the peel step, and the column. (a) The exact shell part $\Gamma^{\rm sh}=(2n-1)/(n^2+(n-1)^2)$ against the whole first-step wall $\Gamma_1$ of each alkali metal; the screening part is composed with it by the addition law. (b) Shares of the variance of $\tau$: exploratory for $Z\le86$ and registered for $Z=87$–110. (c) The within-shell screening step by period, in $Z_{\rm eff}$ (registered) and in $Z_{\rm eff}/n$ (post-hoc). (d) Groups 1 and 2: the column line fitted on periods 2–6, against measured Fr and Ra and the relativistic predictions for elements 119 and 120.](fig_split_column.png)

**Where a column line under-predicts: an inner shell of a new kind [Reproduction; post-hoc].** Take a line in $\ln IE_1$ through the two members just above each element, for 22 elements of groups 1, 2 and 8–15 (Figure 15). The line under-predicts in 13 of the 15 steps that slip a filled inner shell of a new kind under the outer electron, and in none of the 7 that do not:

- the first filled d shell, of five orbitals, for Rb, Sr, Ga, Ge and As (+14 to +39%);
- the first filled f shell, of seven orbitals, for Os, Ir, Au, Hg, Tl, Pb, Fr and Ra (+9 to +27%), which include every miss of T04 and T05;
- where the step adds no new kind of shell (K, Ca, Cs, Ba, In, Sn, Sb), the line holds or over-predicts (−2 to −11%).

The sign follows the rule in 20 of 22 cases [Exact, `insertion_rule.py`]. The exceptions are Pt, whose ground configuration changes down the column (Ni $3d^84s^2$, Pd $4d^{10}$, Pt $5d^96s^1$), and Bi, whose $6p$ shell is split by spin–orbit coupling. Pooled over all 22, the misses do not grow with $(Z\alpha)^2$ (correlation 0.03), because the largest (Ga, Ge, As) follow the first filled d shell at small $Z$; within the s-valence groups 1, 2, 11 and 12 the correlation is 0.58. The sign pattern is that of the d-block and lanthanide contractions: a filled d or f shell screens the nucleus poorly, so the electron outside it is held more tightly than the column's trend. For Au, Hg, Fr and Ra the relativistic contraction of the outer s shell contributes substantially, the same effect that sets the colour of gold [Cited: Pyykkö 1988]. The two effects were not separated here; the rule gives the sign, not the size of each miss.

![**Figure 15.** Where the column line misses. (a) Measured $IE_1$ against a line through the two members above, for 22 elements; blue, the step adds the first filled d shell underneath; gold, the first filled f shell; pale, no new kind of inner shell; outlined, the two sign exceptions (Pt, Bi). (b) The same misses against $(Z\alpha)^2$: correlation 0.03 pooled, 0.58 within groups 1, 2, 11 and 12.](fig_insertion.png)

## 8.9 Octaves: the row as a wave, and two cuts of the onion

Arranging the elements by musical octaves has a history:

- Newlands' law of octaves [Cited: Newlands 1865], which predates the quantum explanation of the table;
- W. Russell's *The Universal One* (1926), which appeared alongside it. It set the elements in ten octaves of seven tones, each headed by an inert "master-tone", and described each octave as a wave that contracts to a crest at its fourth tone (Table 5).

Lothar Meyer's atomic-volume curve [Cited: Meyer 1870] had already drawn each row as a wave. The structural claims were tested against the peel and against the solid [Exact; RHYTHM-20, RUSSELL-WAVE and R7, pre-registered; Appendix D].

| Russell (1926) | Where it stands |
|---|---|
| Ten octaves of seven tones, each headed by an inert master-tone ("the inert gas at the beginning of the fifth octave" melts at −271 °C, his figure: helium, which is solid only under pressure) | The rows of the periodic table, relabelled: octave 5 is He–F, octave 6 is Ne–Cl, and so on |
| Hydron (400=), "much lighter" than hydrogen, and luminon (403−) | Neither exists: atomic numbers are whole-number nuclear charges counting from hydrogen = 1 (Moseley 1913–14, with the nuclear atom) |
| "The unknown element (1001+) preceding radium" | Francium (87), identified by Perey in 1939; the gap was already on the table |
| "Ten new elements to each octave" as mid-tones | The transition series; all ten of row 4 were known by 1926 |
| The octave contracts "tone by tone to the fourth tone" | Fails: molar volume, the "atomic volume" of 1926, is smallest at the third tone (T2); covalent and atomic radii are strictly smallest at the fourth tone in no row |
| The master-tone "contains a complete and exact record" of its octave | Not supported as registered (T8 killed, 3 of 4); post-hoc, 18 of 24 signs agree, as isoelectronic sequences imply |
| "The same law" for every octave | The crest recurs in every row, but the two waves' heights move in opposite directions (T5) |

*Table 5. Russell's scheme as read: the first 42% of the text of The Universal One, whole-book searches for two words and two full pages. Quotes come via a text-extraction tool and were not checked against page images. His later books were not read. The right-hand column combines standard history, cited from knowledge, with this paper's tests (T2, T5, T8).*

**Fixed octaves fail.** These are generic schemes (T07, T18); Russell's own chart was not encoded.

- A fixed octave of eight places every main-group element correctly from lithium to calcium, and none after it (T07 killed).
- Nine equal octaves, or octaves of eight, predict $\ln IE_1$ two to three times worse than the quantum periods (0.125 and 0.157 against 0.052; T18 killed).
- **What survives is the swing.** The alkali-to-noble swing in $IE_1$ falls to about 0.81 of the row before, with ratios 0.657, 0.909, 0.823 and 0.862 (T08 passed).

**The row as a wave in atomization enthalpy (Figure 16).** These results use the atomization enthalpy: the energy to take an element from its standard state to free atoms.

- For N, O, F and Cl it is half the bond energy of the diatomic molecule, with no solid involved.
- For Br, I, P, S and Se it is mostly the covalent bonds within molecules or chains.
- **Data.** Atomization enthalpy and melting point are from mendeleev 1.3.0; molar volume is from the pymatgen 2024.8.9 table.

- **The crest.** It sits mid-octave in rows 2–3 (C, Si), and in the first half of the transition-metal series in rows 4–6 (V, Nb, W) (T1 passed; partly seen before registration). The test is weak: the crest zone holds 13 of the 17 elements in rows 4–5.
- **One wave or two.** One wave per row predicts with 2.2 times the error of a main-group octave plus a separate transition-metal insert: 130 against 59 kJ/mol (T4 killed). The insert's crest is Friedel's d-band picture [Cited: Friedel 1969].
- **The two heights.** They move in opposite directions: the main-group octave falls from 521 to 208 kJ/mol down the table, while the insert rises from 505 to 865 (T5 passed; partly seen before registration).
- **The shape.** The fitted one-height parabola loses to interpolation between neighbours (T3 and T7 killed). Post-hoc, on atomization enthalpy it wins on the main-group elements (27.5 against 47.5 kJ/mol) and loses on the insert (91.5 against 47.7). On melting point it loses on both (244.6 against 223.3 K; 288.7 against 180.5 K).
- **Russell's contraction to the fourth tone fails.** Molar volume is smallest at the third tone: B, Al, Ga, In and Tl, with row 2 taking graphite for carbon (T2 killed, 0 of 5; with diamond, row 2 falls through carbon, making 1 of 5). In 1926 "atomic volume" meant atomic weight over density [Cited: Meyer 1870], the molar volume tested. On atom-size readings the octave contracts past the fourth tone: the smallest covalent radius falls at the sixth or seventh tone in rows 2–5 (Tl and Pb tie in row 6), and atomic radii are strictly smallest at the fourth tone in no row [Exact, post-hoc, `russell_volume_readings.py`].

**A candidate: the row's end-to-end swing tracks its height [post-hoc].** The fitted main-group height $H_p$ is proportional to the free atom's swing across the row:

$$H_p\approx c\,\big(IE_1^{\rm noble}-IE_1^{\rm alkali}\big),\qquad c=32.19\ \mathrm{kJ\,mol^{-1}\,eV^{-1}}\ \ (0.334\ \text{with}\ H_p\ \text{in eV per atom}).$$

- **The ratios.** Expressed in eV per atom per eV of swing the constant is 0.3336, within 0.1% of one third; no reason for a third is known here, and it was found after the heights were seen. For rows 2–6 the ratios are 32.2, 32.6, 31.6, 33.3 and 30.3 kJ/mol per eV: a coefficient of variation of 3%, with no row off by more than 6%.
- **Held out one row at a time**, the constant fitted on the other four predicts each row's height within 6.5% (−0.4, −1.5, +2.1, −3.8 and +6.5% for rows 2–6). The other atom-side scales tried have largest held-out misses of 18.5–50% [Exact, post-hoc, `row_loro.py`].
- **One constant.** It replaces the five fitted heights with no loss (25.9 against 27.5 kJ/mol; S3, same data), and it beats the family average (43.8; post-hoc).
- **A second compilation.** NIST-JANAF tabulates every gas atom of rows 2 and 3. With its 298.15 K enthalpies the two fitted heights move by −0.21% and −0.10% (the largest element change is boron's, 5 kJ/mol), and the constant predicts them within +0.07% and −1.05% [Exact, post-hoc, `rows_janaf.py`; the fourteen JANAF values are a secondary transcription, and the script names the JANAF table of each]. JANAF evaluates largely the same historical measurements as the compilation used, so this checks the compilation, not the relation. Rows 4–6 need atoms JANAF does not tabulate.
- **In the reflection coordinate of Theorem 8.1**, applied to the two end values, the swing can be written

  $$IE_1^{\rm noble}-IE_1^{\rm alkali}=\big(IE_1^{\rm noble}+IE_1^{\rm alkali}\big)\,\Gamma_{\rm row},\qquad \Gamma_{\rm row}=\tanh\!\big(\tfrac12\ln(IE_1^{\rm noble}/IE_1^{\rm alkali})\big).$$

  This is an identity for any two positive numbers, so it adds no evidence. As a reading, not a result, it treats the row as one impedance step from its first element to its closing wall. Along the row the neutral $IE_1$ is not monotone, so the row's own steps are not all on the positive radius.

In the language of this paper it is a candidate boundary-to-interior relation: two values at a row's ends track the height of the whole row's atomization enthalpy. It has not been tested independently. What is known:

- **Other properties.** The same ratio for melting point and bulk modulus fails its registered bound, with coefficients of variation 0.163 and 0.475 (S1 and S2 killed).
- **The insert and hydrogen.** It does not carry to the transition-metal insert (ratios 178, 264 and 178 against $IE_1(\text{group }12)-IE_1(\text{group }3)$), nor to hydrogen (354 kJ/mol predicted, 218 tabulated) (post-hoc).
- **Row 7.** With oganesson's predicted $IE_1$ [Cited: Guo et al. 2021] it forecasts a main-group height of 155 kJ/mol. The registered check needed francium and radium. Francium has no tabulated value, so the check could not be made. The forecast for radium, 116 kJ/mol, lies 27% below the tabulated 159, inside the registered tolerance of 36% (R7).
- **Prior art.** Harrison's tight-binding theory of sp-bonded solids [Cited: Harrison 1980] ties cohesion to atomic s and p term values. In his own later statement of it [Cited: Harrison 1989] the cohesion of an alkali halide per atom pair equals the gap between the alkali s and the halogen p term values, an empirical rule he states as such. That is the nearest prior art: a per-compound relation between two atomic term values. The candidate here is a per-row relation between the main-group height of the atomization enthalpy and the free atom's swing in $IE_1$ from alkali metal to noble gas, with the one-third constant. The 1980 monograph was not read at source.

**Two cuts of one onion (Figure 17).** Russell's master-tone "contains a complete and exact record of every effect of motion within its octave". The onion of Figure 8 gives this claim one testable reading:

- a row's neutral atoms take their first steps along the diagonal edge;
- its noble gas, peeled, runs along a horizontal line;
- each column is an isoelectronic sequence, so the two cuts meet the same electron counts.

Whether the two cuts have the same shape was registered. The second differences of $\ln IE$ along them agree in sign at 3 of the 4 points where all six values are measured (T8 killed; 80% was needed). Post-hoc, with every NIST grade, they agree at 18 of 24.

- **Where they differ.** Four of the six misses sit at the O-like position, where the neutral atoms' half-filled dip is too weak in the ions to change sign. Three of those four rest on semi-empirical ladder values. A fifth miss, at the iodine position, has a neutral-side value of +0.001, so its sign means nothing.
- **What they share.** Shell structure, as isoelectronic sequences imply; they do not share the dip.
- **Which gas.** The registered test compared each row with the noble gas that closes it. Russell's master-tone heads the next octave instead. His placement cannot be tested this way: a noble gas's ions reach only electron counts below its own, so helium cannot reach lithium to fluorine.

![**Figure 16.** Rows as waves. (a) Atomization enthalpy across each row, with one fitted height for the main-group octave (solid) and one for the transition-metal insert (dashed, forced to zero at group 12); the crest element of each row is named. (b) The two fitted heights by row. (c) The main-group height against the free atom's swing $IE_1(\text{noble gas})-IE_1(\text{alkali})$, with the one-constant line and the row-7 forecast (post-hoc; open). (d) A fixed octave of eight and equal octaves against the quantum periods.](fig_row_waves.png)

![**Figure 17.** Two cuts of one onion. (a) The onion of Figure 8 to $Z=56$: each row's neutral atoms take their first steps on the diagonal edge, and its noble gas peeled runs along a horizontal line; dotted lines join equal electron counts. (b) Second differences of $\ln IE$ along the two cuts, with every NIST grade (post-hoc); the gold triangles mark the four all-measured points of the registered test.](fig_two_cuts.png)

# 9. The refraction layer: a Snell test that failed

A path through a layered medium conserves $n\sin\theta$, and it turns where $g_\parallel<C^2$. This raised the hypothesis that a short peel "misses" a layer because a geometric path turns before reaching it.

The test was **pre-registered**. The orbital-subspace geometry was built from Slater-rule orbitals, with no ionization energies: fixed-rank active space $\{(n-1)d,ns,np\}$, principal angles between neighbouring ions, and a metric on the $(Z,q)$ lattice. Two filling rules were used. Paths were launched along the isoelectronic direction; a pure-peel launch has $C=0$ and cannot turn.

**Results [Exact]:**

- **Turning set.** The turning set is no better than the "outer electrons > window" rule: 1 hit, 9 false and 5 missed, against the rule's 6 hits.
- **Confusion labels.** 0 of 6 matched ($p=1$). The geometry places Re through Hg near their **true** groups, so it does not share the short window's confusion.
- **Deep ridges.** The Slater geometry is flat in deep ions and cannot order 28 above 18.
- **Refraction versus reflection.** The geometric step size correlates with the tabulated reflection $\Gamma_k$ at 0.61–0.68, which beats a filling-only control (0.31–0.46). After smooth trends in charge, depth and electrons remaining are removed, the correlation is 0.02–0.03.

**Refraction and reflection are distinct layers.** They share a global trend, not step-by-step structure. The short-window failure is a resolution failure, not a refraction barrier. The mechanism itself remains open for relativistic self-consistent orbitals, whose charge-dependent ordering is exactly what the deep ridges need. Two places where a refraction reading might apply are the column misses of §8.8, where a poorly screening inner shell changes what the outer electron sees, and the nuclear stability gaps of §15.4, where a boundary stops holding. Neither was tested here (§17).

---

# Part III — Knot layers: VOTKP

# 10. VOTKP as a vector

The paper's name is its object: VOTKP, the *vector of traits kept under peeling*. For a knot $K$ carrying a field $\Psi$ it is

$$\operatorname{VOTKP}(K,\Psi)=\big(\mathcal T(K),\ \mathcal L(\Psi|K),\ \mathcal G(K),\ \mathcal E(\Psi)\big).$$

The four layers are:

- $\mathcal T$, the topological fingerprint (HOMFLY, Alexander, Jones and their colourings);
- $\mathcal L$, field loading (Hopf charge, numerator data);
- $\mathcal G$, the geometric record appropriate to the knot's class;
- $\mathcal E$, the realization cost and response.

The layers are not collapsed into one scalar. The knot state record at peel stage $s$ is

$$\mathfrak K_s=(P_s,\Delta_s,V_s,Q_s,\tau_s,A_s,\mathrm{Vol}_s,E_s,R_s),$$

with $\Delta\mathfrak K_s$ its change.

Permanent distinctions:

- crossing number $\neq$ atomic number $\neq$ colour $N$;
- Alexander polynomial $\neq$ A-polynomial;
- HOMFLY change $\neq$ energy;
- Hopf charge $\neq$ knot type;
- hyperbolic volume $\neq$ material volume.

# 11. The topological layer

## 11.1 Engines

**HOMFLY** is computed from the Hecke algebra with the Ocneanu trace on closed braids, in the convention

$$v^{-1}P(L_+)-vP(L_-)=zP(L_0),\qquad P(\bigcirc)=1.$$

It is calibrated by the skein relation to $10^{-15}$, the torus-knot Jones formula to $10^{-14}$, and the Burau Alexander polynomial up to units [Exact].

**Coloured Jones** $J_N$ is computed from the $U_q(\mathfrak{sl}_2)$ R-matrix on $V_N$, with the quantum trace and framing removed. Checks [Exact]:

- braid relation to $10^{-15}$ and a scalar twist;
- Markov invariance to $10^{-14}$;
- $J_2$ equal to Jones with $t=q^2$;
- $J_2,J_3,J_4(4_1)$ equal to Habiro's formula to $10^{-14}$.

Reference values [Exact]:

$$P(4_1)=v^2-1-z^2+v^{-2},\qquad P(3_1)=2v^2-v^4+v^2z^2,$$

$$P(8_{19})=v^{10}-v^8(z^4+5z^2+5)+v^6(z^6+6z^4+10z^2+5),$$

with $\Delta(8_{19})=t^3-t^2+1-t^{-2}+t^{-3}$ and $V(8_{19})=t^3+t^5-t^8$.

## 11.2 HOMFLY first adds separating power at thirteen crossings

All prime knots and mirrors were scanned:

- 250 knots through 10 crossings;
- 548 of the 552 knots at 11 crossings;
- 2075 of the 2176 knots at 12 crossings.

The remaining 105 exceed the engine's braid-index limit and are listed in the scripts. **No pair has equal Alexander and Jones but different HOMFLY, within or across crossing numbers** [Exact].

**The census through 13 crossings [Exact].** The KnotInfo tables list HOMFLY, Jones and Alexander polynomials for all 12,965 prime knots through 13 crossings [Cited: KnotInfo 2026.9.1]. We checked them before use:

- For every knot, the listed HOMFLY specializes to the listed Jones and Alexander polynomials.
- Our own Hecke-algebra engine reproduces the listed HOMFLY for every knot used below.

On these tables the census confirms that there are no such pairs through 12 crossings, and finds the first examples at 13. **Nineteen pairs of 13-crossing knots have equal Alexander and Jones polynomials but different HOMFLY** (Figure 18):

- 18 knots are involved;
- 12 of the pairs have Alexander polynomial 1;
- every pair differs in volume.

This fits the census to 15 crossings [Cited: Dłotko, Gurnari, Sazdanovic 2025], in which HOMFLY is unique for 53.7% of knots against 53.4% for Alexander + Jones. Through 12 crossings HOMFLY's value is as a two-variable peel response and as the object that unites Alexander and Jones. From 13 crossings it also classifies.

![**Figure 18.** The HOMFLY coefficients of $13n_{3871}$ and $13n_{65}$. The two knots share their Jones polynomial and have Alexander polynomial 1, but their HOMFLY polynomials differ in the cells outlined in gold. No such pair exists through 12 crossings; at 13 there are 19.](fig_homfly13.png)

## 11.3 Skein and band peels

Each triple satisfies the skein relation identically [Exact].

- $4_1\to$ unknot: $\delta P=-v^2+2+z^2-v^{-2}$, $\delta\Delta=t-2+t^{-1}$, $\delta V=-t^2+t+t^{-1}-t^{-2}$.
- $8_{19}\to5_1$ by one crossing change: the Alexander polynomial becomes $t^2-t+1-t^{-1}+t^{-2}$, dropping genus from 3 to 2.
- Smoothing a crossing is a band move to a two-component link: trefoil $\to$ Hopf link, and $8_{19}\to$ a link whose HOMFLY carries $1/z$.

A band move is an elementary (saddle) cobordism, and a crossing change is realized by two saddles. The polynomials describe the knot before and after, while Khovanov homology also assigns a map to the cobordism itself [Cited: Clark, Morrison, Walker 2009]. It is therefore the natural record for a peel taken as a transformation rather than as a pair of states. This paper uses its groups; the maps of band peels are open (§17).

## 11.4 The categorified rung

Knot Floer homology categorifies the Alexander polynomial, and Khovanov homology categorifies the Jones polynomial. We asked whether these groups separate the pairs that HOMFLY, Alexander and Jones cannot (CAT-01, pre-registered).

KnotInfo lists four groups for all knots through 13 crossings: reduced rational, odd rational and integral Khovanov homology, and knot Floer homology. A pair counts as separated only if it differs under every chirality that matches its polynomials.

Through 12 crossings the tables give 354 blind pairs [Exact]:

- the 285 pairs of our own scans, every one recovered;
- 5 pairs through 10 crossings (Table 7);
- 63 pairs across crossing numbers;
- 1 pair involving a knot beyond our engine.

| blind pairs | through 12 crossings | separated by Kh or HFK | through 13 crossings | separated by Kh or HFK |
|---|---:|---:|---:|---:|
| volume differs | 253 | 20 | 1,960 | 183 |
| equal volume | 101 | 11 (HFK only) | 1,125 | 185 (HFK only) |

The registered claim was that the categorified record separates every volume-different pair. It is killed: 233 of 253 stay blind through 12 crossings.

**Why [Cited: Lee 2002; Ozsváth & Szabó 2003; Manolescu & Ozsváth 2008; checked on the data].** Call a knot thin when all its generators lie on one diagonal $\delta=q/2-t$ (Khovanov) and $m-a$ constant (knot Floer).

- On one diagonal each quantum grading occupies a single homological grading.
- The graded Euler characteristic then fixes every rank.
- So a thin knot's groups are determined by its Jones and Alexander polynomials together with the diagonal.
- For alternating knots, Khovanov homology is fixed by Jones and the signature [Lee 2002] and knot Floer homology by Alexander and the signature [Ozsváth & Szabó 2003]. Quasi-alternating knots are thin with the diagonal set by the signature [Manolescu & Ozsváth 2008].
- In the tables, all 11,283 thin knots through 13 crossings satisfy $\delta=-\sigma/2$ and $m-a=\sigma/2$ [Exact].

The data follow this without exception (Figure 19):

- Of 2,525 thin, same-signature blind pairs through 13 crossings, none are separated.
- Every separation comes from a signature difference (84 pairs, all separated) or from a knot that is thick.
- Equal volume is necessary for mutants but not sufficient, so the equal-volume pairs are mutant candidates. On them even and odd Khovanov homology never separate a pair, consistent with mutation invariance over $\mathbb F_2$ and of odd Khovanov homology [Cited: Wehrli 2009; Bloom 2009]. Knot Floer homology separates 185, all through thick knots.

The ladder therefore has two kinds of rung:

- colour, $J_3\to J_4$, resolved every volume-different pair it could reach (§13.4);
- categorification adds only signature and thickness.

![**Figure 19.** Every HOMFLY-Alexander-Jones-blind pair, split by signature and thinness. Hatched: separated by Khovanov or knot Floer homology. Pairs of thin knots with equal signature are never separated; every separation comes from a signature difference or a thick knot.](fig_categorified.png)

## 11.5 The signature function: walls, parity and one window

Categorification added the classical signature $\sigma=\sigma_{-1}$. The Levine–Tristram signature $\sigma_\omega$, the signature of the Hermitian form $H(\omega)=(1-\omega)V+(1-\bar\omega)V^{\mathsf T}$ for a Seifert matrix $V$ and $\omega=e^{i\pi t}$ on the unit circle, is the whole family of which $\sigma$ is one value [Cited: Levine 1969; Tristram 1969]. It is a peel coordinate of its own: sweep the phase and record where the form changes. We asked what it adds (ADM-01, pre-registered).

**Walls are Alexander roots [Exact; Reproduction].** KnotInfo lists $\sigma_\omega$ for all 12,965 prime knots through 13 crossings as entries (root; value left of, at and right of the root; nullity). All 17,360 entries sit at roots of the Alexander polynomial on the unit circle, and every such root (upper half-circle, $0<t<1$) has an entry. Factoring each Alexander polynomial over $\mathbb Z$ gives the multiplicity of every root:

| root multiplicity | entries | no change | change ±2 | change ±4 |
|---|---:|---:|---:|---:|
| 1 | 16,656 | 0 | 16,656 | 0 |
| 2 | 575 | 494 | 0 | 81 |
| 3 | 98 | 0 | 98 | 0 |
| 4 | 23 | 19 | 0 | 4 |
| 5 | 8 | 0 | 8 | 0 |

*Table 6. Change of $\sigma_\omega$ across each root, by multiplicity [Exact]. KnotInfo's third field is the nullity of $H$ at the root; it matches the computed nullity in all 17,360 entries.*

**Proposition 11.1 (parity at a wall) [Theorem, elementary].** Across a root of multiplicity $m$, half the change in $\sigma_\omega$ has the parity of $m$; at a simple root the change is exactly $\pm2$. Proof in Appendix A.12.

Every entry obeys it. Every root of odd multiplicity is a wall; a root of even multiplicity may or may not be, and 513 of them change nothing (Figure 20, left).

**Torus knots carry the most [Exact, census].** At every crossing number through 13 that has a torus knot (3, 5, 7, 8, 9, 10, 11, 13), the torus knot is the unique maximizer of both $|\sigma|$ and $\max_\omega|\sigma_\omega|$. At 12 crossings, which has none, 34 knots tie at 8.

**One window separates a pair the listed invariants cannot [Exact].** Of the 2,525 thin, same-signature blind pairs of §11.4, the signature function separates exactly one: $13a_{3542}$ and the mirror of $13a_{4018}$. The two share HOMFLY, Alexander, Jones, reduced, odd and integral Khovanov homology, knot Floer homology and classical signature 0. On the window $t\in(0.4388,0.4609)$, between two simple Alexander roots, one has $\sigma_\omega=-2$ and the other $+2$ (Figure 20, right). Their volumes differ, 22.6445 against 22.6783.

The separation is certified in exact arithmetic. At the rational points $\omega_s=((1-s^2)+2is)/(1+s^2)$ of the unit circle, $H$ has Gaussian-rational entries, so its characteristic polynomial has rational coefficients and only real roots, and Descartes' rule of signs counts its positive and negative eigenvalues exactly.

- The Seifert matrices come from two independent sources: KnotInfo's listed matrices, and the Seifert matrices of the knots' braid closures.
- From both sources, both knots have $\sigma=0$ at $s=\tfrac45$ ($t=0.4296$) and at $s=\tfrac9{10}$ ($t=0.4665$).
- At $s=\tfrac67$ ($t=0.4511$) both knots have $|\sigma|=2$ with the same sign, and the nullity is 0 at all three points.
- The mirror reverses the sign, so the pair differs there by exactly 4.

**Chirality [Exact].** Inverting the braid ($\beta\to\beta^{-1}$: reverse the word and invert each crossing), or negating every generator, gives the mirror image, and $\sigma_\omega\to-\sigma_\omega$ at 2000 of 2000 points on both knots. Reversing the order of the crossings without inverting them changes nothing. Of the 85 blind pairs that $\sigma_\omega$ separates, 30 are pure chirality flips: every listed invariant pairs one knot with the other's mirror, while $\sigma_\omega$ pairs it with the knot itself.

- In 29 of these flips the classical signature is nonzero, so Khovanov and knot Floer homology see the flip too.
- The 13-crossing pair is the only one where the flip is confined to a window between two walls.

![**Figure 20.** Left: the change of the Levine–Tristram signature across each of the 17,360 unit-circle Alexander roots of the prime knots through 13 crossings, by root multiplicity. Every simple root changes it by ±2; zero changes occur only at even multiplicity. Right: the signature functions of $13a_{3542}$ (gold) and of the mirror of $13a_{4018}$ (blue), which share HOMFLY, Jones, Alexander, Khovanov and knot Floer homology. They differ only on the shaded window. Dots: the exact values at three rational points of the unit circle.](fig_signature_window.png)

# 12. The field-loading layer

On $|z|^2+|w|^2=1$,

$$W=\frac{z^\alpha w^\beta}{z^p+w^q},$$

whose denominator zero set is $T(p,q)$ [Theorem, Milnor]. The Hopf charge $Q=\alpha q+\beta p$ is the number of preimages of a generic value, confirmed by exact elimination in eight cases [Exact]:

- on $T(3,4)$: $(1,1),(1,2),(2,1),(1,3),(3,1)\to7,10,11,13,15$;
- on $T(2,3)$: $5$ and $8$;
- on $T(2,5)$: $7$.

**Same knot, different loading** (Figure 21, right). Also, different knots can carry the same charge ($T(2,5)$ and $T(3,4)$ both at 7).

**Energy couples the layers after relaxation [Cited: Sutcliffe 2007].** The relaxed Skyrme–Faddeev energies rise with $Q$ in each fixed-knot family; for $T(3,4)$ they are 7.857, 8.272 and 8.761 at $Q=12,13,14$. $T(3,4)$ survives relaxation only from $Q=12$; lower-charge $T(3,4)$ initial maps relax into links. The layers are independent for the initial map but coupled once energy is minimized.

**Physical field knots now exist:**

- chiral-nematic vortex knots fuse and fission while the Hopf index persists [Cited: Hall, Tai, Kauffman, Smalyukh 2026];
- laser pulses write $H=-1$ hopfions in FeGe [Cited: Chen … Zheng 2026];
- spin-orbit torque splits high-$H$ hopfions into lower-$H$ ones [Cited: Kasai, Okumura, Motome 2026], a loading peel that changes topology.

![**Figure 21.** Two exact witnesses that VOTKP is a vector. Left: five pairs of distinct knots with identical HOMFLY, Alexander and Jones, separated by volume. Right: one knot, T(3,4), carrying five Hopf charges.](fig_layers.png)

# 13. The geometric layer

## 13.1 Volume by class

Hyperbolic knots carry $\operatorname{Vol}(S^3\setminus K)$. Torus knots are Seifert-fibred: SnapPy returns 0 for $3_1$, $5_1$ and $8_{19}$, and their geometric record is peripheral and representation data [Exact]. Physical tube volume is a different object and needs a scale.

## 13.2 Same fingerprint, different geometry

| Pair | Volume | Volume |
|---|---:|---:|
| $5_1$ / $10_{132}$ | 0 (torus) | 4.056860224 |
| $8_8$ / $10_{129}$ | 7.801341224 | 8.901516637 |
| $8_{16}$ / $10_{156}$ | 10.579021917 | 11.163390642 |
| $10_{25}$ / $10_{56}$ | 11.875779604 | 12.398802156 |
| $10_{40}$ / $10_{103}$ | 12.888740330 | 13.874789570 |

*Table 7. Pairs identical on HOMFLY, Alexander and Jones through ten crossings [Exact]. The Perko pair $10_{161}/10_{162}$ is one knot.*

At 11 and 12 crossings the same test gives 285 blind pairs [Exact] (Figure 21, left, shows the five through ten crossings):

- 101 have equal volume and behave like mutants (colour and volume are both blind to mutation);
- 124 have different volume and are computable;
- the rest exceed the engine.

## 13.3 Colour as the bridge from topology to geometry

The adjoint Jones polynomial at one phase predicts volume [Cited: Hughes, Jejjala, Ramadevi, Roy, Singh, arXiv 2502.18575]:

$$\mathrm{Vol}\approx3.25\ln\big(|J_3(e^{8\pi i/15})|+36.97\big)-1.72,$$

with 1.21% error over 177,316 knots to 15 crossings. The ordinary Jones polynomial works similarly at $e^{3\pi i/4}$ and $e^{4\pi i/5}$ [Cited: Craven, Jejjala, Kar, JHEP 2021].

**Reproduction on an independent engine [Exact].**

- Their frozen formula applied to our $|J_3|$ gives 3.6% error on 12-crossing knots, which confirms the two engines agree where their fit applies.
- On small knots it fails (35% error at $\le10$ crossings), because the $+36.97$ offset is tuned to large ones.
- The offset-free line $\mathrm{Vol}=2.979\ln|J_3|-0.658$ was fitted on the 205 hyperbolic knots through 10 crossings (mean error 4.9%). Frozen, it predicts 60 unseen 11-crossing knots to 2.85% and 40 unseen 12-crossing knots to 2.94% (drawn at random among hyperbolic knots whose SnapPy braid words have at most six strands; none reached the 150 s evaluation limit), with rank correlation 0.99 (Figure 22).
- A phase scan finds the colour tracking volume only in a window $1.46$–$2.42$ rad, with $8\pi/15$ best. Read as $q$ instead of $t$, the same phase fails.
- On the five blind pairs of Table 7, $|J_3|$ separates all five in the order of their volumes.

![**Figure 22.** Left: volume against ln|J₃| at t = e^{8πi/15}; the line was fitted on knots to ten crossings only, and the gold diamonds (11) and cream triangles (12) were predicted without refitting. Right: rank correlation with volume as the phase moves.](fig_colour_volume.png)

## 13.4 The colour ladder

Colour 3 is not the end of the ladder. Among the 124 computable volume-different blind pairs at 11 and 12 crossings, **21 are identical on $J_2$ and $J_3$ as Laurent polynomials**: 14 directly and 7 after mirroring one knot of the pair, the convention of the census. Two are at 11 crossings: K11a196/K11a216 (volumes 17.2855 and 17.2795) and K11n4/K11n21 (12.5531 and 12.4680). Nineteen are at 12 crossings. **The 4-coloured Jones separates all 21** (Figure 6, right).

**The certificate [Exact, `certify_ladder.py`].**

- $J_2$ and $J_3$ were computed as integer Laurent polynomials in $s=q^{1/2}$ (25 to 37 terms for $J_3$), from the same $U_q(\mathfrak{sl}_2)$ state sum as the floating-point engine, in integer arithmetic with an overflow guard. The basis is rescaled so every R-matrix entry is a Laurent polynomial; the trace does not change.
- Two integer polynomials are equal exactly when their coefficient lists are, so equal lists are a proof of identity.
- The exact engine agrees with the floating-point one to $3\times10^{-13}$ or better on five test knots, and equals Habiro's closed formula for the figure-eight knot at colours 2, 3 and 4 (`exact_validate.py`).
- For $J_4$, equal polynomials give equal residues at every point. At $s=3$, modulo $p=2^{31}-1$, the residues differ in all 21 pairs, for the second knot and for its mirror, which certifies the difference. The modular evaluator agrees with the exact $J_2$, $J_3$ and $J_4$ on the test knots (`certify_ladder_selftest.py`).

Knot Atlas lists K11n4/K11n21 and K11a196/K11a216 as sharing Alexander, Jones and HOMFLY. No published statement of their colour-3 blindness was found. Non-mutant pairs sharing **every** coloured Jones polynomial, with equal volume, are known at 14–15 crossings [Cited: Stoimenow–Tanaka].

The colour ladder on knots and the depth ladder on atoms (§8.3) are the same pattern. **Failure at one resolution was resolved at the next, not taken as the end of the idea.**

## 13.5 The A-polynomial volume

On $A_K(M,L)=0$ the geometric form is

$$\omega=\log|L|\,d\arg M-\log|M|\,d\arg L$$

[Cited: Cooper–Culler–Gillet–Long–Shalen].

- **Figure-eight [Exact].** Along $|M|=1$ from the complete structure to $\theta=\pi/3$, $2\int_0^{\pi/3}\log|L(\theta)|\,d\theta=2.0298832128193074$, against SnapPy's $2.029883212819307$. The Mahler measure gives $\pi m(A_{4_1})=\mathrm{Vol}(4_1)$.
- **$5_2$ [Exact].** $A_{5_2}$ was verified to vanish at SnapPy holonomies at three generic Dehn fillings ($|A|<4\times10^{-14}$). Then $\pi m(A_{5_2})=2.82812208843$ against $\mathrm{Vol}(5_2)=2.82812208833$. These are Boyd–Rodriguez-Villegas cases, reproduced here [Cited].
- **Torus control [Theorem].** On a branch $L=\epsilon M^{-k}$ with $|\epsilon|=1$, $\omega=0$ identically. The potential vanishes while topology and loading do not.
- **Where the curve meets $L=1$ [Exact, three knots].** In $u=M^2$, exact factorization gives
  - $A_{3_1}(1,M)\propto(u+1)\,\Delta_{3_1}(u)$;
  - $A_{4_1}(1,M)\propto(u+1)^2\,\Delta_{4_1}(u)$;
  - $A_{5_2}(1,M)\propto u\,(u+1)^3\,\Delta_{5_2}(u)$.

  The non-abelian curve meets the abelian line $L=1$ at the Alexander roots, which are the walls of §11.5 when they lie on the unit circle. It also meets it at $u=-1$, where $\Delta(-1)\neq0$ and the signature does not change. Meeting $L=1$ is therefore not by itself a wall. The general statement needs hypotheses not established here.

## 13.6 The loop expansion

The Melvin–Morton–Rozansky expansion writes the coloured Jones function around the Alexander polynomial. Its leading term is $1/\Delta$, conjectured by Melvin and Morton and proved by Bar-Natan and Garoufalidis, and Rozansky proved that every later numerator $P_n$ is a Laurent polynomial with integer coefficients [Cited: Melvin & Morton 1995; Bar-Natan & Garoufalidis 1996; Rozansky 1998].

$$J_N(e^h)=\sum_n\frac{P_n(t)}{\Delta(t)^{2n+1}}h^n,\qquad t=e^{Nh}.$$

Richardson extrapolation over $N=40$–$140$ at 80 digits, inside the convergence region, gives [Exact]:

- $P_1(4_1)=0$;
- $P_1(3_1)=-t^{-2}+2t^{-1}-2+2t-t^2=-t^{-2}(t^2+1)(t-1)^2$, with integer coefficients as Rozansky's theorem requires (residual $5\times10^{-13}$) [Cited: Rozansky 1998].

The leading term reproduces $1/\Delta$ for $4_1$ with error $\propto N^{-2}$.

## 13.7 Representation windows of the meridian phase

The A-polynomial records representations along the boundary torus. Fix the phase of the meridian: an SU(2) representation sends each meridian to $\cos2\pi\alpha+\sin2\pi\alpha\,\mathbf u$ with $\mathbf u$ a unit vector. As $\alpha$ is swept, irreducible representations appear and disappear; their signed count changes only at the walls of §11.5, with $\omega=e^{4\pi i\alpha}$, while unsigned pairs can also be born between walls. Their signed count equals $\sigma_\omega/2$, under orientation and genericity conditions [Cited: Lin 1992; Herald 1997].

We call an interval between walls on which $\sigma_\omega\neq0$ a **window**. It is an interval of nonzero signed count, not the lifetime of one representation. In the programme's own vocabulary it is the Dirac-time window of the meridian phase.

The representations were counted numerically (TIME-01, pre-registered) by the following procedure:

- act on quaternion generators with the closed-braid knot group;
- solve by least squares from many starts;
- fix the gauge and remove duplicates;
- keep only irreducible solutions.

Unsigned numerical counts cannot prove the signed relation, and more starts cannot certify a complete count. The counts below are used only where they are consistent.

- **Torus knots [Exact].** For $3_1$, $5_1$ and $8_{19}=T(3,4)$ every representation carries the same sign, so the count should equal $|\sigma_\omega|/2$. It does at 135 of 135 grid points (Figure 23, left).
  - The trefoil has one arc, $\tfrac1{12}<\alpha<\tfrac5{12}$, on which $L=-M^{-6}$ meets $L=1$ at both ends.
  - $8_{19}$ steps $0\to1\to2\to3\to2\to1\to0$ at its six walls.
- **The 13-crossing window [Exact].** The pair of §11.5 has walls at $\alpha=0.10971$ and $0.11522$.
  - Each knot has one irreducible representation found in most of the window (three near its upper end, where a further pair is born) and none below it, confirmed with 400 starts at $\alpha=0.108$.
  - Above $\alpha\approx0.117$ the count changes parity where there is no wall. A complete count cannot do that, so those counts are not used.
- **Longitudes [Exact, numerical].** The longitude of a representation turns about the meridian's axis by an angle $\theta$, and $(\alpha,\theta)$ is a point of the A-polynomial curve. The computation reproduces the verified A-polynomials of $3_1$, $4_1$ and $5_2$ to $3\times10^{-15}$.
  - In the window, each knot's arc starts at $L=1$ on the lower wall and continues past the upper wall.
  - At the upper wall a second arc is born from $L=1$ with $\theta$ of the other sign, and the window lies between these two births (Figure 23, right).

Refined to 60 digits at $\alpha=0.11247$, the longitude angles are

$$\theta/2\pi=-0.0145345761398\ \ (13a_{3542}),\qquad \theta/2\pi=-0.0171688847270\ \ (13a_{4018}).$$

The residuals are below $10^{-57}$, and the Jacobians have full rank (smallest singular values 0.044 and 0.151).

The mirror of $13a_{4018}$, the knot that shares the listed invariants, has $\theta/2\pi=+0.0171688847270$. Inside the window the pair therefore differs in the sign of $\theta$ and in its rate, mid-window $d(\theta/2\pi)/d\alpha\approx-4.6$ against $-6.3$ (in the same orientation), so their A-polynomial curves differ there. This is not interval-certified.

**From phase to clock [Reproduction].** A phase becomes a time only when something drives it.

- *The circle alone gives no transported charge.* On a circle, $D=-i\,d/dx+\alpha$ has $\eta=1-2\{\alpha\}$ for non-integer $\alpha$. So $-\eta/2=\{\alpha\}-\tfrac12$ is periodic, and one eigenvalue crosses zero per period (spectral flow 1).
- *A transported charge also needs a filling, a drive and a current.* The Rice–Mele chain supplies all three: one cycle pumps exactly the Chern number, which comes out as 1.000000 on a Fukui–Hatsugai–Suzuki grid and 1.0001 in real-time evolution with midpoint sampling of the current (first-order sampling gave 0.99895, a quadrature error independent of the cycle time) [Cited: Thouless 1983; Rice & Mele 1982; Fukui, Hatsugai & Suzuki 2005].
- *The clock.* A cycle of duration $T$ carries current $e/T$. A flux ramp driven at voltage $V$ has cycle time $h/(eV)$, so the current is $(e^2/h)V$ [Cited: Laughlin 1981].

No Hamiltonian here makes a knot's meridian phase the driven parameter; that bridge is open (§17).

![**Figure 23.** Representation windows. Left: irreducible SU(2) representations of the trefoil and of $8_{19}=T(3,4)$ against the meridian phase; the lines are $|\sigma_\omega|/2$ and the dots are numerical counts. Right: the longitude angle along the window of the 13-crossing pair, for $13a_{3542}$ and for the mirror of $13a_{4018}$. Both arcs start at $L=1$ on the lower wall; a second arc is born at the upper wall (dashed). Stars: the 60-digit values at $\alpha=0.11247$.](fig_rep_window.png)

# 14. The realization layer

- **Topology changes response at fixed chemistry.** Linear, cyclic and trefoil polystyrenes from one knotted synthon give $[\eta]_{\rm knot}/[\eta]_{\rm lin}=0.48$, $[\eta]_{\rm cyc}/[\eta]_{\rm lin}=0.66$, and $T_g=93.0$, 99.3, 101.5 °C. The UV–visible spectra stay similar [Cited: Du et al., Nature Chemistry 2026]. One topology change moves two components of the realization record differently, the same split as §8.5.
- **A peel at fixed topology.** Leigh's lutetium-templated molecular knot loses six nitrogens (C₁₁₇H₁₃₆N₉O₆ → C₁₁₇H₁₃₀N₃O₆) and stays knotted [Cited: Couto et al., JACS 2025].

| Peel | $\Delta\mathcal T$ | $\Delta\mathcal L$ | Changed | Realization |
|---|---|---|---|---|
| composition | 0 | — | atoms | Couto et al. |
| topology at fixed chemistry | $\neq0$ | — | $[\eta]$, $T_g$; not UV–vis | Du et al. |
| loading at fixed knot | 0 | $\neq0$ | $Q$ | numerator sweep; Hall et al. |
| loading that splits topology | $\neq0$ | $\neq0$ | $H$ | Kasai et al.; Chen … Zheng |

---

# Part IV — Going wide, the common pattern, and what remains

# 15. Where particles enter, and where new elements fit

Readers will ask whether the elemental peel says anything about particles as objects. The answer given here has four parts:

1. Particles enter the programme in different roles: the electron as the unit removed, the photon as the probe, and the nucleus as the anchor.
2. One composition law joins the atom and the film, and it is the law by which relativistic velocities add.
3. The coordinate responds to a change of particle only through charges, mass ratios and statistics.
4. The most developed numerical proposal that identifies particles with knots sits 2.4–3.1σ from the 1999 pure-gauge lattice when it is extended beyond its published fit, and its registered test against the 2020 continuum spectrum, on transcribed continuum values, fails with both length sets (§15.5).

## 15.1 The electron is the unit removed; the onion belongs to the state

Each step $X^{q+}\to X^{(q+1)+}+e^-$ costs

$$IE_{q+1}=E\big(X^{(q+1)+}\big)-E\big(X^{q+}\big),$$

a difference between the total energies of two many-electron states. It is not a property of the electron that leaves.

The same holds for $\tau_q=\ln(IE_{q+1}/IE_q)$ and $\Gamma_q=\tanh(\tau_q/2)$: both describe the boundary between successive configurations. The electron is the unit of the peel; the layering belongs to the interacting state. That is why the ridges move in deep ions (§8.4) while the electron does not change.

Many-electron correlation of this kind is now imaged directly:

- the Pauli exchange hole in a Fermi gas, resolved atom by atom [Cited: Yao et al. 2025];
- a real-space exchange–correlation hole of about 2 Å in beryllium, extending to 4–5 Å at the 21 eV plasmon [Cited: Bista et al. 2026].

The photon is the probe. In §6 and §8 it reads a boundary, and it is not part of the layered object.

## 15.2 One addition law for the atom and the film

**Theorem 15.1 (peel steps add like velocities) [Theorem, elementary].** Write $u\oplus v=(u+v)/(1+uv)$. For $k<l$ let $\Gamma_{k\to l}=\tanh\big(\tfrac12\ln(IE_l/IE_k)\big)$ be the reflection of the whole block of removals from $k$ to $l$. Then

$$\Gamma_{k\to l}=\Gamma_k\oplus\Gamma_{k+1}\oplus\cdots\oplus\Gamma_{l-1}.$$

*Derivation.*

1. The logarithm telescopes: $\ln(IE_l/IE_k)=\sum_{j=k}^{l-1}\ln(IE_{j+1}/IE_j)=\sum_{j=k}^{l-1}\tau_j$.
2. The hyperbolic tangent obeys $\tanh(a+b)=\dfrac{\tanh a+\tanh b}{1+\tanh a\,\tanh b}$.
3. Apply step 2 to the halves $a=\tau_k/2$ and $b=\tau_{k+1}/2$, and repeat. $\square$

The operation $\oplus$ is Einstein's law for adding collinear velocities in units of $c$: with $\beta=\tanh\varphi$, rapidities $\varphi$ add. In that language $\Gamma_k$ is a velocity and $\tau_k/2$ a rapidity.

**Corollary 15.2 (the peel coordinate is a hyperbolic length) [Theorem, elementary].** On the Smith disk read as the Poincaré disk, the distance from the centre to $w$ is $d(0,w)=2\,\mathrm{artanh}|w|=\ln\frac{1+|w|}{1-|w|}$. For $w=\Gamma_{k\to l}$ this is exactly $\ln(IE_l/IE_k)$.

- An atom's peel is a walk along one diameter, which is a geodesic.
- The walk's steps have hyperbolic lengths $\tau_k$, and the lengths add.
- The disk squeezes the walk toward the rim (Figure 24, left). Sodium's ten steps from $IE_1$ to $IE_{11}$ reach $\Gamma=0.9938$, at hyperbolic distance $\ln(IE_{11}/IE_1)=5.77$.

**Corollary 15.3 (the film has the same algebraic form) [Theorem, elementary; Reproduction of Vigoureux 1992].** The film reflection of §6.4 is

$$r(d)=\frac{\Gamma+x}{1+\Gamma x}=\Gamma\oplus x,\qquad x=r_{12}\,e^{4\pi iNd/\lambda},$$

the same operation with complex arguments. The first-order echo coefficient of Theorem 6.1 is its derivative at $x=0$:

$$\frac{\partial(\Gamma\oplus x)}{\partial x}\Big|_{x=0}=1-\Gamma^2 .$$

For real $\Gamma=\tanh(\tau/2)$ this is $\mathrm{sech}^2(\tau/2)=1/\gamma^2$, with $\gamma=\cosh(\tau/2)$ the Lorentz factor of the equivalent rapidity.

- The atom adds real steps along a geodesic.
- A metal's $\Gamma$ is complex, so the film's path starts off the diameter. For complex $\Gamma$ the map $x\mapsto(\Gamma+x)/(1+\Gamma x)$ is not a hyperbolic isometry of the disk; the isometry needs $\bar\Gamma$ in the denominator.
- The film therefore shares the algebraic form of the law, while the hyperbolic reading, with its lengths and geodesics, holds only for real $\Gamma$ (Figure 24, right).

**The radar reading [Cited: Einstein 1905 §8 for the moving mirror and §5 for the addition law; Bondi 1964].** Light of frequency $\nu$ reflected at normal incidence from a mirror approaching at speed $\beta c$ returns at $\nu(1+\beta)/(1-\beta)$. Set this ratio equal to $z_k=IE_{k+1}/IE_k$ and solve: $\beta=(z_k-1)/(z_k+1)=\Gamma_k$.

- Each peel ratio is the frequency ratio of a radar echo from a mirror moving at $\Gamma_k c$.
- Bondi's factor is $k=e^{\tau_k/2}=\sqrt{z_k}$.
- Successive peel steps compose as successive boosts.

This is a *representation*: nothing in the atom moves.

**Prior art.** The optical half of this section is established:

- reflection by stratified media obeys a complex form of Einstein's addition law [Cited: Vigoureux 1992; Vigoureux & Grossel 1993];
- a lossless multilayer acts as an element of SU(1,1), which is locally the Lorentz group SO(2,1), and an absorbing one as an element of SL(2,C), locally SO(3,1);
- the phase that appears in compound stacks is a Thomas rotation [Cited: Monzón & Sánchez-Soto 1999a, 1999b; Yonte et al. 2002];
- the hyperbolic distance from the centre of the Smith chart measures mismatch [Cited: Allen & Healy 2004].

We found no use of this law for successive ionization energies. The atomic statement is an elementary identity; its value is that the two halves of Part II obey one composition law.

**Test H-01: does the relativistic reading predict anything new? [Exact, killed].** If the front surface acts like a boost, its echo weight $|1-\Gamma^2|$ might separate films that rise before they fall from films that do not. Scored on the 171 generalization cases:

| separator | best single threshold, in sample | threshold chosen with the metal held out |
|---|---:|---:|
| $\lvert\Gamma\rvert$ | 0.994 | 0.959–0.977 |
| $\lvert 1-\Gamma^2\rvert$ | 0.778 | 0.743 |

Notes on the scores:

- The held-out range reflects where the threshold sits: at the boundary training value it scores 0.977, at the midpoint 0.959.
- Always predicting a bump scores 0.725.
- $\Gamma$ does not depend on the substrate, so the 171 cases contain only 57 distinct $\Gamma$ values (19 metals × 3 wavelengths).

The echo weight is the worse separator, barely above always guessing a bump. For a metal $\Gamma$ is complex, and $1-\Gamma^2$ does not track $|\Gamma|$. Al, Mo, Ta, Zn, Mg and Pb reflect strongly and show no bump, yet their echo weights are 0.57–0.87, overlapping the bump range of 0.54–0.865.

The relativistic reading therefore unifies the two halves of Part II but predicts nothing new. The predictive content stays with $|\Gamma|$, which holds 0.96–0.98 when each metal's threshold is set without it.

![**Figure 24.** One addition law. Left: sodium's ten steps from $IE_1$ to $IE_{11}$ as a walk along one diameter of the Smith disk. The bar below gives the same walk in hyperbolic length, which adds: $\sum_{j<k}\tau_j=\ln(IE_k/IE_1)$. Gold segments are shell jumps ($\Gamma>0.5$); blue segments are steps inside a shell. Right: the film reflection $r(d)=(\Gamma+x)/(1+\Gamma x)$ with $x=r_{12}e^{4\pi iNd/\lambda}$ for Au at 450 nm and Ag at 550 nm on a substrate of index 1.5, traced from the thick film (dot, $r=\Gamma$) to 4 nm. The algebraic form is the same; with complex $\Gamma$ the path is not a hyperbolic walk.](fig_addition_law.png)

**Order of peeling [Theorem, elementary; Exact].** The operation $\oplus$ is associative and commutative for real or complex arguments, because it is addition of rapidities: $(\Gamma_1\oplus\Gamma_2)\oplus\Gamma_3=\Gamma_1\oplus(\Gamma_2\oplus\Gamma_3)$ and $\Gamma_1\oplus\Gamma_2=\Gamma_2\oplus\Gamma_1$. The composite reflection of a block of removals therefore carries no information about the order or grouping of its steps; the resolved ladder, step by step, does. Ladders proportional to 1, 2, 6 and 1, 3, 6 share the composite $\tanh(\tfrac12\ln6)$ but not their steps. Both identities hold on every ladder through $Z=86$ to $2\times10^{-16}$.

A reduction that throws information away does have an order. For a reduced product $x\star y=P(xy)$ with a projector $P$:

1. Write $P(xy)=xy-(I-P)(xy)$ and $P(yz)=yz-(I-P)(yz)$.
2. Then $P(xy)z-xP(yz)=x(I-P)(yz)-(I-P)(xy)z$, because the two $xyz$ terms cancel.
3. Applying $P$ gives

$$(x\star y)\star z-x\star(y\star z)=P\big[x(I-P)(yz)-(I-P)(xy)z\big].$$

Checked on random matrices to $10^{-15}$ [Exact]. The associator is not small for a generic projection: what one reduction discards can reappear in the next.

A film shows where order comes from. With $r_{ij}=(N_i-N_j)/(N_i+N_j)=\tanh\big(\tfrac12\ln(N_i/N_j)\big)$, a stack at zero phase is

$$r=r_{01}\oplus r_{12}\oplus\cdots\oplus r_{n-1,n}=\tanh\big(\tfrac12\ln(N_0/N_n)\big),$$

which telescopes exactly as the ionization ladder does [Theorem, elementary]. The inner layers and their order drop out. This holds to $10^{-16}$ for all six orders of three inner layers, one of them absorbing [Exact].

With the phase restored, the inner layers become visible and so does their order:

- With gold at $N=0.4+2.3i$ and titania at $N=2.4$ on glass, swapping 20 nm of gold and 60 nm of titania changes the reflectance at 550 nm from 0.509 (gold facing the light) to 0.432.
- The difference grows from zero as the layers thicken, peaking at 0.16 (Figure 25).
- In multilayer optics this phase between additions is a Thomas rotation [Cited: Monzón & Sánchez-Soto 1999b].

![**Figure 25.** Order matters only through the phase between additions. Gold: the change in reflectance when a gold/titania pair on glass is swapped, as both layers are scaled from zero to (20 nm, 60 nm) at 550 nm; at zero phase the stack telescopes and the order drops out. Blue: the composite of an ionization ladder, whose steps commute and associate exactly.](fig_order.png)

**Matter waves [Reproduction].** The same form covers a matter wave at a potential step: $r=(k_1-k_2)/(k_1+k_2)=-\tanh(\tau/2)$ with $\tau=\ln(k_2/k_1)$. A transfer-matrix solution of absorbing slabs agrees with the closed form to $3.5\times10^{-16}$ (Appendix D).

## 15.3 What changes when the particles change

**Theorem 15.4 (scale blindness) [Theorem, elementary; the standard mass-scaling argument].** Take a Coulomb Hamiltonian $H=\sum_i p_i^2/2m_i+\sum_{i<j}q_iq_j/(4\pi\varepsilon_0 r_{ij})$ and multiply every mass by $\lambda$.

1. Substitute $r=r'/\lambda$. Then $\nabla=\lambda\nabla'$.
2. The kinetic term becomes $-\hbar^2\lambda^2\nabla'^2/(2\lambda m)=\lambda\cdot(-\hbar^2\nabla'^2/2m)$.
3. The potential becomes $\lambda\,q_iq_j/(4\pi\varepsilon_0 r'_{ij})$.
4. So $H_\lambda$ is unitarily equivalent to $\lambda H$: every energy scales by $\lambda$ and every ratio $IE_{k+1}/IE_k$ is unchanged. $\square$

The peel coordinate is blind to which particle carries the charge, except through **charges, mass ratios and statistics**.

**Measured two-step peels along the mass-ratio axis [Exact, Reproduction].** For a system $M^+e^-e^-$ the two removals are the electron affinity (EA) and then the ionization energy (IE) of the neutral, so $\tau=\ln(IE/EA)$.

| system | mass ratio $m_e/M$ | $\tau$ | $\Gamma$ | inputs |
|---|---:|---:|---:|---|
| $\mathrm H^-_\infty$ (theory) | 0 | 2.89134 | 0.89483 | infinite-mass energy $-0.527751016544$ a.u. [Nakashima & Nakatsuji 2007] |
| $\mathrm D^-$ | 1/3670.5 | 2.89180(10) | 0.89488 | EA 6086.2(6) cm⁻¹ [Lykke et al. 1991] |
| $\mathrm H^-$ | 1/1836.2 | 2.89206(2) | 0.89491 | EA 6082.99(15) cm⁻¹ [Lykke et al. 1991]; IE [NIST] |
| $\mathrm{Ps}^-$ (theory) | 1 | 3.0361 | 0.9084 | nonrelativistic binding 0.0120050702 a.u. over the spin-free Ps level [Grigorescu & Drake 2003] |
| $\mathrm{Ps}^-$ (measured) | 1 | 3.0355(4) | 0.9083 | threshold to ortho-Ps, 326.88(13) meV [Michishio et al. 2020]; IE of Ps from the Rydberg energy |

What the table shows:

- Replacing an infinitely heavy positive particle by a positron moves $\tau$ by $+0.145$ (theory to theory). Measured H⁻ to measured Ps⁻ gives $+0.143$.
- Replacing the proton by a deuteron moves it by $-2.6(1.0)\times10^{-4}$.
  - The leading (normal-mass-shift) scaling predicts zero.
  - The residual is the specific mass shift of H⁻. The measured isotope shift is 3.21(62) cm⁻¹ [Lykke et al. 1991]. The normal mass shift computed here is 1.66 cm⁻¹, which leaves 1.55(62) cm⁻¹.
- The coordinate registers mass ratios down to the level at which the electrons' correlated motion feels the nucleus recoil.

**Statistics makes the ridges [Reproduction].** A two-particle ground state has a symmetric spatial wavefunction, so bosons and fermions give the same helium-like peel ($\tau=0.7945$ for He). The first ridge needs a third fermion. Lithium's $\tau_1=\ln(75.64/5.39)=2.641$ exists because exclusion forbids $1s^3$.

**The coordinate needs an absolute threshold.**

- Removal energies in atoms and nuclei are measured from the continuum, so their ratios mean something.
- Quantum dots have shell structure (2, 6, 12) but no such zero. Their addition spectra are differences of electrochemical potentials referenced to the leads, and "the whole 'ladder' of electrochemical potentials can be moved up or down" [Cited: Hanson et al. 2007]. A ratio of them is undefined, so the peel coordinate does not apply to dots. Their shells are read from differences.
- Metal clusters (magic numbers 8, 20, 40) change atom and electron count together. Their ionization potential against size is a *level* track, not a peel.

**Antimatter.** The most precise antimatter measurement, the antihydrogen 1S–2S line, agrees with hydrogen's to about $2\times10^{-12}$ [Cited: Ahmadi et al. 2018]. Under CPT an anti-element's onion coincides with its element's. Only hydrogen has been tested.

## 15.4 The nucleus: identity anchor, not a new signal

The nuclear charge $Z$ is fixed through every ionization sequence.

Peeling neutron pairs gives the nuclear onion. With $S_{2n}(Z,N)=B(Z,N)-B(Z,N-2)$ from NUBASE2020 measured masses, $\tau_N=\ln\big(S_{2n}(Z,N)/S_{2n}(Z,N+2)\big)$. The six canonical magic numbers are the six strongest ridges [Reproduction]:

| N | 8 | 20 | 28 | 50 | 82 | 126 | non-magic 90th percentile |
|---|---:|---:|---:|---:|---:|---:|---:|
| mean ridge prominence | 0.188 | 0.110 | 0.141 | 0.209 | 0.244 | 0.221 | 0.000 |

The simple harmonic-oscillator closures N = 40 and 70 carry no ridge: −0.021 and −0.002, against 0.141, 0.209 and 0.244 at 28, 50 and 82 [Reproduction, RHYTHM-20 T10]. The ridges follow the spin–orbit shell model, not the oscillator [Cited: Goeppert Mayer 1949; Haxel, Jensen, Suess 1949].

Closures fade away from stability [Reproduction]:

- N = 20 is gone at Mg.
- N = 34 is present only in Ca.
- N = 28 falls from 0.40–0.42 (Ar, K, Ca) to 0.19 at Cr.

This recovers known shell evolution [Cited: Otsuka et al. 2020; Wienholtz et al. 2013; Steppenbeck et al. 2013] (Figure 26). These are the drops by which the magic numbers are known, so recovering them is not new.

![**Figure 26.** The nuclear onion. Left: every measured nucleus peeled by neutron pairs, aligned by the neutrons remaining; colour is τ_N = 2 artanh Γ_N. The six magic numbers are the six ridges. Right: the peel step at N = 20, 28, 32 and 34 as a function of Z; each closure is strongest near where it was discovered and fades away from it.](fig_nuclear_onion.png)

**The mass-5 and mass-8 gaps leave the disk [Exact placement; post-hoc ordering].** No nucleus of mass 5 is bound, and none of mass 8 is stable: $^8$Be, the only candidate, falls apart into two alphas. On the chart of Theorem 8.1, with $z$ the next separation energy over the first and $\Gamma=(z-1)/(z+1)$, the form that extends to $z<0$, every bound peel has $z>0$ and lies inside the disk, while a negative separation energy gives $z<0$ and $|\Gamma|>1$. From NUBASE2020 masses (Figure 27):

- $^5$He, a neutron on $^4$He: $S_n=-0.735$ MeV, $|\Gamma|=1.074$, half-life $6\times10^{-22}$ s;
- $^5$Li, a proton on $^4$He: $S_p=-1.966$ MeV, $|\Gamma|=1.220$, $4\times10^{-22}$ s;
- $^8$Be, two alphas: $S_\alpha=-0.092$ MeV, $|\Gamma|=1.025$, $8\times10^{-17}$ s;
- against 0.579 for $^4$He and 0.123 for $^7$Li, inside [Exact, `mass_gaps_smith.py`].

The neighbouring steps are $S_n(^4\mathrm{He})$, $S_p(^4\mathrm{He})$ and $S_\alpha(^{12}\mathrm{C})$. The placement is exact and says no more than the sign of a separation energy. Among the three gap nuclei the one nearest the rim has the longest half-life, by five orders of magnitude. The distance outside the rim is close to twice the decay energy over the neighbouring step, so the ordering is essentially that of the decay energies; with three points and the escape barrier left out, it is an observation, not a law.

Read as a boundary, a bound particle's wave is totally reflected at the surface, because outside it can only decay; an unbound particle's surface transmits, and it leaks away at a rate set by its barrier [Cited: Gamow 1928 for barrier penetration; Feshbach, Porter & Weisskopf 1954 for the nuclear surface as a refracting and absorbing boundary]. The mass-5 gap is the nuclear form of the exclusion wall of §8.7 and §15.3: $^4$He fills the lowest shell for protons and for neutrons, so a fifth nucleon must start the next shell, as lithium's third electron must. By analogy, the atom shows both cases. Ground-state helium binds no extra electron (one particle on a closed shell), and two helium atoms are bound by about a millikelvin (two closed shells), where $^8$Be just fails [Cited: Grisenti et al. 2000].

![**Figure 27.** The mass-5 and mass-8 gaps on the Smith chart. (a) The first nuclear peel step: bound nuclei inside the disk, $^5$He, $^5$Li and $^8$Be outside it, with their NUBASE2020 half-lives. (b) Half-life against the distance outside the rim for the three gap nuclei (three points, post-hoc; the escape barrier is not in this coordinate).](fig_gaps.png)

The pre-registered test of whether the atomic split carries new information into nuclei failed [Exact, NUC-01, 434 even–even nuclei, whole isotopic chains held out; the deformation label is the FRDM2012 model $\beta_2$]:

- the peel shape beats the peel level on a deformation label (balanced accuracy 0.65 against 0.45);
- but it loses to Casten's valence product $N_pN_n$ (0.83);
- the level does not carry the charge-radius response.

In nuclei the peel shape restates the shell-gap indicator $\delta_{2n}$.

## 15.5 Knots as particles: from Kelvin to tight knots

Knot tables began as a proposed periodic table. In 1867 Thomson (Kelvin) proposed that atoms are knotted vortex tubes in the ether [Cited: Thomson 1867], and Tait's tables were drawn up to classify them [Cited: Tait 1877]. By about 1890 the theory had been abandoned [Cited: Kragh 2002]:

- vortex rings could not be shown stable;
- the theory could not account for gravitation, inertia or spectra;
- the electron replaced it.

This paper keeps Tait's tables and claims no correspondence between elements and knots.

Field theory revived knotted particles in a different form:

- stable knotted solitons of the Skyrme–Faddeev model [Cited: Faddeev & Niemi 1997; Battye & Sutcliffe 1998], whose relaxed energies §12 uses [Cited: Sutcliffe 2007];
- a proposal that such solitons describe glueballs [Cited: Faddeev & Niemi 1999].

The most developed numerical proposal is the tight-knot model [Cited: Buniy & Kephart 2003; Buniy, Cantarella, Kephart & Rawdon 2014]:

- a glueball's mass is proportional to the length of a tight knot or link;
- states are assigned in order of length;
- quantum numbers are not assigned;
- the fitted scale is $\Lambda=65.16\pm0.61$ MeV against experimental $J^{++}$ states, the lightest being $f_0(500)$.

**Test P-01 (pre-registered) [Exact].** The published fit is to observed $J^{++}$ states, which can mix glueballs with quark states. P-01 asks for more. If glueballs are tight knots, pure-gauge lattice QCD, which has no quark states, should show the same ordering. This is an extension of the model, not its published fit. Under it, the ratio of the two lightest masses must equal the ratio of the two shortest lengths: the Hopf link, whose minimal ropelength is $8\pi$ with thickness measured as a radius [Cited: Cantarella, Kusner & Sullivan 2002], and the trefoil, $32.7436$ in the same convention [Cited: KnotInfo; Ashton et al. 2011]. The third length, $4^2_1$ at $40.0122$, is from Cantarella's tight-knot atlas; LinkInfo carries no ropelength.

| | lattice, $r_0 m$ [Morningstar & Peardon 1999] | tight knots, uncorrected | tight knots, curvature-corrected (BCKR) |
|---|---:|---:|---:|
| 2nd / 1st | 5.85 / 4.21 = 1.390(37) | 1.303 (−2.4σ) | 1.275 (−3.1σ) |
| 3rd / 1st | 6.33 / 4.21 = 1.504(43) | 1.592 (+2.1σ) | 1.557 (+1.2σ) |

- With the curvature-corrected lengths used in the published fit, the extension fails the registered 3σ condition on the first ratio. With every quoted error combined, the deviation is 2.8σ.
- With uncorrected lengths it passes at 2.4σ.
- Among the six lightest lattice states are $0^{-+}$, $1^{+-}$ and $2^{-+}$. The model, built on $J^{++}$ states, has no counterpart for them. The third lattice state in the table is $0^{-+}$, so the table's 3rd / 1st row is not a test of the model.

One ratio tests the extension (the 3rd / 1st row does not), so this is moderate evidence against the pure-gauge extension and none against the published fit to observed states.

**Against the continuum spectrum [post-hoc].** The continuum SU(3) masses, in units of the square root of the string tension, are $3.405(21)$ for $0^{++}$, $4.894(22)$ for $2^{++}$ and $5.276(45)$ for $0^{-+}$ [Cited: Athenodorou & Teper 2020; the $0^{++}$ value confirmed in their text, the other two from two agreeing transcriptions of their Table 17, not read here]. The first ratio is 1.437(11), further from both length sets (1.303 and 1.275) than the 1999 lattice was. The corrected third ratio, 1.557, lies 0.5% from $M(0^{-+})/M(0^{++})=1.549$. But $0^{-+}$ is outside the $J^{++}$ sector on which the model is built, so that agreement does not test the model; G-02 below measures how often such an agreement occurs by chance.

**One-parameter changes [post-hoc, `slight_changes.py`].** Each change below was fitted on the first ratio (corrected lengths). Because $0^{-+}$ lies outside the model's sector, the third ratio only shows whether a single change can fit both numbers:

- a constant added to every mass, as a gap would add, moves ratios toward 1, while the lattice ratio exceeds the length ratio; the fit needs a negative constant (−37% of the Hopf length), the opposite of a gap, and then misses the third ratio by 22%;
- a power of length misses it by 25%, and a loop-by-loop correction of flux-tube form by 8–9%;
- only a separate mass per length for one-loop knots and two-loop links, with knots 12.8% heavier, keeps the third ratio, and it was fitted to the one number it explains.

**G-02, the registered sector test [Exact, registered 03:24Z on 25 September; `g02_run.py`].** In flux-tube pictures the lightest $2^{++}$ can arise as an excitation of the same closed loop as $0^{++}$ [Cited: Isgur & Paton 1985], while the tight-knot model gives each knot or link one state. G-02 therefore compares the $k$-th shortest object with the $k$-th lightest state of the model's own $J^{++}$ sector, and separately with the $0^{++}$ tower alone, each with a 5% kill on the median relative miss, fixed before any value of the table beyond the three above was used; a first extraction of the table, whose values contradicted each other, was discarded, and the table itself was not read here. The objects in order of length are the Hopf link, the trefoil and $4^2_1$. No link length beyond $4^2_1$ could be obtained here, so, as the registration requires, only knots are used beyond it and the fourth object is the figure-eight knot; a link of length between those of $4^2_1$ and $4_1$ would change only the fourth uncorrected term, to between 16% and 20%, and not the median. Curvature-corrected lengths were available here for the first three objects. Every arm fails (Figure 28):

| G-02 arm | states compared | median miss, uncorrected | median miss, curvature-corrected | verdict |
|---|---|---:|---:|---|
| $J^{++}$ sector | $2^{++}$, $0^{++*}$ and (uncorrected only) $2^{++*}$ | 9.4% | 10.4% | killed |
| $0^{++}$ tower | $0^{++*}$ | 24.2% | 25.9% | killed |

![**Figure 28.** G-02, the registered sector test. (a) Mass over the lightest mass for the continuum SU(3) states of Athenodorou & Teper (2020), with the model's own $J^{++}$ sector in gold and the other states in grey, beside the length ratios of the shortest knots and links (uncorrected and curvature-corrected); dashed lines join each object to the state it is assigned in the $J^{++}$ arm, and each object is labelled with its relative miss. (b) The median miss of each registered arm against the 5% kill. (c) Post-hoc: the largest out-of-sample miss of each one-parameter change, fitted on the first $J^{++}$ ratio (`g02_why.py`); the dashed line is the 5% kill of the registered test, shown for scale.](fig_g02.png)

- **One direction [post-hoc].** Every term misses on the same side: the lengths grow more slowly than the masses (uncorrected 1.303, 1.592 and 1.675 against 1.437, 1.720 and 1.994).
- **The base rate of a 0.5% agreement** (reported, not a test). Of the table's nineteen other ratios, one lies within 0.5% of the corrected $4^2_1$ ratio (the $0^{-+}$) and none of the uncorrected one. Six lie between 1.2 and 2.0, and a ratio drawn uniformly there comes within 0.5% of one of them with probability 0.125. The $0^{-+}$ agreement above is of that kind.
- **Why it fails, and one post-hoc lead [post-hoc, `g02_why.py`].** The masses spread faster than the lengths. The five one-parameter changes above, each already fitted on the first ratio $M(2^{++})/M(0^{++})$ (also the first $J^{++}$ ratio), were used to predict the later $J^{++}$ terms instead of $0^{-+}$ (Figure 28c):
  - a per-loop correction of flux-tube form, $-c/\ell$ for each loop of length $\ell$, comes within 0.6% (uncorrected) and 1.5% (curvature-corrected) of the $0^{++*}$ ratio, and misses the $2^{++*}$ ratio by 6.7% (uncorrected only);
  - a per-loop constant comes within 1.6–2.7% of $0^{++*}$ and misses $2^{++*}$ by 6.1%;
  - a constant added to every mass, a power of length, or separate masses per length for knots and links miss the $0^{++*}$ ratio by 7–13%, although the first two come within 1.0% and 1.7% of $2^{++*}$.
  
  No single change comes within 5% of both later terms, and with five forms and two length sets tried, a 1% agreement for one of them is not rare (compare the base rate above). The coefficient $c$ is fitted, not the string-theory value, and the forms were compared with the transcribed values after G-02 was run. This is a lead for a registered test on a spectrum not yet compared (§17), not a pass.

The assignment of one tight knot or link to each pure-gauge state is rejected in the form registered. The published fit is to observed $J^{++}$ states, which can mix glueballs with quark states, and this test does not reach it. The Table 17 values used beyond the three quoted above (for example $5.855$ for $0^{++*}$ and $6.788$ for $2^{++*}$) come from a secondary transcription of the printed table (`g02_primary_source.json`), not read here; the three quoted values agree with it.


**The observed pseudoscalar.** The lightest pure-gauge $0^{-+}$ now has an experimental candidate. BESIII determined the spin and parity of $X(2370)$ as $0^{-+}$ [Cited: BESIII 2024], and in about $1.01\times10^{10}$ $J/\psi$ decays found its decay to $K^*(892)\bar K$ suppressed: in the channel searched, the product branching fraction is below $2.7\times10^{-6}$ at 90% confidence. From this and its other properties the collaboration argues that the lightest $0^{-+}$ glueball is its dominant constituent [Cited: BESIII 2026]. A rival analysis explains the same properties with a $\Sigma\bar\Sigma$-dominated state just below the $\Sigma\bar\Sigma$ threshold, and disputes that the suppressed mode implies a flavour singlet [Cited: Ben, Yang & Zou 2026]. Either way the question concerns a hadron with dynamical quarks. The tight-knot model assigns no quantum numbers, so it makes no prediction for $X(2370)$.

## 15.6 Particle-like objects that do carry topology

Topology can decide the identity of particle-like **excitations** (the hopfion and vortex-knot results also enter §12):

- **anyons.** Anyonic phase slips were observed in a GaAs Mach–Zehnder interferometer at filling 1/3 [Cited: Ghosh et al. 2025], and fractional charge $q\approx e/3$ was measured with a quantum Hall antidot in bilayer graphene [Cited: Di Luca et al. 2026];
- **hopfions.** Isolated magnetic hopfions with Hopf index $H=-1$ have been written into FeGe by laser pulses [Cited: Chen et al. 2026];
- **vortex knots.** Knotted vortices in chiral nematic liquid crystals fuse and split while their summed Hopf index is conserved [Cited: Hall et al. 2026].

These are emergent objects in condensed media, not elementary particles.

## 15.7 Topology in particle field theory without knotted particles

- **Electroweak sphaleron.** An unstable Standard Model solution between topologically distinct vacua, with barrier $E_{\rm sph}\simeq9.1$ TeV [Cited: Matchev & Verner 2025].
- **Skyrme model.** Baryon number is the winding number of the pion field [Cited: Skyrme 1961; Adkins, Nappi & Witten 1983]. This is an effective description.
- **Gluon knots as baryon cores.** A 2026 preprint describes this explicitly as "a conjectural picture" [Cited: Lin & Wang 2026].
- **Loop states and hydrogen.** In SU(2) lattice gauge theory a canonical transformation maps the loop Hilbert space into the Hilbert spaces of hydrogen atoms, with hydrogen's dynamical symmetry group SO(4,2) playing a special role in the loop dynamics [Cited: Mathur & Sreeraj 2015]. A loop of spin $j$ sits naturally at principal quantum number $n=2j+1$, since hydrogen's level $n$ is the representation $(j,j)$ of its SO(4). The map is between Hilbert spaces; it does not make the energies equal. On one plaquette the electric energy $j(j+1)=(n^2-1)/4$ grows while the Coulomb levels $-1/n^2$ close up, so the only affine map through $n=1$ and $2$ puts $n=3$ at $+1$ instead of $-\tfrac19$ [Exact, `loop_basis.py`]. A loop label is not conserved either: on one SU(3) plaquette the magnetic term $V=-\kappa\,\mathrm{Re}\,\mathrm{tr}\,U$ connects the empty state to the fundamental loop state, $\langle\mathrm{tr}\,U|V|1\rangle=-\kappa/2$ [Exact, Weyl integration to $10^{-12}$; the Hamiltonian lattice picture, Cited: Kogut & Susskind 1975]. A knotted Wilson loop is therefore an operator whose overlaps with the energy eigenstates must be computed, not a particle label (§17).

## 15.8 The electron is not modelled as a knot

No internal structure of the electron has been seen:

- LEP bounds an $eeee$ contact interaction at $\Lambda\gtrsim8$–$10$ TeV, a size below about $2\times10^{-20}$ m;
- excited electrons are excluded to 5.6 TeV [Cited: PDG 2025].

A topological model of the electron would have to reproduce all of the following at once:

- charge $-e$;
- spin $\tfrac12$ and Fermi statistics;
- the mass $m_e$;
- the magnetic moment;
- the $SU(2)_L\times U(1)_Y$ couplings;
- pointlike scattering to these scales;
- no excited states below the PDG limits.

No such model is established, and none is proposed here.

| object | role in this paper | topology status |
|---|---|---|
| electron | the unit removed at each step | none assumed; pointlike to ~$10^{-20}$ m |
| photon | the probe that reads the boundary | none assumed |
| nucleus | fixes $Z$; peel coordinate adds nothing beyond $N_pN_n$ | Skyrme picture is effective only |
| positron, deuteron, antiproton | move the coordinate only through mass ratio, charge, statistics | none |
| anyon | topological particle-like excitation | observed (GaAs, graphene) |
| hopfion, vortex knot | localized field topology with integer charge | observed (FeGe, liquid crystal) |
| glueball as tight knot | pure-gauge extension tested (P-01, G-02) | 2.4–3.1σ from the 1999 lattice on the first ratio; the registered continuum sector test fails with both length sets, on transcribed continuum values (§15.5) |
| loop state of lattice gauge theory | maps into hydrogen's state space (SU(2)) | energies do not correspond; the magnetic term mixes loop states (§15.7) |
| sphaleron | topology native to Standard Model fields | established theory |
| knotted elementary particle | not used | not established |

## 15.9 Where new elements fit

- **Oganesson.** Predicted $IP_1=8.888$ and $IP_2=16.195$ eV [Cited: Guo, Pašteka, Eliav, Borschevsky 2021] give a first peel step $\tau_1=0.600$, inside the noble band (Ne 0.642, Ar 0.561, Kr 0.554, Xe 0.548, Rn 0.569). Its predicted polarizability is about 58 a.u., against 35 for radon [Cited: Pershina 2008], and it is expected to be a semiconductor rather than a noble gas [Cited: Mewes et al. 2019]. Its level response is therefore less noble than its peel shape, which is the split of §8.5: **noble by peel shape, less noble by level response.** Whether its polarizability is still a local minimum between tennessine and element 119 is [Open]. A measured second ionization energy of Og would test the shape half.
- **Elements 119 and 120.** The predicted $IP_1=4.784$ eV of element 119 [Cited: arXiv 2509.05509] sits on the alkali level; its first peel step is not yet predicted.
  - The column line of §8.8 would put 119 at 3.23 eV and 120 at 3.71 eV. The relativistic calculations (5.851 eV for element 120 [Cited: Borschevsky et al. 2013]) lie 1.55 and 2.14 eV above the line, continuing the measured upturn at francium and radium. Measurement would decide.
  - The row-swing candidate of §8.9 forecasts a row-7 main-group height of 155 kJ/mol [Open].
- **Superheavy families from the peel shape** (§8.8): 4 of 7 for Rf–Ds, on NIST's computed stages (T16 killed).
- **Lawrencium.** Measured $IP_1=4.96$ eV [Cited: Sato et al., Nature 2015] is the lowest of the actinides.
- **The f-block does not transfer [Exact, killed].** Trained on the lanthanides, the peel shape recovers the actinide column in only 2–3 of 14, and the reverse is the same. Only the series ends are recognized. The family claim is capped at the s, p and d blocks; the actinide deep stages are NIST estimates and the 5f/6d competition differs from 4f.

## 15.10 The last peel step, derived

Every ladder ends with the same two rungs: the helium-like ion, two electrons on the bare nucleus, and the hydrogen-like ion. Section 8.1 reads the ratio of those two energies as the last reflection $\Gamma_{\rm last}$. This section derives it, in Hartree units (1 Hartree = 2 Rydberg = 27.211386 eV).

1. The hydrogen-like ion of charge $Z$ has ground energy $-Z^2/2$.
2. Put two electrons in the 1s orbital of charge $Z$ and neglect their repulsion: $-Z^2$. Their mutual repulsion, the Coulomb integral of two hydrogenic 1s densities on one centre, is exactly $(5/8)Z$: $\langle 1s1s|1/r_{12}|1s1s\rangle=5Z/8$. This is the only integral in the argument [Theorem; Cited: Unsöld 1927].
3. The last peel step is the difference, $IE_{\rm last}=(-Z^2/2)-(-Z^2+5Z/8)=Z^2/2-5Z/8$. In Rydberg, $IE_{\rm last}=Z^2-\tfrac54Z$, so $Z_{\rm eff}=\sqrt{Z^2-5Z/4}=Z-\tfrac58-\tfrac{25}{128Z}-\cdots$. The 5/8 is the screening of one 1s electron by the other, to first order, and that is all it is.
4. The two electrons avoid each other. The exact nonrelativistic energy of the two-electron ion is the $1/Z$ expansion $E=-Z^2+\tfrac58Z+e_2+e_3/Z+e_4/Z^2+\cdots$ with $e_2=-0.157666$, $e_3=+0.008699$, $e_4=-0.000889$ Hartree, constants of the two-electron problem that do not depend on $Z$ [Cited: Hylleraas 1930; Scherr and Knight 1963]. The last step is then $IE_{\rm last}=Z^2/2-5Z/8-e_2-e_3/Z-e_4/Z^2$, with no fitted number in it.
5. In the coordinate of §8.1, $\Gamma_{\rm last}=\tanh\big(\tfrac12\ln(IE_H/IE_{\rm last})\big)$ with $IE_H=Z^2/2$, so

$$\Gamma_{\rm last}=\frac{IE_H-IE_{\rm last}}{IE_H+IE_{\rm last}}=\frac{5Z/8+e_2+e_3/Z+\cdots}{Z^2-5Z/8-e_2-\cdots},$$

which for large $Z$ is $5/(8Z)$. The last rung of every ladder is a closed form.

**The check [Exact, `five_eighths_01.py`].** Against the NIST helium-like stage of every element to $Z=86$, the series reproduces helium to 1 meV (24.587 eV against 24.587 measured), lithium to 4 meV, and then falls below the table by an amount that grows as $Z^{4.30}$ over $Z=10$–40 and $Z^{4.33}$ over $Z=40$–86 (registered kill: an exponent outside 3.5–4.5). That exponent is relativity: the Dirac correction to a 1s electron is $(\alpha Z)^2Z^2/8$ Hartree, which is 1.8 eV at neon against a residual of 1.0 and 1540 eV at xenon against 1512 (Figure 29, right). Read in $Z-Z_{\rm eff}$, the data start at 0.656 for helium, where correlation ($-e_2/Z$) lifts the screening above 5/8, cross 5/8 near $Z=9$, and then fall away as $Z^4$ (Figure 29, left). The three coefficients are those of the cited expansion, recalled rather than read at source; the 1 meV agreement at helium and 4 meV at lithium, where relativity is below 3 meV, is the check on them here.

What this adds to the ladder. The first rung of an element is measured; the last two are theory, and the theory is better than any measurement: the series beats the lamp at helium. That is the sense in which the hydrogen-like and helium-like stages are exact, and why §8.3's measured-only ladder admits them. It also closes the ladder at the nucleus the way Theorem 6.3 closes the film at the substrate: both ends of the peel coordinate are derived, the thin end as a shunt admittance and the last step as $5/(8Z)$ with its correlation and relativistic corrections. The 5/8 is not a gap in the table; it is the Coulomb repulsion of the two innermost electrons [Reproduction].

![**Figure 29.** The last peel step. Left: $Z-Z_{\rm eff}$ at the last step for $Z=2$–86 (gold, NIST); dashed, first order only; blue, the $1/Z$ series with correlation; the line at 5/8. Right: the table minus the nonrelativistic series, against $Z$, with the one-electron Dirac term $(\alpha Z)^2Z^2/8$.](fig_five_eighths.png)

## 15.11 The middle of the peel: the Thomas–Fermi law

The two ends of the peel coordinate are closed forms: the thin end of a film (Theorem 6.3) and the last rung of an atom (§15.10). Between them lies the middle of the onion, stages 6 to $Z-2$ of the heavy elements, which NIST fills mostly with theoretical values (§8.3). This section gives that stretch its large-scale law, computes the law's constant, and measures how much of the tabulated middle it carries.

**The theorem [Cited: OpenAI 2026a].** For the nonrelativistic Coulomb atom with two spin states, let $E_Z(N)$ be the ground energy of $N$ electrons on a nucleus of charge $Z$, and let

$$I_m(Z)=E_Z(Z-m)-E_Z(Z)=IE_1+IE_2+\cdots+IE_m,$$

the cost of the first $m$ rungs of the ladder together. Then

$$\frac{I_m(Z)}{m^{7/3}}\longrightarrow a_{\rm TF}\qquad\text{whenever}\quad m\to\infty\ \text{and}\ Z/m\to\infty,$$

and the iterated limits with $Z\to\infty$ first hold as well. Nothing is claimed at fixed $m$, and nothing about a single rung.

- **History.** The same law inside Thomas–Fermi theory is classical [Cited: Bénilan and Brezis 2004, after Lieb and Simon 1977]. Solovej stated it for the full atom as the energy part of the generalized ionization conjecture [Cited: Solovej 2016], after proving uniform ionization bounds in Hartree–Fock models [Cited: Solovej 1991, 2003].
- **The companion result [Cited: OpenAI 2026b].** For the same model, a neutral atom's first ionization energy lies between two positive constants independent of $Z$, and the outer radius containing an expected $m$ electrons obeys $m^{1/3}R_m\to(81\pi^2/2)^{1/3}$. The level of §8.5 is therefore bounded above and below for every element; the constants are not given. Numerical extrapolations of $IE_1$ to large $Z$ exist [Cited: Constantin et al. 2010].
- **Status.** Both results were written by an AI system and released on 6–7 October 2026. The repository lists their asymptotic statements as machine-checked in Lean (Appendix B). They have not been refereed or checked by outside mathematicians.

**Where the constant comes from [Theorem, given the cited deficit law].** The proof turns on a price per electron.

1. Charge the atom $\lambda$ for every electron it keeps, and let it choose its electron number $n$ to minimize $E_Z(n)+\lambda n$. It gives up electrons until the next one would cost more than $\lambda$.
2. The deficit theorem of OpenAI 2026a states that the number given up is $Q(\lambda)=Z-n\to q\,\lambda^{3/4}$ in the regime $\lambda\to0$, $Z\lambda^{3/4}\to\infty$. Here $q$ is a universal number: the exterior charge of the radial field $F$ that solves
$$\Delta F=4\pi k\,\big(F-1\big)_+^{3/2},\qquad k=(5T/3)^{-3/2},\quad T=\tfrac3{10}(3\pi^2)^{2/3},$$
behaves as $A\,r^{-4}$ at the nucleus, and equals $q/r$ outside a ball.
3. Read backwards, the electron that brings the deficit to $Q$ costs the price at which it leaves: $dI/dQ=\lambda(Q)=(Q/q)^{4/3}$ Hartree.
4. Integrate from the neutral atom:
$$I_m=\int_0^m\Big(\frac Qq\Big)^{4/3}dQ=\frac37\,q^{-4/3}\,m^{7/3},\qquad a_{\rm TF}=\frac37\,q^{-4/3}.$$

The cited proof makes steps 3 and 4 rigorous with secant inequalities of the priced minimum and uses only that $E_Z(N)$ falls as $N$ grows. The derivative form above states the content of the argument, not its proof.

**The number [Exact, `tf_constant.py`].** Inside its support write $u=F-1$, so that $u''+2u'/r=4\pi k\,u^{3/2}$.

- Near the nucleus $u=A\,r^{-4}$ is an exact solution with $A=(3/\pi k)^2=99.93$, the Sommerfeld solution: in Thomas–Fermi units it is $144/x^3$, and $144\,b^3=99.93$ with $b=\tfrac12(3\pi/4)^{2/3}$. Its first correction is $r^{g}$ with $g=(\sqrt{73}-7)/2=0.772$.
- Integrate outward until $u=0$ at $R_0$, with slope $s_0$ there. The exterior field $q/r-1$ must meet $u$ with value 0 and the same slope.
- The map $u\mapsto\mu^4u(\mu r)$ takes solutions to solutions, and $\mu^4=-1/(R_0s_0)$ makes the slopes meet. Then $q=R_0/\mu$.

The result is $q=5.2211$ and

$$a_{\rm TF}=0.047316\ \text{Hartree}=1.2875\ \text{eV},\qquad \frac{dI}{dm}\to\Big(\frac mq\Big)^{4/3}\ \text{Hartree}=3.004\ \text{eV}\times m^{4/3}.$$

A second route checks it. The classical Thomas–Fermi ion, $\chi''=\chi^{3/2}/\sqrt x$, has chemical potential $|\mu|=Z^{4/3}f(Q/Z)$, and the constant above predicts $|\mu|\to(Q/q)^{4/3}$ as $Q/Z\to0$. The ratio $|\mu|/(Q/q)^{4/3}$ is 6.89 at $Q/Z=0.70$, 2.05 at 0.11, 1.38 at 0.01 and 1.10 at $1.2\times10^{-4}$. With the approach rate $(Q/Z)^{g/3}$ fixed by the Sommerfeld correction and the limit left free, the fit gives a limit of 1.016. The two routes agree to 2%. The slow approach, as the 0.26 power of $Q/Z$, is why the limit lies far beyond any real atom.

**The limit in the peel coordinate [Theorem in Thomas–Fermi theory; for the atom, a reading of the limit].** If the cost of the first $m$ rungs is $a\,m^{7/3}$, the $m$-th rung is its derivative:

1. $IE_m\to\tfrac73a\,m^{4/3}=(m/q)^{4/3}$ Hartree. In the limit the $m$-th rung does not depend on $Z$.
2. The impedance ratio is $z_k=IE_{k+1}/IE_k\to\big((k+1)/k\big)^{4/3}$, so $\tau_k\to\tfrac43\ln\tfrac{k+1}k$.
3. By Theorem 8.1,
$$\Gamma_k\to\tanh\Big(\frac23\ln\frac{k+1}{k}\Big)=\frac{(k+1)^{4/3}-k^{4/3}}{(k+1)^{4/3}+k^{4/3}}\approx\frac2{3k}.$$
4. By Corollary 15.2, the hyperbolic length of the first $l$ steps is $\ln(IE_l/IE_1)\to\tfrac43\ln l$.

The shell wall of Theorem 8.2 is $\tanh\ln\frac n{n-1}$; the envelope step is $\tanh\frac23\ln\frac{k+1}k$. Both are Euclid's form of §8.7 applied to a ratio of neighbouring integers, one at full power and one at power $\tfrac23$.

The theorem controls sums, not differences, so these step forms are not proved for the atom. In Thomas–Fermi theory they hold, because there the energy is differentiable in the electron number with derivative $|\mu|$.

**Against the ladders [Exact, post-hoc, `tf_ladder.py`].**

- **The bare limit is not reached.** Over $Z=70$–86 with $Z/m\ge4$, $I_m/(a_{\rm TF}m^{7/3})$ is 6.26, 3.87, 2.86, 2.74, 2.76, 2.82, 2.91 and 2.94 at $m=1$, 2, 4, 6, 8, 12, 16 and 20. The Thomas–Fermi ion at the same $Z$ is itself 1.37–2.35 times its limit there. The limit needs $Z/m$ far beyond the table, so this is not a test of the theorem.
- **The finite-$Z$ envelope carries the middle.** The Thomas–Fermi cost at the atom's own charge, $I_{\rm TF}(Z,m)=Z^{7/3}\int_0^{m/Z}f(u)\,du$, contains no fitted number. Over every element from $Z=30$ to 86, the median of $I_m/I_{\rm TF}$ is

| $m$ | 1 | 2 | 4 | 8 | 12 | 16 | 20 | 24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| median | 3.94 | 2.43 | 1.68 | 1.44 | 1.33 | 1.26 | 1.21 | 1.16 |
| lowest | 2.14 | 1.53 | 1.29 | 1.23 | 1.10 | 1.10 | 1.08 | 1.06 |
| highest | 7.31 | 3.60 | 2.12 | 1.62 | 1.46 | 1.37 | 1.30 | 1.23 |

*Table 8. NIST ÷ Thomas–Fermi: the cost of the first $m$ rungs against the Thomas–Fermi ion at the same $Z$, over $Z=30$–86 with $m\le Z/2$ [Exact].*

Every element's ratio falls toward 1. The first rungs are held 2–7 times more tightly than Thomas–Fermi theory allows, because that theory has no shells and no exchange: its neutral atom has zero ionization energy [Cited: Lieb and Simon 1977]. By the twentieth electron the envelope carries all but about a fifth of the cost (Figure 30a, b).

**The family lives in what the envelope leaves [Exact, registered TF-RESID-01].** Split each step with the addition law of §15.2, as Theorem 8.2 splits it into shell and screening parts:

$$\Gamma_k=\Gamma^{\rm TF}_k\oplus\Gamma^{\rm res}_k,\qquad \rho_k=\tau_k-\tau^{\rm TF}_k,$$

where $\Gamma^{\rm TF}_k$ is the step of the finite-$Z$ envelope and $\rho_k$ is the rapidity of the residual. Two statements were registered before the run, on the protocol of Run 01 (Table 3):

1. at $K=10$ the residual classifies at least as well as the raw peel shape;
2. the envelope alone classifies at most 0.20.

| Held-out group accuracy | K = 3 | K = 6 | K = 10 |
|---|---:|---:|---:|
| peel $\tau_k$ | 0.515 | 0.738 | 0.951 |
| envelope $\tau^{\rm TF}_k$ | 0.000 | 0.000 | 0.000 |
| **residual $\rho_k$** | **0.515** | **0.723** | **0.951** |
| static level $\ln IE_k$ | 0.412 | 0.415 | 0.508 |
| static level minus envelope | 0.529 | 0.646 | 0.721 |

*Table 9. TF-RESID-01 [Exact]. Both statements passed; the result is unchanged with a finer table and smooth interpolation of the envelope.*

- Removing the envelope neither sharpens the family nor blurs it at ten steps (one element fewer at six).
- Alone, the envelope classifies nothing, as atomic number classifies nothing in Table 3: it is a smooth function of $Z$, and neighbouring elements sit in different groups.
- Removed from the static level, the envelope lifts the level's family score from 0.508 to 0.721, next to the 0.705 of the level with its mean removed (Table 3).

The split of §8.5 recurs inside the step. The envelope carries the scale of the middle of the peel, and the residual carries the family.

**Inside a shell the steps follow the limit [Exact; post-hoc on $Z=50$–86, `tf_inshell.py`; registered STEP-23-01 on $Z=87$–103, `step_23_01.py`].** Take the steps inside a shell, where the shell part of Theorem 8.2 is zero, from $k=10$ to $Z-10$, and divide each by the limiting step $\tanh(\tfrac23\ln\tfrac{k+1}k)$:

- $Z=50$–69: median 1.039 over 754 steps (quartiles 0.92–1.17);
- $Z=70$–86: median 1.088 over 952 steps (quartiles 0.94–1.36);
- against the finite-$Z$ envelope step the same medians are 0.60 and 0.63: inside a shell the ladder climbs more gently than the Thomas–Fermi ion, and at the rate of its limit.

This was seen in Figure 30c after the fact. It was then registered on ladders not yet looked at, $Z=87$–103, with a kill if the median fell outside 0.85–1.20. The median is 1.051 over 1,225 steps (quartiles 0.93–1.41): passed.

Every stage of $Z=87$–103 is theoretical in NIST's flags, and so are 91–95% of the stages from $k=10$ to $Z-10$ for $Z=50$–86 (0.1–0.5% are measured). This is therefore a property of the compiled values, which come from relativistic atomic-structure calculations, and not yet of measured ladders. No mechanism for it is given here [Open].

**What this adds.** The middle of the onion was open because it lacks measurements. Its scale is now fixed by theory: a proved limit, and a finite-$Z$ envelope with no fitted number that carries the cost of the middle to about 20% by the twentieth electron. What is left for measurement is the residual, the shell structure on top of the envelope, and that is where the family lives. The peel coordinate now has a derived thin end, a derived last rung and a theorem for its middle.

![**Figure 30.** The middle of the peel. (a) The cost of removing $m$ electrons from radon: NIST (gold), the Thomas–Fermi ion at $Z=86$ (blue), and the proved limit $a_{\rm TF}m^{7/3}$ with $a_{\rm TF}=1.2875$ eV (dashed). (b) NIST over Thomas–Fermi for every element from $Z=30$ to 86 (grey) and their median (gold): shells hold the first rungs 2–7 times tighter, and by twenty electrons the envelope carries all but about a fifth. (c) The same peel on the Smith radius: radon's steps (gold), the finite-$Z$ envelope step $\Gamma^{\rm TF}_k$ (blue), and the limiting step $\tanh(\tfrac23\ln\tfrac{k+1}k)\approx2/(3k)$ (dashed). Points far above the curves are shell walls.](fig_tf_middle.png)

# 16. The common pattern

Five findings hold on both sides.

1. **Records are vectors.** On atoms, shape carries family and level carries response, and inside each step the Thomas–Fermi envelope carries the scale of the middle of the peel while the residual carries the family. On knots, topology, loading and geometry vary independently. On polymers, one topology change moves viscosity but not absorption.
2. **Resets fade away from home.** Noble-gas ridges shrink in deep ions. Magic-number ridges fade away from stability, which is known shell evolution recovered in the same coordinate.
3. **Resolution ladders.** A reduced record fails, and the next rung resolves it: 6 peel steps fail where 10 succeed on NIST's compiled values, colour 3 fails where colour 4 succeeds, and HOMFLY first classifies at 13 crossings. In each case the failure at the lower rung was fully explained by what that rung could not reach. Not every rung is a resolving rung: categorification adds only signature and thickness, and tabulated line strengths add scatter to line energies. The full signature function, a classical invariant outside the categorified groups, separates exactly one pair that categorification cannot.
4. **Two geometries of a boundary.** Reflection (the Smith coordinate) decides the thinning peel exactly, by one circle fixed by the front surface, and organizes the ionization onion. Refraction (subspace turning) did not predict either target.
5. **One composition law.** Atomic peel steps add as rapidities, and a film adds its back surface by the same algebraic law with a phase. Only the phase makes order matter.

The paper claims no correspondence between elements and knots, no scalar VOTKP, and no identity between an energy and a polynomial change. The bridge that would join the two sides runs

$$\text{physical peel}\to\text{spectral change}\to\text{topological or geometric record}\to\text{measured response},$$

and it is not built here.

# 17. Open problems

- **A deep peel on measured stages of heavy ions.** NIST's own flags show no period-6 element with measured stages past the fifth (§8.3). The hydrogen-like and helium-like stages are exact by §15.10 and are not the gap; the gap is the middle of the onion, stages 6 to $Z-2$ of the heavy elements. Its scale is fixed by the Thomas–Fermi law of §15.11; measurement would test the residual on top of it, which carries the family. The nuclear arm shows what such a version looks like.
- **Why steps inside a shell follow the limit.** In-shell steps of the heavy ladders sit at $\tanh(\tfrac23\ln\tfrac{k+1}k)$ to a median 4–9%, and 5% on the registered $Z=87$–103, on theoretical stages (§15.11). A mechanism, and a test on measured in-shell steps of lighter ions, are open.
- **The constants of the first rung.** The companion result of §15.11 bounds every neutral atom's $IE_1$ between two positive constants independent of $Z$, without values. The tabulated level of §8.5 can be read against explicit values once they exist.
- **A second ionization energy of oganesson**, to test the predicted noble peel shape.
- **Clusters.** Metal-cluster ionization potentials drop at 8, 20, 40 electrons. Against cluster size they form a level track, not a peel, because atom and electron counts change together. A fetchable table was not found.
- **Complete oscillator-strength distributions** in place of resonance-line tables, for the numerator test of §8.5.
- **A dynamical knot test for glueballs.** Knotted and matched unknotted spatial Wilson-loop operators in one $J^{PC}$ channel, their correlation matrix and variational spectrum at several lattice spacings and volumes, with the embeddings, the length and area controls and the decision rule fixed before the target spectrum is read. Variational glueball spectroscopy already builds its operators from Wilson loops of many shapes [Cited: Morningstar & Peardon 1999]. A cheaper first step: freeze the post-hoc per-loop correction of §15.5 at its fitted values ($c=17.05$ on uncorrected lengths and 4.51 on curvature-corrected ones, in ropelength units) and register it against continuum $J^{++}$ spectra not compared here, such as those of SU(N) at other N. If those ratios change little with N, a pass there would be weak evidence and a failure informative.
- **Maps, not groups.** The Khovanov cobordism maps of band peels (§11.3).
- **Common peel matrix** from public hopfion and molecular-knot data.
- **Refraction with relativistic self-consistent orbitals**, aimed at the deep-ridge hierarchy (28 grows, 54 dies) and at the size of each column miss (§8.8), registered before it is run.
- **A barrier model of the particle-unbound light nuclei** (§15.4), registered before it is run, for their half-lives.
- **HOMFLY beyond 13 crossings.** How the first 19 separating pairs grow with crossing number.
- **The colour ladder above 4**, and the pairs past the engine's braid-index limit.
- **Higher loop numerators** $P_n$, and A-polynomial volumes beyond $4_1$ and $5_2$.
- **Measurements proposed for experimental groups.** The records of this paper are computed from compiled and tabulated data. Three measurements would test them on specimens, each with its next-step prediction registered before the held-out data are opened:
  - an atomic contact stretched and pressed back: elongation, conductance, shot noise, third cumulant, current–voltage curve and thermopower together, forward and reverse (the third cumulant is the record that conductance and Fano factor cannot fix, §5.8);
  - pressure on one clean element: structure, optical and electrical response, principal angles, and hysteresis on unloading;
  - film thinning, as in the next item.

  In each, the controls come first: heating, contact rearrangement, oxidation, morphology, trapped charge, drift, detector nonlinearity, bandwidth, phase aliasing, temperature, unknown channel count and model mismatch.
- **Measured film curves.** Theorem 6.2 decides rise-before-fall exactly for a model film at any incidence. A decisive test needs measured $R(d,\lambda)$ of continuous films from 20 to 200 nm whose thickness and constants are measured independently, with the 0.92 threshold and the bump definition frozen beforehand. It then needs a separate treatment of 5–10 nm films with their continuity checked (sheet resistance, imaging), since percolation and interfaces can invalidate a bulk-index layer. Ellipsometric phase at the same interface would test the front-surface circle directly. At the thin end, a prediction from the atom must supply the film's optical sheet response at the measured frequencies (Theorem 6.3), from an independent measurement or a microstructure-based calculation, with the substrate stack fixed and no refit to the target curve.
- **The post-gold metamer, measured.** The published pair and the singular-vector pair, produced by a calibrated source and matched before gold within a declared tolerance, then measured after the same characterized gold surface, with a neutral filter of equal throughput as the control. If the measured post-gold separation disagrees with the no-fit prediction, the demonstration fails for that sample. If the records separate but observers in a blinded trial do not, the optical result stands and any perceptual claim fails.
- **Complete counts and certified longitudes** for the pair of §11.5: a complete count of representations in its window, and an interval-certified bound on the difference of the two longitude branches.
- **A drive for the meridian phase.** A Hamiltonian whose driven parameter is a knot's meridian phase would turn the windows of §13.7 into a clock. None is given here.
- **The general $L=1$ statement**, with its hypotheses and proof, beyond the three knots of §13.5.
- **The row-swing candidate (§8.9):**
  - check Harrison's tight-binding theory for it;
  - test it on a quantity not used to find it, for example spectroscopic bond energies of the main-group hydrides (not formation-enthalpy cycles, which contain the element's own atomization enthalpy);
  - recompute rows 2–6 from an independently evaluated gas-atom series, such as the Active Thermochemical Tables, with uncertainties and shared provenance stated;
  - compare its row-7 forecast of 155 kJ/mol with relativistic cohesive energies of nihonium to tennessine;
  - a francium value would complete R7.
- **Measured ionization energies of elements 119 and 120**, once they are made, to test the column gap of §8.8.
- **The Lean source** of the programme checkpoint in Appendix B, packaged with a command that runs it.
- **The wall of the f shell.** The registered three-kind ordering of walls was killed (§8.7): at the 4f shell the screening part is negative on NIST's theoretical stages. Whether it stays negative on measured stages of the row-6 ions, and what the 5f shell does in row 7, is open.

- **The elemental–knot bridge** itself.

# 18. Negative controls

1. Redundant channel removal need not reduce rank.
2. Physical peeling need not lower an observable (§6.4).
3. One-frequency cancellation is not channel absence.
4. Boundary census is not rank: a positive decrease can raise a window count.
5. A nonzero memory kernel need not be readable by every probe.
6. Conductance plus Fano factor does not fix the channel set.
7. One-energy data do not fix nearby response.
8. EELS is not automatically phase-resolved.
9. A compound's Berry curvature is not an element constant.
10. Shell count is not transport-channel count.
11. Equal HOMFLY, Alexander and Jones do not imply equal geometry.
12. A fixed knot does not fix the field charge.
13. The peel signature that finds the family does not predict the response.
14. Equal $J_2$ and $J_3$ do not imply equal volume.
15. Covalent radius is not a noble-gas reset quantity.
16. Slater-orbital subspace refraction does not explain short-window failures.
17. Equal Alexander and Jones do not imply equal HOMFLY (from 13 crossings).
18. A categorified invariant need not separate what its polynomial cannot: on thin knots of equal signature it adds nothing.
19. Tabulated line strengths need not improve on line energies.
20. The composite of an ionization ladder carries no order information; a film's does.
21. An Alexander root need not change the signature: 513 roots of even multiplicity do not.
22. Meeting $L=1$ on the A-polynomial curve is not a wall ($u=-1$ in $3_1$, $4_1$, $5_2$).
23. "Rises before it falls" is not a property of a film without a thickness window and a threshold.
24. A numerical count of representations, however many starts, does not certify completeness.
25. No colour distance on a first record can restore what that record discarded.
26. Gold samples differ in bulk reflectance by more than a film's rise above bulk.
27. A fixed octave of eight does not place the elements beyond calcium.
28. The within-shell screening step is not one quantum across periods.
29. Janet's period closures carry no median ionization ridge.
30. A column rhythm that predicts period 6 need not predict the next row.
31. Molar volume does not fall tone by tone to the fourth tone of a row (it is smallest at the third, with graphite for carbon).
32. A long row's binding is not one wave.
33. An autonomous summary need not retain the observations; minimality holds among those that do.
34. Agreement of two polynomials at sample points is evidence; equal coefficient lists are identity.
35. A positive constant added to every mass moves every mass ratio toward 1; the tight-knot first ratio would need the opposite.
36. A match with a state outside a model's sector is not a test of the model.
37. Pooled over groups, $(Z\alpha)^2$ does not order the column misses (0.03); within the s-valence groups it does in part (0.58).
38. A shared state space is not a shared spectrum: loop states that map into hydrogen's states do not carry its energies.
39. Counting a film's whole $N^2$ as its sheet conductance gives the first-order law of a film on a substrate only when $|N^2|\gg n_0^2,n_b^2$; counted against the ambient it replaces, and read at the substrate face, the thin-sheet formula is exact to first order.
40. A 0.5% agreement with one state of a dense spectrum is not rare: here its chance is 0.125.
41. Zero normalized permutation entropy does not identify a transposition defect. At embedding dimension 2 and delay 2 the ladder 1, 2, 3, 4, 5, 6 and the same ladder with one adjacent transposition, 1, 2, 4, 3, 5, 6, each show a single ordinal pattern; delay 1 separates them [Theorem, Lean].

42. Equal shell parts do not imply equal walls: the screening residue at a $4\to3$ wall differs five- to ten-fold between a p-core and a d-shell wall.

43. A theoretical flag is not a weak rung: the helium-like and hydrogen-like stages are the two best-known energies of every element.

44. A wall's shell part can exceed the whole step: at the 4f shell of row 6 the screening part is negative.

45. A proved limit need not be visible in real ladders: the tabulated cost of the first 4 to 20 rungs of the heaviest atoms is 2.7–2.9 times the Thomas–Fermi limit, and the Thomas–Fermi ion is itself 1.4–2.4 times it there.

46. An envelope that carries the cost of the middle of the peel need not carry the family: its steps alone classify no element.

---

# Appendix A — Proofs

**A.1 Theorem 3.1.**

- $Re^{tL}(v-w)=\sum_j\frac{t^j}{j!}RL^j(v-w)$. Vanishing for all $t$ forces every coefficient to vanish, and Cayley–Hamilton reduces the powers $j\ge n$ to lower ones; this gives (1) and (2).
- Rank–nullity gives (3).
- If $FL=AF$, $R=QF$ and $Fv=0$, then $RL^jv=QA^jFv=0$ for every $j$, so $v\in N$. The projection $V\to V/N$ is such a summary, because $N$ is $L$-invariant and $N\subseteq\ker R$. This gives (4). Output preservation is needed: $F=0$ is autonomous for every $L$.
- Item (5) follows from the well-definedness of $A(Rv)=RLv$. $\square$

**A.2 Theorem 4.1.**

- The eigenvalues of $H_M$ are $\delta\mp E$, so the population-weighted energy is $\delta+(1-2r)E$. With $E''(0)=c^2/\delta$ this gives $\mu_{\rm eff}$.
- For the metric, $\partial_a\mathbf n(0)=(0,0,c/\delta)$, so $g_{aa}=c^2/4\delta^2$.
- $\mu_{\rm eff}=0$ gives $r_c$. $\square$

**A.3 Positive peel.** $G_s-G_{s+1}=\sum_i(w_i^{(s)}-w_i^{(s+1)})v_iv_i^{\mathsf T}\succeq0$, and $x\in\ker G_s$ iff $v_i\cdot x=0$ for every active $i$. $\square$

**A.4 Schur and memory.** Block elimination gives the retained resolvent. Variation of constants for $y$ gives the kernel. $\square$

**A.5 Transfer silence.** $B(zI-D)^{-1}C=\sum_jBD^jCz^{-j-1}$, and Cayley–Hamilton reduces to $j<q$. The shift matrix shows sharpness. $\square$

**A.6 Phase reference.** $|z\pm a|^2$ differ by $4a\operatorname{Re}z$, and likewise for the imaginary part. Each difference carries error at most $2\epsilon$. $\square$

**A.7 Cumulants.** Expand and sum; Newton's identities then return the elementary symmetric polynomials. $\square$

**A.8 Theorem 6.1.** Write $x=r_{12}p^2$. Then

$$r=\frac{\Gamma+x}{1+\Gamma x}=\Gamma+\frac{(1-\Gamma^2)x}{1+\Gamma x}=\Gamma+(1-\Gamma^2)\sum_{m\ge1}(-\Gamma)^{m-1}x^m$$

for $|\Gamma x|<1$. Squaring the modulus and keeping terms linear in $x$ gives $R=|\Gamma|^2+2\,\mathrm{Re}[\bar\Gamma(1-\Gamma^2)x]+O(|x|^2)$. Finally $t_{01}t_{10}=\frac{2}{1+N}\cdot\frac{2N}{1+N}=1-\Gamma^2$. $\square$

**A.9 Theorem 8.1.** $\frac{z-1}{z+1}=\frac{e^\tau-1}{e^\tau+1}=\tanh(\tau/2)$. $\square$

**A.10 Torus control.** If $|L|=|M|^{-k}$ and $\arg L=\arg\epsilon-k\arg M$, then $\omega=-k\log|M|\,d\arg M+k\log|M|\,d\arg M=0$. $\square$

**A.11 Theorem 6.2.** Expand:

$$|a+x|^2-|a|^2|1+ax|^2=|a|^2+2\mathrm{Re}(\bar a x)+|x|^2-|a|^2\big(1+2\mathrm{Re}(ax)+|a|^2|x|^2\big)=(1-|a|^4)|x|^2+2\mathrm{Re}\big[(\bar a-|a|^2a)x\big],$$

and $\bar a-|a|^2a=\bar a(1-a^2)$. Dividing by $|1+ax|^2$ gives the identity. With $A>0$,

$$A|x|^2+2\mathrm{Re}[Cx]=A\Big(\big|x+\bar C/A\big|^2-|C|^2/A^2\Big),$$

which is positive exactly when $|x-x_c|>|x_c|$. Expanding $|a+x|^2-(|a|^2+\varepsilon)|1+ax|^2$ in the same way gives the threshold form. $\square$

**A.12 Proposition 11.1.** On the unit circle $(1-\omega)/(1-\bar\omega)=-\omega$, so

$$H(\omega)=(1-\bar\omega)\big(V^{\mathsf T}-\omega V\big),\qquad \det H(\omega)=(1-\bar\omega)^{2g}\det\big(V-\omega V^{\mathsf T}\big),$$

which is $\Delta(\omega)$ times a factor that does not vanish for $\omega\neq1$.

1. Along $\omega=e^{i\pi t}$, the real function $\det H$ therefore has a zero of order $m$ at a root of multiplicity $m$, and it changes sign there exactly when $m$ is odd.
2. The eigenvalues of the analytic Hermitian family can be chosen analytic in $t$ [Cited: Rellich's theorem; Kato, *Perturbation Theory for Linear Operators*, Ch. II], and none vanishes identically, because $\det H$ has isolated zeros. An eigenvalue that changes sign moves $\sigma$ by $\pm2$, and one that touches zero without changing sign moves it by 0.
3. The sign of $\det H$ changes exactly when an odd number of eigenvalues change sign. So half the change in $\sigma$ is congruent to $m$ mod 2.
4. At a simple root only one eigenvalue can vanish, since two would make $\det H$ vanish to second order. That eigenvalue vanishes to first order, so it changes sign and $\sigma$ changes by exactly $\pm2$. $\square$

**A.13 Surviving matches.**

- (1)⇔(2): $M$ preserves an equivalence $C\rho_1=C\rho_2$ exactly when $CM(\rho_1-\rho_2)=0$, and $\rho_1-\rho_2$ ranges over $\ker C$.
- (2)⇔(3): $P$ maps onto $\ker C$.
- (3)⇒(4): with $C$ of full row rank, put $C^+=C^{\mathsf T}(CC^{\mathsf T})^{-1}$, so that $I-C^+C=P$. Then $CM=CM(C^+C+P)=(CMC^+)\,C$, and $T=CMC^+$.
- (4)⇒(2): $C\rho=0$ gives $CM\rho=TC\rho=0$. $\square$

**A.14 Four-reading certificate (§5.6).** Partial fractions give
$$\frac{1}{y_2-y_1}\Big(\frac{1}{\Delta^2-y_2}-\frac{1}{\Delta^2-y_1}\Big)=\frac{1}{(\Delta^2-y_1)(\Delta^2-y_2)},$$
so $D=\sum_mc_m\,\delta s_mK_m$.

- $D-\beta_{\min}L=\sum_{\rm active}(c_m-\beta_{\min})\,\delta s_mK_m$ and $\beta_{\max}L-D=\sum_{\rm active}(\beta_{\max}-c_m)\,\delta s_mK_m$ are sums of positive semidefinite forms with non-negative weights, which gives the two inequalities.
- For $K_m\succeq0$ and weights $w_m>0$, $x^{\mathsf T}\big(\sum w_mK_m\big)x=0$ iff $x^{\mathsf T}K_mx=0$ for every $m$, iff $K_mx=0$ for every $m$. With every active $c_m>0$, both $D$ and $L$ are such sums over the active channels, so $\ker D=\ker L=\bigcap_{\rm active}\ker K_m$. $\square$

**A.15 Theorem 6.3.** At normal incidence, with time dependence $e^{-i\omega t}$, a homogeneous layer has the characteristic matrix [Cited: Born & Wolf]

$$\begin{pmatrix}\cos\delta&-i\sin\delta/N\\-iN\sin\delta&\cos\delta\end{pmatrix},\qquad\delta=kNd.$$

To first order in $d$, $\cos\delta=1$ and $\sin\delta=kNd$. On the substrate the matrix gives

$$\begin{pmatrix}B\\C\end{pmatrix}=\begin{pmatrix}1&-ikd\\-ikN^2d&1\end{pmatrix}\begin{pmatrix}1\\n_b\end{pmatrix}=\begin{pmatrix}1-ikd\,n_b\\n_b-ikN^2d\end{pmatrix},$$

and the input admittance at the top face is

$$Y_{\rm top}=\frac CB=(n_b-ikN^2d)(1+ikd\,n_b)+O(d^2)=n_b-ikd\,(N^2-n_b^2)+O(d^2),$$

with $r_{\rm top}=(n_0B-C)/(n_0B+C)=(n_0-Y_{\rm top})/(n_0+Y_{\rm top})$.

- **The substrate face.** Referring $r$ to the substrate face multiplies it by $e^{-2ikn_0d}=1-2ikn_0d+O(d^2)$, which changes $r_0=(n_0-n_b)/(n_0+n_b)$ by $-2ikn_0d\,r_0$. Since $\partial r/\partial Y=-2n_0/(n_0+n_b)^2$ at $Y=n_b$, this equals the change made by $\delta Y=ikd\,(n_0^2-n_b^2)$, so $Y_{\rm sub}=n_b-ikd\,(N^2-n_0^2)+O(d^2)$. With $k=\omega/c$ and $Z_0\varepsilon_0=1/c$, $y=Z_0\sigma_s$ for $\sigma_s=-i\omega\varepsilon_0(N^2-n_0^2)d$.
- **The whole-$N^2$ sheet.** It differs from the first-order law by $\delta y=ikd\,n_b^2$ at the top face and $ikd\,n_0^2$ at the substrate face, and so changes $r$ by $\delta r=-2n_0\,\delta y/(n_0+n_b)^2$, which is imaginary for real $n_0$ and $n_b$. With $r_0$ real, the first-order change of $R=|r|^2$ is $2r_0\,\mathrm{Re}\,\delta r=0$: the reflectance agrees to first order and the phase does not. $\square$

# Appendix B — Formal status

**The exact results of this paper, in a public library.** The repository `dicipler-pixel/votkp-lean` proves the paper's exact finite statements in Lean 4 (v4.34.1, Mathlib v4.34.1):

- 57 theorems in five modules: the Smith coordinate, the $\oplus$ addition law, the shell wall and the ladders (21; §§8.1, 8.7, 15.2–15.4); the film echo, its exact circle and the one-radius counterexample (12; Theorems 6.1–6.2); the finite peel theorems, the cumulant witness and the transmission records (18; §5, §15.2); the unit-circle identity of Appendix A.12 (1); and control 41 (5; §18);
- every theorem depends only on the axioms propext, Classical.choice and Quot.sound, and every module is replayed by Lean's independent kernel checker;
- six deliberately false statements fail to compile, each for a mathematical reason: the first shell wall reflecting 1/2, the ladders 1, 2, 6 and 1, 3, 6 sharing a first step, the echo $x=-1/5$ raising the reflectance, the two channel sets sharing a third cumulant, the shared record $T(0)$ fixing the later transmission, and zero entropy at delay 2 excluding the transposed ladder;
- verified at commit `b25c968` (GitHub Actions run 36435706554). It runs with `lake exe cache get`, `lake build` and `python3 scripts/verify.py`.

What it does not prove is listed in the repository's `LIMITATIONS.md`: every computation on data, and the theorems whose proofs use analysis beyond finite algebra (among them Theorems 3.1, 4.1 and 6.3).

**The programme checkpoint.** The finite-algebra layer of the wider Elemental Peeling programme has a separate Lean 4 checkpoint in the author's repository:

- 49 declarations across three modules (30 foundations, 14 force recovery, 5 boundary ledger), Lean 4.33.0;
- commit 6955e48 (run 34691594067) and PR #25 head 7e9f1dd (run 34691846133);
- axioms within {propext, Classical.choice, Quot.sound}, with two false controls rejected.

It covers the finite algebra only. Its source is not part of this package, and its runs are reported from the repository's continuous-integration records, not replayed here.

**A cited machine-checked result.** The theorem of §15.11 is formalized in OpenAI's public repository `openai/math`, with its comparator statement in `lean/ComparatorChallenges/CoulombIonization.lean` and its scope in `lean/docs/263.md`. That scope covers the joint limit and the iterated limits, and excludes convergence at fixed $m$ and the attainment of ground states. It is not part of `votkp-lean` and was not replayed here.

# Appendix C — Ideas held for later

These stay in the programme's record until each is rederived with an operator and a measurement map. None is used in the argument above.

- **Spinor cascade, Clifford layers and monads:** recursive Clifford layers, monads, scale-specific Dirac operators, orientation memory, recursive peel maps and cosmic spin. The question: can successive physical scales be connected by explicit structure-preserving peel maps?
- **Kelvin's vortex atoms:** history in §15.5; no physical map exists.
- **Pressure, volume and principal angles** as the modern "elemental angle".
- **$d/f$ response rank.**
- **Older heuristic coordinates.** The historical $V_H$ element numbers, crossing-number element frequencies and element gaps are heuristic coordinates, not measured constants. The question they point to stays open: does a reproducible low-dimensional response coordinate emerge from common data? Section 8 gives a first answer for family, through the peel shape (§8.2).
- **Boundary offset** as a static moment of a hidden kernel.
- **Nonlinear response** recovering structure that linear susceptibility misses.
- **The refraction layer with relativistic orbitals (§9).**
- **The row as one impedance step (§8.9).** Whether other row-level properties scale with the two end values $IE_1^{\rm alkali}$ and $IE_1^{\rm noble}$.
- **The dual layered Smith volume.** Per-layer records $\{\Gamma_s,|\Gamma_s|,\arg\Gamma_s,\theta_s\}$ stacked over peel depth, with the admissible intersection as the object. The atomic chart here is its real-axis case.

# Appendix D — Test ledger

Kill conditions were fixed before each run: in paper v0.1 §15, in the onion-atlas pre-registration (11:35:18Z), in the run 03 pre-registration (13:56:22Z), in the Snell–Peel and Smith pre-registration (17:02:17Z), in the closing-round pre-registration (17:12:55Z), in the wide-round pre-registration (22:15:53Z), in the nuclear pre-registration (22:57:34Z), and on 24 September in the particle round (00:13Z), round 2 (01:07Z), ADM-01 (08:26Z), TIME-01 (10:02Z), DATA-01 (10:50Z), THIN-01 (12:16Z), RHYTHM-20 (12:58Z), RUSSELL-WAVE (14:43Z), RUSSELL-WAVE-2 (14:50Z) and R7 (16:13Z), and on 25 September G-02 (03:24Z); on 8 October TF-RESID-01 (16:36Z) and STEP-23-01 (16:41Z). Rows marked post-hoc were run after the registered test they follow.

The times rest on internal records. The registration files are fixed by their SHA-256 (first 16 hex digits; full values in `SHA256SUMS_PREREG.txt`):

| File | SHA-256 (first 16) |
|---|---|
| `PREREGISTRATION_RUN03.md` | 5ba89445522479ac |
| `PREREGISTRATION_SNELL_PEEL_01.md` | 0bcc63fba69a1215 |
| `PREREGISTRATION_ONION_ATLAS_01.md` | 978b6afd6fc0a49d |
| `PREREG_CLOSE_01.md` | e48838ba3258acd7 |
| `PREREG_WIDE_01.md` | c185f407aec8c11e as registered; the package ships a copy with two informal headings relabelled (7ce4e8e66d372788) |
| `PREREG_NUC_01.md` | f27cb2cf39c2dfaa |
| `PREREG_PART_01.md` | 97e333b609edcc8d |
| `PREREG_ROUND_02.md` | 70b264a9aa049b70 |
| `PREREG_ADM_01.md` | 473cd0d4cf76ec64 |
| `PREREG_TIME_01.md` | 2308df74354f085c |
| `PREREG_DATA_01.md` | 09413606c99ccb98 |
| `PREREG_THIN_01.md` | 099d083bd259d52e |
| `PREREG_RHYTHM_20.md` | 702f49c35c4c92d0 |
| `PREREG_RUSSELL_WAVE.md` | 6c734cf2bbc6d487 |
| `PREREG_RUSSELL_WAVE_2.md` | 65226d523634acd3 |
| `PREREG_R7.md` | f3c1093c7cb7ab07 |
| `PREREG_G02.md` | 3ce6f9540261e3a5 |
| `PREREG_TF_RESID_01.md` | 8177b47eef8bb7cb |
| `PREREG_STEP_23_01.md` | a902cdb04c1d893e |

*Table 10. Registration files.*

| Test | Kill condition | Result | Verdict |
|---|---|---|---|
| Run 01 group | peel ≤ static | 0.95 vs 0.51 (K = 10; scaling fitted in each fold) | passed |
| Run 01 robustness | peel loses most of 36 variants | 35/36 (scaling fitted in each fold) | passed |
| Run 02 polarizability | peel beats static | 0/9 | peel claim killed; split found |
| Run 03 radius, hardness | peel beats static on any target | static wins; EA mixed | split holds; EA exception |
| α vs IE₁ | R² < 0.5 | R² = 0.906, slope −3.04 | passed |
| Noble resets | < 6/6 per quantity | α, IE₁, no-anion 6/6; radius 4/6 | radius removed |
| Alkali first step | < 6/6 | 6/6 | passed |
| Out-of-period, K = 6 / 10 | peel ≤ static | tie 12/18; 18/18 vs 16/18 | killed at 6; passed at 10 |
| Depth law | a miss outside "outer > K" | none for K ≤ 10; Hf, Ta at 11–12 | killed as universal; holds K ≤ 10 |
| Ridge census | — | 18/36 shrink, 54 vanishes, 28 grows | recorded |
| Snell turning set | no better than window rule | 1 hit vs 6 | killed |
| Snell confusion labels | chance | 0/6 | killed |
| Snell deep ridges | no 28 > 18 | flat | killed |
| Refraction vs reflection | Spearman < 0.3 | 0.61–0.68; detrended 0.02–0.03 | passed as registered; trend only |
| Film echo, calibration | height error > 20% | 0.6%; 12/12 | passed |
| Smith radius, calibration | not separable | 0 errors | passed |
| Smith radius, 171 new cases | accuracy < 85% | 87% (frozen); 99.4% at 0.918–0.926 and 0.96–0.98 held out (post-hoc) | passed |
| First-order echo, 171 cases (post-hoc) | — | 171/171; heights within 3.1% | model check |
| Film baseline $R(200\text{ nm})$ vs $\lvert\Gamma\rvert^2$ (post-hoc) | — | no label changes | recorded |
| Exact film circle (Theorem 6.2) | — | identity to $9\times10^{-13}$; ε-criterion 171/171 | theorem; model check |
| Oblique incidence | — | Airy form = transfer matrix to $6\times10^{-16}$ | identity |
| HOMFLY vs A + J to 12 | first such pair | 0 pairs | survives (≤ 12) |
| HOMFLY vs A + J to 13 (KnotInfo) | census | 0 through 12; 19 pairs at 13 | first pairs at 13 |
| KnotInfo consistency | HOMFLY ≠ Jones/Alexander specialization | 0 of 12,965 | passed |
| Engine vs KnotInfo HOMFLY | mismatch | 0 of 18 | passed |
| CAT-01 categorified rung | a volume-different blind pair left unseparated | 233 of 253 (≤ 12) | killed; thin same-signature pairs 0 of 2,525 separated |
| Adjoint Jones, five pairs | equal with different volume | 5/5 separated and ordered | passed |
| Held-out 11 / 12 crossings | error > 10% | 2.85% / 2.94% (random among hyperbolic knots whose SnapPy braid word has at most 6 strands; none reached the 150 s limit) | passed |
| Phase 8π/15 | a better far phase | best found | passed |
| Colour vs ordinary Jones | ordinary ≥ 0.992 | 0.982 | passed, small margin |
| Colour ladder | J₄-blind different-volume pair | 0 of 21 | passed |
| A-polynomial, 4₁ | integral ≠ Vol | 4×10⁻¹⁶ | passed |
| π·m(A), 5₂ | difference > 10⁻⁸ | 10⁻¹⁰ | passed |
| P₁ integrality | non-integer | integer; 4₁: 0 | passed |
| Energy vs Q (Sutcliffe) | not monotone | monotone | passed |
| Nuclear magic ridges | < 5/6 above the 90th pct | 6/6 (measured), 5/6 (with extrapolated) | passed; reproduction |
| NUC-01 nuclear shape | shape fails to beat $N_pN_n$ and $\delta V_{pn}$ | 0.65 vs 0.83 ($N_pN_n$) | killed |
| NUC-01 level → charge radius | level fails to beat shape in both models | 1 of 2 | killed |
| Nuclear shell evolution (4-point) | any of four fails, measured-only | no measured coverage at exotic cells | killed on coverage; raw step supports all four (post-hoc) |
| f-block cross-series | ≤ 3/14 both ways | 2–3/14 | killed |
| Matter-wave slab echo | closed form ≠ transfer matrix | 3.5×10⁻¹⁶; echo 400/400 | passed; reproduction |
| H-01 echo weight as separator | $\lvert1-\Gamma^2\rvert$ fails to beat $\lvert\Gamma\rvert$ held out | 0.743 vs 0.96–0.98 | killed |
| P-01 tight-knot lengths vs pure-gauge lattice (an extension of the published fit) | ratio > 3σ from lattice, per length set | corrected 3.1σ; uncorrected 2.4σ | extension killed with corrected lengths; survives with uncorrected |
| P-02 constituent axis | — | H⁻ 2.892, D⁻ 2.892, Ps⁻ 3.036 | reproduction |
| NUM-01 numerators | numerator fails to beat denominator | 0.392 vs 0.267 (final parse; two parser corrections, same verdict, in NUM_01_RESULTS) | killed |
| Order of peeling | associator ≠ 0 on atoms | 2×10⁻¹⁶ | identity; zero-phase stacks telescope (10⁻¹⁶); film order effect up to 0.16 in R |
| DATA-01 measured-only arm | — | no training element beyond K = 5, no period-6 test element beyond K = 6 | not possible with present data |
| DATA-01 perturbation, period 6 | median < 16/18 or 5th pct < 14/18 at K = 10 | median 17/18, 5th pct 15/18; 18/18 in 14% of draws | passed |
| DATA-01 perturbation, run 01 | median < 0.90 at K = 10 | 0.918 | passed |
| Gold metamer, CIELAB | — | ΔE*ab 8.60, ΔE00 8.27 after gold (D65 white); 7.4–9.2 across 14 experiment-based gold datasets, 3.0 for the energy-loss set (post-hoc) | model target |
| Singular-vector test pair | — | σ_max(CMP) = 5.38×10⁻³; published pair 43% of it; flat-baseline ΔE*ab 18.4 vs 5.3; neutral filter 10⁻¹⁶ | design tool |
| THIN-01 continuous films | same side of bulk < 13/15 or median \|ΔR\| > 0.02 | 11/15; median 0.010 | killed on side of bulk (sample-to-sample bulk spread) |
| THIN-01 percolation range | thin median \|ΔR\| ≤ 2× thick | 1.3× (relative 12% vs 1.6%, post-hoc) | killed |
| THIN-01 10–20 nm films (descriptive) | — | median \|ΔR\| 0.014; same side 6/6 | recorded |
| 35 nm films (post-hoc; missed by the registration) | — | \|ΔR\| 0.02–0.07; same side 5/6 | recorded |
| Gold labels, all local datasets (post-hoc) | — | rise at 450 nm in 15 of 15; none at 650; two rises below 10⁻³ at 550 | recorded |
| SIG-01 signature function | separates none of 2,525 | 1: $13a_{3542}$ / mirror of $13a_{4018}$, certified exactly | survives, thinly |
| SIG-02 torus maxima | a torus knot not the maximizer at some n | unique maximizer at every n that has one | survives |
| WALL-01 walls | an entry away from a root | 0 of 17,360 | reproduction |
| Parity at a wall | — | simple roots 16,656/16,656 change by ±2; parity rule in every entry | theorem, checked |
| A-polynomial at L = 1 | a simple root missing | none (3 knots); extra $u=-1$ | three knots only |
| TIME-01a torus counts | count ≠ \|σ\|/2 | 135/135 | passed |
| TIME-01b pump | charge per cycle off an integer by > 10⁻³ | Chern 1.000000; real time 0.99895 as registered (first-order sampling, the same at T = 50 and 200); 1.00014–1.00016 with midpoint sampling (post-hoc) | Chern passed; real-time run missed by 1.05×10⁻³ as registered, traced to sampling; reproduction |
| TIME-01c 13-crossing window | no representation inside | 1 per knot (3 near the upper wall); none below | passed; counts above the window incomplete |
| TIME-01d/e longitudes (post-hoc) | — | θ/2π = −0.0145346 vs −0.0171689 at α = 0.11247 | numerical, not interval-certified |
| Split of the peel step (Theorem 8.2) | — | 5,714 steps to 4×10⁻¹⁶; walls 3/5 … 13/85 exact | identity |
| RHYTHM T01 shell share, Z 87–110 | < 50% | 0.846 (NIST computed values) | passed |
| RHYTHM T02 one screening quantum | max/min > 1.5 | 1.90 | killed |
| RHYTHM T03 column law, period 6 | median error > 10% | 7.5% (32 stages) | passed |
| RHYTHM T04 Pt, Au, Hg | ratio > 2 | 2.28 | killed |
| RHYTHM T05 Fr and Ra | a miss > 0.3 eV | 0.55 and 0.99 eV; gaps of 1.55 and 2.14 eV at 119 and 120 | killed |
| RHYTHM T06 Janet ridges | Janet ≤ noble | 0.004 vs 0.477 | killed (Janet) |
| RHYTHM T07 octave of eight | < 50% for Z 21–86 | 0.00 (1.00 for Z 3–20) | killed |
| RHYTHM T08 swing ratio | a ratio > 30% from the mean | 0.657–0.909, mean 0.813 | passed |
| RHYTHM T09 twice Slater | outside 0.70 ± 0.15 | 1.160 | killed |
| RHYTHM T10 magic vs oscillator | < 2× | 0.198 vs −0.011 | passed; reproduction |
| RHYTHM T11 resistivity | level ≤ shape | 0.709 vs 0.970 (as run 3.068 vs 0.985, with five resistivity lower bounds read as values; corrected in the loader); two other handlings pass (5.03 vs 0.985; 1.109 vs 1.052) | killed |
| RHYTHM T12 molar volume | level ≤ shape | 0.414 vs 0.231 | passed |
| RHYTHM T13 hydrogen-like radius | loses on either radius | 0.164 vs 0.087; 0.220 vs 0.104 | killed |
| RHYTHM T14 stiffness slope | outside [1.2, 2.2] | 1.31 (9 metals) | passed |
| RHYTHM T15 surface Γ(550 nm) | solid ≥ atom | 0.0855 vs 0.0993 (34 metals) | passed |
| RHYTHM T16 superheavy groups | ≤ 4 of 7 | 4 of 7 (Mt, Ds no data, counted as misses; the registration did not say how missing data count) | killed |
| RHYTHM T17 Madelung anomaly | anomalous ≤ normal | 0.854 vs 0.713 | passed |
| RHYTHM T18 equal octaves | both octave rhythms worse | 0.125 and 0.157 vs 0.052 | killed |
| RHYTHM T19 half-filled dip | ≤ 3 of 5 | 3 of 5 | killed |
| RHYTHM T20 one key | < 3 of 4 | 1 of 4 | killed |
| RUSSELL T1 crest | < 5 of 5 | 5 of 5 (zone 13 of 17 in rows 4–5) | passed (weak; partly seen) |
| RUSSELL T2 contraction to tone 4 | ≤ 3 of 5 | 0 of 5 | killed |
| RUSSELL T3 wave vs neighbours | wave ≥ neighbours | 61.4 vs 47.5 kJ/mol | killed |
| RUSSELL T4 one wave per row | one wave worse | 130.4 vs 58.9 kJ/mol | killed |
| RUSSELL T5 two heights | either trend fails | 521 → 208; 505 → 865 kJ/mol | passed (partly seen) |
| RUSSELL T6 group left out | wave ≥ neighbours | 61.4 vs 47.5 (identical to T3 by construction) | killed as run; no independent information |
| RUSSELL T7 melting point | wave ≥ neighbours | 275 vs 194 K | killed |
| RUSSELL T8 two cuts of the onion | < 80% | 3 of 4 measured; 18 of 24 all grades (post-hoc) | killed |
| RUSSELL-2 S1 melting scale | CV > 0.10 or not best | 0.163 | killed |
| RUSSELL-2 S2 stiffness scale | CV > 0.10 or not best | 0.475 | killed |
| RUSSELL-2 S3 one constant | > 1.1× five heights | 25.9 vs 27.5 kJ/mol | passed (same data) |
| Row-swing candidate (post-hoc) | — | CV 0.031; beats the family average, 25.9 vs 43.8 | candidate |
| R7 row-7 forecast | Fr or Ra outside tolerance | Fr not tabulated; Ra −27% (tolerance 36%) | not testable |
| Colour-3 certificate, 21 pairs | a coefficient differs | 21 of 21 equal as Laurent polynomials (14 direct, 7 mirrored); $J_4$ differs in 21 of 21 (mod $2^{31}-1$) | certified |
| Theorem 3.1(4), output-preserving summaries | — | proof in A.1; $F=0$ shows the hypothesis is needed; 200 of 200 exact random checks | proved |
| Four-reading certificate, side condition | — | $D\succeq0$ with the predicted kernel in 2,000 of 2,000 with probes below every pole; with three poles between the probes the bounds hold and $D\succeq0$ in 0 of 2,000 | proved; condition needed |
| Shell split as explained variance (post-hoc) | — | $R^2$ 0.70 ($Z\le86$), 0.59 (87–110); out of sample 0.52 | recorded |
| DATA-01 error models (post-hoc) | — | median / 5th percentile: Gaussian 17/15, uniform 17/16, shared per element 18/17 | recorded |
| Level and strongest line (post-hoc) | — | correlation 0.90; together 0.228 vs 0.282 and 0.267 | recorded |
| Row swing, one row held out (post-hoc) | — | largest miss 6.5%; other scales 18.5–50% | candidate |
| Russell fourth tone on radii (post-hoc) | — | strictly smallest at tone 4 in 0 of 5 rows (covalent and atomic) | fails on both |
| Column misses and inner-shell insertion (post-hoc) | — | sign in 20 of 22; $(Z\alpha)^2$ correlation 0.03 pooled, 0.58 within groups 1, 2, 11, 12 | reproduction |
| Mass-5 and mass-8 gaps on the chart | — | $|\Gamma|$ = 1.074, 1.220, 1.025 | exact placement |
| P-01 against the 2020 continuum (post-hoc) | — | first ratio 1.437 vs 1.303 and 1.275 | fails with both length sets |
| Glueball one-parameter changes (post-hoc) | — | constant −37%, third ratio +22%; power +25%; per loop +8–9%; loop families fit by construction | each fits the first ratio by construction; all but the loop-family split then miss the third by 8–25% |
| G-02 glueball sector (registered 03:24Z) | median error > 5% for both length sets | $J^{++}$ sector 9.4% and 10.4%; $0^{++}$ tower 24.2% and 25.9% (uncorrected, corrected) | killed on every arm |
| G-02 one-parameter readings (post-hoc) | — | fitted on $2^{++}/0^{++}$; per-loop $-c/\ell$: $0^{++*}$ within 0.6% and 1.5%, $2^{++*}$ missed by 6.7%; no form within 5% of both later terms | lead, not a test |
| G-02 base rate of a 0.5% match (registered, reported) | — | 6 of 19 ratios in [1.2, 2.0]; chance 0.125 | recorded |
| Row swing on NIST-JANAF, rows 2–3 (post-hoc) | — | heights −0.21% and −0.10%; predicted within +0.07% and −1.05% | compilation check |
| Theorem 6.3, thin end against the exact film formula | — | exact to order $d$ at both faces (symbolic); gold at 450, 550 and 650 nm: error $4.5$–$6.8\times10^{-4}$ at 1 nm, falling as $d^2$ | proved |
| Loop basis against hydrogen energies | — | affine map through $n=1,2$ misses $n=3$ by $\tfrac{10}{9}$; SU(3) plaquette element $-\kappa/2$ | recorded |
| WALL-RESIDUE-01 form 1 (registered 6 October) | any row with Spearman$(x,\text{group})>-0.8$ | $-1.000$ in rows 2–6 | passed; implied by form 2 |
| WALL-RESIDUE-01 form 2 (registered 6 October) | CV of $\Delta Z_{\rm eff}>10\%$ in two or more rows | 3.6, 10.4, 106, 74, 97% | killed as written; two wall kinds found |
| F-WALL-01 (registered 6 October) | 4f jump outside the p–d interval in more than 2 of the Tl–Rn set | outside in 6 of 6; negative in all 12 row-6 elements | killed; recorded as a control |
| FIVE-EIGHTHS-01 (registered 6 October) | residual exponent outside 3.5–4.5 over $Z=10$–40 | 4.30 (4.33 over 40–86) | passed; cause identified |
| Run 03 with the 2022–2025 affinities | any verdict flips | EA 4/9 unchanged; hardness 6 → 5 significant for static | no flip; one count reissued |
| Polarizability fit on the 2025 table | slope moves beyond its uncertainty | column identical for $Z\le60$ | unchanged; edition cited |
| Thomas–Fermi constant, two routes | — | unit-price field $q=5.2211$, $a_{\rm TF}=1.2875$ eV; classical ion extrapolates to 1.016 of the prediction | computed |
| Bare $m^{7/3}$ law on NIST, $Z=70$–86 (post-hoc) | — | 2.74–2.94 times the limit at $m=4$–20; Thomas–Fermi ion 1.62–2.35 | regime not reached |
| Finite-$Z$ Thomas–Fermi envelope, $Z=30$–86 (post-hoc) | — | median NIST ÷ TF 3.94 at $m=1$, 1.21 at $m=20$, 1.16 at $m=24$ | recorded |
| TF-RESID-01 statement 1 (registered 8 October) | residual < raw at $K=10$ | 0.951 vs 0.951 | passed |
| TF-RESID-01 statement 2 (registered 8 October) | envelope > 0.20 at $K=10$ | 0.000 | passed |
| TF-RESID-01, static level minus envelope (recorded) | — | 0.529, 0.646, 0.721 at $K=3$, 6, 10 | recorded |
| In-shell steps against the limiting step, $Z=50$–86 (post-hoc) | — | medians 1.039 and 1.088 | seen in Figure 30c |
| STEP-23-01, $Z=87$–103 (registered 8 October) | median outside [0.85, 1.20] | 1.051 (1,225 steps; all theoretical stages) | passed |

# Appendix E — Literature

**Read at source:**

- BESIII Collaboration, *Lightest $0^{-+}$ glueball as dominant constituent of $X(2370)$*, arXiv:2607.20366 (2026): the abstract and results, read on 25 September 2026.
- D. Ben, L.-K. Yang, B.-S. Zou, *On the nature of $X(2370)$*, arXiv:2609.01342v2 (2026): the abstract and its reading of the BESIII argument, read on 25 September 2026.
- M. Mathur, T. P. Sreeraj, *Canonical transformations and loop formulation of SU(N) lattice gauge theories*, Phys. Rev. D 92 (2015) 125018, arXiv:1509.04033: the abstract (the map into hydrogen-atom Hilbert spaces and the role of SO(4,2)); the body was not read, and the label $n=2j+1$ is the standard SO(4) labelling of hydrogen's levels.
- C. Hughes, V. Jejjala, P. Ramadevi, P. Roy, V. K. Singh, *Colored Jones polynomials and the volume conjecture*, arXiv:2502.18575 (2025).
- J. Craven, V. Jejjala, A. Kar, *Disentangling a deep learned volume formula*, JHEP 06 (2021) 040.
- P. Dłotko, D. Gurnari, R. Sazdanovic, *Data-driven perspectives on knot invariants*, arXiv:2503.15103 (2025).
- N. Dunfield, S. Garoufalidis, A. Shumakovitch, M. Thistlethwaite, *Behavior of knot invariants under genus 2 mutation*, NYJM (2010).
- A. Stoimenow, T. Tanaka, arXiv:math/0607794.
- D. Boyd, F. Rodriguez-Villegas, *Mahler measure and volumes in hyperbolic space*, arXiv:math/0401010.
- P. Sutcliffe, *Knots in the Skyrme–Faddeev model*, Proc. R. Soc. A 463 (2007) 3001.
- V. F. R. Jones, Ann. Math. 126 (1987) 335.
- C. Lyu, C. H. Keitel, Z. Harman, *Periodic table for highly charged ions*, Phys. Rev. Research (2025), arXiv:2504.11237.
- R. L. DeKock, J. R. Strikwerda, E. X. Yu, Chem. Phys. Lett. 547 (2012) 120.
- P. Schwerdtfeger, J. K. Nagle, Mol. Phys. 117 (2019) 1200.
- C. Du, Z. Chen, L. Zhang et al., *Trefoil polymers from a knotted synthon*, Nature Chemistry (2026).
- D. P. Couto, Q. Lin, J. B. M. Whittingham, D. J. Tetlow, J. Zhong, P. Howlader, D. A. Leigh, JACS 147 (2025) 33304.
- X. Chen … F. Zheng, *Laser-induced nucleation of magnetic hopfions*, Nature Physics (2026).
- S. Kasai, S. Okumura, Y. Motome, *Controlling knot topology in magnetic hopfions via spin-orbit torque*, APS Open Science 1, L000007 (2026).
- Hall, Tai, Kauffman, Smalyukh, *Fusion and fission of particle-like chiral nematic vortex knots*, Nature Physics 22 (2026) 103.
- T. Ekholm, V. Shende, *Colored HOMFLYPT counts holomorphic curves*, PNAS (2025).
- K. Kawagoe, J. Geom. Phys. (2025).
- Kim et al., quantum metric of black phosphorus, Science (2025).
- Au surface response, PNAS (2025).
- R. B. Bista et al., *Real-space dynamic electron correlation in beryllium*, arXiv:2601.20814.
- P. B. Johnson, R. W. Christy, PRB 6 (1972) 4370.
- A. D. Rakić et al., Appl. Opt. 37 (1998) 5271.
- refractiveindex.info database.
- NIST Atomic Spectra Database.
- Knot Atlas.
- F. G. Kondev, M. Wang, W. J. Huang, S. Naimi, G. Audi, NUBASE2020, Chinese Physics C 45 (2021) 030001 (via pynucastro).
- T. Otsuka, A. Gade, O. Sorlin, T. Suzuki, Y. Utsuno, Rev. Mod. Phys. 92 (2020) 015002.
- F. Wienholtz et al., Nature 498 (2013) 346; D. Steppenbeck et al., Nature 502 (2013) 207; Liu, Chen, Browne, arXiv:2412.17588.
- Y. Guo, L. F. Pašteka, E. Eliav, A. Borschevsky, arXiv:2107.02164 (Og); arXiv:2509.05509 (element 119; its abstract re-read for the 4.7839(56) eV value, author list not re-checked); T. K. Sato et al., Nature 520 (2015) 209 (Lr); V. Pershina 2008 (Og polarizability); Mewes et al., Angew. Chem. 2019.
- W. Russell, *The Universal One* (1926), archive.org item UNIVERSALONE: the first 42% of the full text, whole-book searches for “octave” and “hydron”, and two full pages (§8.9, Table 5).

**Read at source for §15.11:** OpenAI, *Generalized ionization energies for full Coulomb atoms*, OpenAI Math Release preprint, 24 September 2026, released 6–7 October 2026 at github.com/openai/math (OpenAI 2026a): the full text, read on 8 October 2026, with the repository's Lean scope note `lean/docs/263.md` and comparator file.

**Also read at source:** Vigoureux; Monzón & Sánchez-Soto; Einstein; Hanson et al.; Lykke et al.; Michishio et al.; Grigorescu & Drake; Ahmadi et al.; Thomson; Kragh; Faddeev & Niemi; Battye & Sutcliffe; Buniy & Kephart; Buniy, Cantarella, Kephart & Rawdon; Cantarella, Kusner & Sullivan; Morningstar & Peardon; Ghosh et al.; Di Luca et al.; Matchev & Verner; Lin & Wang; PDG; Yao et al.; Bista et al.; Nakashima & Nakatsuji.

**Confirmed by title and venue only:** Feshbach; the two Nat. Commun. papers; Clark, Morrison & Walker; Lee; Ozsváth & Szabó; Manolescu & Ozsváth; Wehrli; Bloom; Morton; Cakirli & Casten; Allen & Healy; Rellich; Kato; Grassmann; Bujack et al.; Hövel, Gompf & Dressel; Kossoy et al.; the optical-constant sources of §6.4 (Olmon et al.; McPeak et al.; Babar & Weaver; Werner et al.; Yakubovsky et al.; Rosenblatt et al.; Lemarchand; Ciesielski et al.; Hagemann et al.; Magnozzi et al.), through their database entries; Bondi; Tait; Skyrme; Adkins, Nappi & Witten; Levine; Tristram; Lin; Herald; Cooper, Culler, Gillet, Long & Shalen; Laughlin; Thouless; Rice & Mele; Fukui, Hatsugai & Suzuki; Born & Wolf.

- H. Feshbach, *Unified theory of nuclear reactions*, Ann. Phys. 5 (1958) 357.
- *Bridging the gap between molecules and materials in quantum chemistry with localized active spaces*, Nat. Commun. (2025), doi:10.1038/s41467-025-65846-1.
- *A multi-resolution systematically improvable quantum embedding scheme for large-scale surface chemistry calculations*, Nat. Commun. (2025), doi:10.1038/s41467-025-64374-2.
- D. Clark, S. Morrison, K. Walker, *Fixing the functoriality of Khovanov homology*, Geom. Topol. 13 (2009) 1499.
- C. Manolescu, P. Ozsváth, *On the Khovanov and knot Floer homologies of quasi-alternating links*, arXiv:0708.3249.
- S. Wehrli, *Mutation invariance of Khovanov homology over $\mathbb F_2$*, arXiv:0904.3401; J. Bloom, *Odd Khovanov homology is mutation invariant*, arXiv:0903.3746.
- E. S. Lee, *The support of the Khovanov's invariants for alternating knots*, arXiv:math/0201105; P. Ozsváth, Z. Szabó, *Heegaard Floer homology and alternating knots*, arXiv:math/0209149.
- R. B. Cakirli, R. F. Casten, *Direct empirical correlation between proton-neutron interaction strengths and the growth of collectivity in nuclei*, PRL 96 (2006) 132501 ($\delta V_{pn}$; the $N_pN_n$ scheme is Casten's); P. Möller et al., FRDM2012 masses and deformations (model label for NUC-01).
- C. Livingston, A. H. Moore, KnotInfo and LinkInfo, database_knotinfo 2026.9.1.
- D. C. Morton, ApJS 130 (2000) 403; ApJS 149 (2003) 205 (via linetools 0.3.2).
- J. M. Vigoureux, JOSA A 9 (1992) 1313; J. M. Vigoureux, Ph. Grossel, Am. J. Phys. 61 (1993) 707.
- J. J. Monzón, L. L. Sánchez-Soto, JOSA A 16 (1999) 2013; JOSA A 16 (1999) 2786; T. Yonte et al., JOSA A 19 (2002) 603.
- J. C. Allen, D. M. Healy, in *Modern Signal Processing*, MSRI Publ. 46 (2004) 1.
- A. Einstein, Ann. Phys. 17 (1905) 891; H. Bondi, *Relativity and Common Sense* (1964).
- R. Hanson et al., Rev. Mod. Phys. 79 (2007) 1217.
- J. R. Lykke, K. K. Murray, W. C. Lineberger, PRA 43 (1991) 6104; Michishio, Kuma, Nagata, Nagashima, PRL 125 (2020) 063001; M. Grigorescu, G. W. F. Drake, arXiv:physics/0303095; H. Nakashima, H. Nakatsuji, J. Chem. Phys. 127 (2007) 224104.
- M. Ahmadi et al. (ALPHA), Nature 557 (2018) 71.
- W. Thomson, Proc. R. Soc. Edinb. 6 (1867) 94; P. G. Tait, Trans. R. Soc. Edinb. 28 (1877) 145; H. Kragh, Centaurus 44 (2002) 32.
- L. Faddeev, A. J. Niemi, Nature 387 (1997) 58; PRL 82 (1999) 1624; R. A. Battye, P. M. Sutcliffe, PRL 81 (1998) 4798.
- R. V. Buniy, T. W. Kephart, Phys. Lett. B 576 (2003) 127; R. V. Buniy, J. Cantarella, T. W. Kephart, E. J. Rawdon, PRD 89 (2014) 054513.
- J. Cantarella, R. Kusner, J. Sullivan, Invent. Math. 150 (2002) 257; T. Ashton, J. Cantarella, M. Piatek, E. Rawdon, Exp. Math. 20 (2011) 57.
- C. Morningstar, M. Peardon, PRD 60 (1999) 034509; A. Athenodorou, M. Teper, JHEP 11 (2020) 172.
- B. Ghosh et al., Nature Physics (2025), doi:10.1038/s41567-025-02960-3; M. Di Luca et al., Nature Physics (2026), doi:10.1038/s41567-026-03412-2.
- K. T. Matchev, S. Verner, arXiv:2505.05607; T. H. R. Skyrme, Proc. R. Soc. A 260 (1961) 127; G. S. Adkins, C. R. Nappi, E. Witten, Nucl. Phys. B228 (1983) 552; F. Lin, X. Wang, arXiv:2601.20274.
- Particle Data Group, *Searches for quark and lepton compositeness* (2025); R. Yao et al., PRL 134 (2025) 183402.
- J. Levine, *Knot cobordism groups in codimension two*, Comment. Math. Helv. 44 (1969) 229; A. G. Tristram, *Some cobordism invariants for links*, Proc. Camb. Phil. Soc. 66 (1969) 251.
- X.-S. Lin, *A knot invariant via representation spaces*, J. Differential Geom. 35 (1992) 337; C. M. Herald, *Flat connections, the Alexander invariant, and Casson's invariant*, Comm. Anal. Geom. 5 (1997) 93.
- D. Cooper, M. Culler, H. Gillet, D. D. Long, P. B. Shalen, *Plane curves associated to character varieties of 3-manifolds*, Invent. Math. 118 (1994) 47.
- R. B. Laughlin, PRB 23 (1981) 5632; D. J. Thouless, PRB 27 (1983) 6083; M. J. Rice, E. J. Mele, PRL 49 (1982) 1455; T. Fukui, Y. Hatsugai, H. Suzuki, J. Phys. Soc. Jpn. 74 (2005) 1674.
- M. Born, E. Wolf, *Principles of Optics* (Cambridge University Press), the characteristic matrix of a stratified medium.
- F. Rellich, analytic perturbation of Hermitian families; T. Kato, *Perturbation Theory for Linear Operators* (Springer), Ch. II.
- L. M. Mentel, *mendeleev*, version 1.3.0: NIST ASD ionization energies with NIST's per-stage flags, uncertainties and references.
- H. Grassmann, *Zur Theorie der Farbenmischung*, Ann. Phys. 165 (1853) 69.
- R. Bujack, E. Teti, J. Miller, E. Caffrey, T. L. Turton, *The non-Riemannian nature of perceptual color space*, PNAS 119 (2022) e2119753119.
- H. Hövel, B. Gompf, M. Dressel, *Dielectric properties of ultrathin metal films around the percolation threshold*, PRB 81 (2010) 035402; Kossoy et al., *Optical and structural properties of ultra-thin gold films*, Adv. Optical Mater. (2015), arXiv:1409.7338.
- Gold optical constants (via refractiveindex.info): R. L. Olmon et al., PRB 86 (2012) 235147; K. M. McPeak et al., ACS Photonics 2 (2015) 326; S. Babar, J. H. Weaver, Appl. Opt. 54 (2015) 477; W. S. M. Werner, K. Glantschnig, C. Ambrosch-Draxl, J. Phys. Chem. Ref. Data 38 (2009) 1013; D. I. Yakubovsky et al., Opt. Express 25 (2017) 25574 and Adv. Mater. Interfaces 6 (2019) 1900196; G. Rosenblatt et al., PRX 10 (2020) 011071; F. Lemarchand (private communication via the database; method in L. Gao, F. Lemarchand, M. Lequime, Thin Solid Films 2011); A. Ciesielski et al., Surf. Sci. 674 (2018) 73; H.-J. Hagemann, W. Gudat, C. Kunz, JOSA 65 (1975) 742; M. Magnozzi et al., Nanoscale 11 (2019) 1140.

**Data used:** NIST ASD ionization energies with their grades, and mendeleev's own tables of atomization enthalpy, melting point and radii (mendeleev 1.3.0); the pymatgen 2024.8.9 element table (resistivity, molar volume, bulk modulus; mostly WebElements); refractiveindex.info optical constants; NUBASE2020 masses and half-lives; atomic radii of Slater (1964) via mendeleev; covalent radii of Pyykkö and Atsumi via mendeleev.

**Cited from knowledge, not re-read at source:**

- J. Newlands, law of octaves (1864–65).
- L. Meyer, atomic-volume curve (1870).
- H. G. J. Moseley, X-ray spectra and atomic number (1913–14).
- C. Janet, left-step periodic table (1928).
- J. C. Slater, screening constants (1930).
- A. Unsöld, Ann. Phys. (Leipzig) 387 (1927) 355 (first-order energy of the two-electron atom; the 5/8).
- E. A. Hylleraas, Z. Phys. 65 (1930) 209 (the $1/Z$ expansion of the two-electron atom).
- C. W. Scherr and R. E. Knight, Rev. Mod. Phys. 35 (1963) 436 (coefficients of the $1/Z$ expansion; not read at source; the three coefficients used are checked against the helium and lithium stages in §15.10).
- OpenAI, *Uniform excess charge for Coulomb molecules and the outer radius of neutral atoms*, OpenAI Math Release preprint, 24 September 2026 (OpenAI 2026b); its statements as quoted in OpenAI 2026a and the repository index.
- P. Bénilan and H. Brezis, *Nonlinear problems related to the Thomas–Fermi equation*, J. Evol. Equ. 3 (2004) 673 (the weak-ionization law in Thomas–Fermi theory, as cited by OpenAI 2026a).
- E. H. Lieb and B. Simon, *The Thomas–Fermi theory of atoms, molecules and solids*, Adv. Math. 23 (1977) 22.
- J. P. Solovej, Invent. Math. 104 (1991) 291; Ann. Math. 158 (2003) 509; *A new look at Thomas–Fermi theory*, Mol. Phys. 114 (2016) 1036.
- L. A. Constantin, J. C. Snyder, J. P. Perdew, K. Burke, *Ionization potentials in the limit of large atomic number*, arXiv:1006.3251 (seen in a search listing only).
- W. A. Harrison, Pure Appl. Chem. 61 (1989) 2161 (cohesion from atomic term values; the alkali-halide rule).
- P. Schwerdtfeger and J. K. Nagle, 2025 Table of Polarizabilities (1 September 2025).
- C. Ning and Y. Lu, J. Phys. Chem. Ref. Data 51 (2022) 021502 (electron affinities).
- Zhang, Lu, Tang and Ning, J. Chem. Phys. 158 (2023) 084303 (Sc and Y affinities).
- Maier et al., Nat. Commun. 16 (2025) 9576 (Cl affinity).
- Clausen et al., Phys. Rev. A 111 (2025) 012817 (helium $2\,^3S_1$ ionization energy).
- A. Kramida, Yu. Ralchenko, J. Reader and NIST ASD Team, NIST Atomic Spectra Database ver. 5.12 (2024).
- M. Goeppert Mayer, Phys. Rev. 75 (1949) 1969; O. Haxel, J. H. D. Jensen, H. E. Suess, Phys. Rev. 75 (1949) 1766.
- J. Friedel, in *The Physics of Metals*, ed. J. M. Ziman (1969): d-band cohesion.
- W. A. Harrison, *Electronic Structure and the Properties of Solids* (1980).
- M. Perey, francium (1939).
- A. Borschevsky, V. Pershina, E. Eliav, U. Kaldor, Phys. Rev. A 87 (2013) 022502 (element 120, $IP_1=5.851$ eV).
- G. Gamow, Z. Phys. 51 (1928) 204 (decay by barrier penetration).
- H. Feshbach, C. E. Porter, V. F. Weisskopf, Phys. Rev. 96 (1954) 448 (the nuclear optical model).
- N. Isgur, J. Paton, Phys. Rev. D 31 (1985) 2910 (the flux-tube model).
- P. Pyykkö, Chem. Rev. 88 (1988) 563 (relativistic effects in chemistry; the colour of gold).
- R. E. Grisenti et al., Phys. Rev. Lett. 85 (2000) 2284 (the helium dimer).
- J. C. Slater, J. Chem. Phys. 41 (1964) 3199 (atomic radii).
- A. Athenodorou, M. Teper, JHEP 11 (2020) 172: the continuum $0^{++}$ mass, 3.405(21), confirmed in their text; the other continuum masses of their Table 17 from a transcription of the printed table in an external review (`g02_primary_source.json`; the review's script, `audit_v10_g02.py`, holds all twenty values), not read here.
- BESIII Collaboration, Phys. Rev. Lett. 132 (2024) 181901 (the spin and parity of $X(2370)$).
- J. Kogut, L. Susskind, Phys. Rev. D 11 (1975) 395 (Hamiltonian lattice gauge theory).
- M. W. Chase, *NIST-JANAF Thermochemical Tables*, 4th ed., J. Phys. Chem. Ref. Data Monograph 9 (1998): the gas-atom enthalpies of rows 2 and 3, as transcribed in an external review with their table sources.
- P. M. Melvin, H. R. Morton, Commun. Math. Phys. 169 (1995) 501 (the coloured Jones function and the leading term of its expansion).
- D. Bar-Natan, S. Garoufalidis, Invent. Math. 125 (1996) 103 (proof of the Melvin–Morton–Rozansky conjecture).
- L. Rozansky, Adv. Math. 134 (1998) 1 (the universal R-matrix, the Burau representation and the Melvin–Morton expansion: the integer numerators $P_n$).
- K. Habiro, Geom. Topol. Monogr. 4 (2002) 55 (the cyclotomic form of the coloured Jones function, used for the figure-eight knot in §11.1 and §13.4).
- The d-block and lanthanide contractions (standard inorganic chemistry); the negative electron affinity of helium.

# Appendix F — Scripts

- **Elemental:** `chk_optics.py`, `chk_ie.py`, `chk_math.py`, `chk_step3.py`, `onion_atlas_01*.py`, `onion_atlas_02.py`, `run03.py`, `tl_robust.py`, `th_ridge60.py`, `c1_depth.py`.
- **Optics and Smith:** `c2_film.py`, `c3_general.py`.
- **Snell:** `slater_geom.py`, `run_snell.py`, `s3_and_null.py`.
- **Knots:** `homfly.py`, `scan10.py`, `scan_11_12.py`, `scan_part.py`, `tj_merge12.py`, `exact_poly.py`, `exact_links.py`, `chk_ratmap.py`, `colored_jones.py`, `ta_*.py`, `tk*_holdout.py`, `tn_phase.py`, `c4_ladder12.py`, `j4_sparse.py`, `tf_mmr2.py`, `chk_geom.py`, `chk_fig8.py`.
- **Wide round:** `nuc_onion.py`, `nuc_posthoc.py`, `fig_nuc.py`, `fblock.py`, `matter_wave.py`.
- **Particles and round 2:** `nuc01.py`, `h01_lorentz_separator.py`, `h01b_midpoint.py`, `p01_p02.py`, `chk_gpt_0923.py`, `num01_parse.py` (it reads the two Morton tables shipped in `work/numer/src/linetools/data/lines/`), `num01_run.py`, `load_ki.py`, `cat01_hom13.py`, `cat01_mechanism.py`, `cat01_partition.py`, `verify_hom13.py`, `hom13_detail.py`.
- **Running the scripts.** The package runs from any location: `python run.py work/<folder>/<script>.py` runs a script from its own folder with the package root set, and `requirements.txt` pins the Python packages used. Twelve scripts rerun from relocated copies reproduced their stored outputs exactly, and two more ran and matched the paper (`relocation_test_output.txt`).
- **Rhythm, octaves and the split:** `rdata.py`, `rhythm_explore.py`, `spacing_candidates.py`, `blockA.py` and `blockB.py` (with `PREREG_RHYTHM_20.md`; `RHYTHM_AS_RUN=1` reproduces the registered T11 run), `posthoc.py`, `posthoc2.py`, `sensitivity.py`, `wave.py` and `wave2.py` (with `PREREG_RUSSELL_WAVE.md` and `PREREG_RUSSELL_WAVE_2.md`), `posthoc_scale.py`, `posthoc_record.py`, `posthoc_hydrogen.py`, `posthoc_groupmean.py`, `posthoc_split.py`, `split_theorem_check.py`, `r7.py` (with `PREREG_R7.md`), `fig_v08.py`. Seven of these scripts, in eight runs (`blockA.py`; `blockB.py` corrected and as run; `wave.py`, `wave2.py`, `posthoc_split.py`, `split_theorem_check.py`, `r7.py`), reproduced their stored outputs exactly from a relocated copy of the package (`relocation_test_v08_output.txt`).
- **Version 1.0 checks** (`work/v10/checks`): `exact_cjones.py`, `certify_ladder.py` and `certify_ladder_selftest.py`, `exact_validate.py` (the colour-3 certificate and the exact engine); `proof_checks_3_1_and_5_6.py` (Theorem 3.1(4) and §5.6); `split_explained.py`; `data01_models.py`; `level_tracks_line.py`; `row_loro.py`; `russell_volume_readings.py`; `column_residual_vs_Z2.py` and `insertion_rule.py`; `mass_gaps_smith.py`; `slight_changes.py` with `PREREG_G02.md`; and `work/v10/figs/fig_v10.py`. Thirteen of these scripts reproduced their stored outputs exactly from a relocated copy of the package, elapsed-time stamps aside; `fig_v10.py` ran, and `nuc01.py` reproduced its stored output from the same copy with the reduced FRDM2012 file (`relocation_test_v10_output.txt`).
- **Version 1.1 checks** (`work/v11/checks`): `g02_run.py` with `PREREG_G02.md` and `g02_primary_source.json` (G-02); `g02_why.py` (the post-hoc reading of the failure); `rows_janaf.py` with `v10_gap_package_snapshot.json` (the row relation on NIST-JANAF); `thin_end.py` (Theorem 6.3); `loop_basis.py` (the loop remarks of §15.7); and `work/v11/figs/fig_v11.py`. The external review's evidence, as received with its own hashes, is in `work/gap_review`. These five scripts, the thirteen of the version 1.0 relocation test and `nuc01.py`, nineteen in all, reproduced their stored outputs exactly from a relocated copy of this package, elapsed-time stamps aside; `fig_v11.py` and `fig_v10.py` redrew their figures there, the two new ones byte-identical (`relocation_test_v11_output.txt`).
- **Version 1.2 checks** (`work/v12/checks`): `gold_film_450.py` (the gold film of §6.4 at 200 nm, at its maximum and at 10 nm). For this version the nineteen scripts of the version 1.1 relocation test were run again from a fresh copy of the published version 1.1 package, and all nineteen reproduced their stored outputs, elapsed-time stamps and one trailing blank line aside (`rerun_v12_output.txt`). The Lean library of Appendix B is public and runs as stated there.
- **Colour receiver and real films:** `metamer_check.py`, `bump_location.py`, `thin01.py` (with `PREREG_THIN_01.md`), `thin01_descriptive.py`, `thin01_complete.py`, `fig_metamer_design.py`, `fig_thin01.py`.
- **Source grades and film boundary:** `data01.py` (with `PREREG_DATA_01.md`), `data01_depthlaw.py`, `c2_film.py`, `c3_general.py`, `film_crossings.py`, `facts_lookup.py`, `run01_infold.py`, `run01_infold_ci.py`, `run01_robust_infold.py`, `film_baseline.py`, `film_oblique.py`, `audit_exact.py`.
- **Signature function:** `sig01_02.py`, `verify_sig_pair.py`, `verify_sig_chirality.py`, `verify_sig_all.py`, `wall01.py`, `jump02.py`, `apoly_L1.py`, `certify_pair.py`, `time01_checks.py`, `time01_census.py`.
- **Representation windows:** `reps.py`, `longitude.py`, `time01a.py`, `time01b.py`, `time01b_refine.py`, `time01c.py`, `time01c_confirm.py`, `time01c_walls.py`, `time01d_check.py`, `time01d.py`, `time01d_above.py`, `time01d_mirror.py`, `time01e_refine.py`.
- **Figures:** `figs_v2.py`, `fig_colour.py`, `fig_layers.py`, `fig_onion.py`, `fig_addition_law.py`, `figs_v05.py`, `fig_film_circle.py`, `fig_source_grades.py`, `fig_signature_window.py`, `fig_rep_window.py`.

**Version 2.1 additions (v21/scripts):** `tf_constant.py` (the constant $q$ and $a_{\rm TF}$ by the unit-price field, and the classical-ion cross-check); `tf_ladder.py` (the Thomas–Fermi ion table `tf_ion_table.json`, the bare law and the finite-$Z$ envelope against NIST, the step and length readings); `tf_resid_01.py` with `PREREG_TF_RESID_01.md` (TF-RESID-01; `TF_INTERP=pchip` reruns it with smooth interpolation); `tf_inshell.py` (in-shell steps, $Z=50$–86, post-hoc); `step_23_01.py` with `PREREG_STEP_23_01.md` (STEP-23-01, $Z=87$–103); `fig_v21.py` (Figure 30).

**Version 2.0 additions (v20/scripts):** `wall_residue_01.py` (WALL-RESIDUE-01, both forms, rows 2–6); `f_wall_01.py` (F-WALL-01, the $5\to4$ wall by what lies under it); `five_eighths_01.py` (FIVE-EIGHTHS-01, the $1/Z$ series against every helium-like stage to $Z=86$); `run03_ea2026.py` (Run 03 with the updated affinities); `item4_rerun_01.py` (the polarizability fit and the affinity column); `v2_figs_01.py` (the two new figures). All run on the package's `rhythm/rdata.py` loader.

*Version 2.1. Written by Claude from Jeromie Beasley's research programme and his collaborators' reviews. Grades mark what is computed, proved, cited and open.*
