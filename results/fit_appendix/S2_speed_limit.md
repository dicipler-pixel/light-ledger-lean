# S2 fit report: the offset speed limit

**Direction:** WPMK Theorem 8 / Corollary 9 / equation (6), MTOD equations (2)–(4), and Atlas B109/B180.  
**Primary texts used:** the shipped WPMK v1.1 and MTOD v1 PDFs (through their layout-preserving text copies), and the Atlas cards. The original *Offset Speed Limit*, *The Weight Between*, IQGT and Black Hole papers are not present.

## Verdicts

| Seam | Verdict | Grade/hypothesis finding |
|---|---|---|
| S2-A. Offset as an object: WPMK (4) vs MTOD (2) | **SAME** | Same formula and meaning. WPMK (4) has no separate local grade and cites [7]; MTOD (2) is [T]. This is a local tagging omission, not evidence of two different grades. |
| S2-B. Speed limit and equality: WPMK Thm 8/Cor 9 vs MTOD (4) | **EXTRA-HYPOTHESIS** | Both are tagged [T]. WPMK explicitly requires **orthogonal** projectors; MTOD's displayed sentence says only “projectors.” Adding `P=P†` makes the statements identical. Without it, an exact oblique-idempotent counterexample below violates MTOD's displayed inequality. |
| S2-C. One-mode form: WPMK Thm 8/Cor 9 -> WPMK (6), and the rank-one specialization of MTOD (4) | **COROLLARY** | Requires `m=1`, and requires Hamiltonian unitary motion for the identification `g=Varψ H`. The algebra is Lean-checked in WPMK's package, but the general Theorem 8 is not [L]. |
| S2-D. WPMK/MTOD offset bound vs Atlas B109 | **INCOMPARABLE** | B109 [theorem] is quantum Fisher information of the uniform density matrix on a moving rank-k support. It has no offset `τ`, accessible block `C`, or inverse-census factor `S`. |
| S2-E. WPMK/MTOD offset bound vs Atlas B180 | **INCOMPARABLE** | B180 [theorem] is quantum Fisher information of a real-qutrit shape state and shape kinetic energy. Its `G` and kinetic metric are not WPMK's `C` and `S`. |

**Conflicts:** none in the intended orthogonal-projector setting. The oblique counterexample is an **EXTRA-HYPOTHESIS** witness, not a CONFLICT verdict: it attacks only MTOD's unqualified equation-local wording and disappears when WPMK's explicit hypothesis is restored.

## 1. Exact statements and dictionary

### WPMK v1.1, p. 4, Section 4, equations (4)–(6)

After “Cut an orthogonal projector `P` on `C^n` by a fixed isometry `E : C^m -> C^n`,” WPMK states

> “`C = E†PE`, with `0 < C < I`.”
>
> “`τ = Tr[log(I − C) − log C] = log det(I − C) − log det C`  (4)”
>
> “**Theorem 8 (the offset speed limit).** For a differentiable family of orthogonal projectors, with `g = ½||Ṗ||²F` and `S = Tr[(C(I − C))⁻¹]`, `τ̇² ≤ 4gS`. (5) Equality holds if and only if `Ṗ = λ[P,[P,F]]` for real `λ`, where `F = EWE†`, `W = −(C(I−C))⁻¹`.”
>
> “**Corollary 9** ... If `Ṗ = −i[H,P]`, then `|τ̇| ≤ 2√(E_B S)`. If `PH(1−P)=0` the offset is frozen. [T]”
>
> “**One accessible mode.** For `m = 1` and a pure state, `C = A` is the population kept in the accessible mode, `τ = log[(1−A)/A]`, `τ̇ = −Ȧ/(A(1−A))`, `S = 1/(A(1−A))`, and (5) becomes `Ȧ² ≤ 4gA(1−A)`, `g = Varψ H`. (6)”

Under unitary evolution the next paragraph on pp. 4–5 explicitly says that `Varψ H` is conserved. It also gives the exact two-by-two gap quoted and checked below.

### MTOD v1, pp. 2–3, Sections 2.1–2.2, equations (2)–(4)

> “Summed over the levels of the region, the rapidity is the author's signed offset, `τ = Σν εν = Tr[log(I−C)−log C] = log det(I−C)/det C = log P(N_A=0)/P(N_A=|A|)`, the log-odds of the region being empty against full ... (2) [T].”
>
> “... for a family of projectors with `C = E†PE`, `0 < C < I`, `g = ½||Ṗ||²F` and `S = Tr[(C(I−C))⁻¹]`, `τ̇² ≤ 4gS`, `|τ̇| ≤ 2√(E_B S)` when `Ṗ = −i[H,P]`, (4) with equality exactly along the trajectories the theorem names [T]. If `PH(1−P)=0` the offset is frozen ...”

The dictionary is literal, not merely analogical:

| Object | WPMK | MTOD |
|---|---|---|
| accessible covariance | `C=E†PE`, Section 4 | `C=E†PE`, before (4) |
| signed offset | `τ`, (4) | `τ`, (2) |
| projector speed | `g=½||Ṗ||²_F`, Thm 8 | same, before (4) |
| inverse census | `S=Tr[(C(I−C))⁻¹]`, Thm 8 | same, before (4) |
| weight between | `E_B=||PH(1−P)||²_F`, (2)–(3), Cor 9 | `E_B=||PH(1−P)||²`, before (4) |
| equality direction | `T=[P,[P,F]]`, Thm 8/A.5 | incorporated by “the trajectories the theorem names” |
| numbering of imported result | Thm 8 / Cor 9 | *Offset Speed Limit* Thm 1 / Cor 3 |

Thus S2-A is **SAME**. For S2-B the symbols and conclusions are also the same **after** the orthogonality hypothesis is added; the missing hypothesis is material, as Section 4 shows.

## 2. Independent derivation of Theorem 8

This checks both requested proof steps rather than relying on the Atlas gloss. Let `Q=I−P`. Since `P²=P=P†`, differentiating gives `Ṗ=PṖ+ṖP`, hence `PṖP=0=Q Ṗ Q`; also `Ṗ` is Hermitian. From `C=E†PE` and `E†E=I`,

$$
\dot C=E^\dagger\dot P E,\qquad
\dot\tau=-\operatorname{Tr}[((I-C)^{-1}+C^{-1})\dot C]
=\operatorname{Tr}(W\dot C)=\operatorname{Tr}(F\dot P).
$$

The last equality uses cyclicity of trace. Define the Hermitian off-diagonal part

$$
T=PFQ+QFP=PF+FP-2PFP=[P,[P,F]].
$$

Only `T` contributes to `Tr(FṖ)`. On Hermitian matrices with the real Frobenius inner product `〈X,Y〉=Re Tr(XY)`, Cauchy–Schwarz therefore gives

$$
\dot\tau^2\le ||T||_F^2||\dot P||_F^2.
$$

The norm identity is exact:

$$
\begin{aligned}
||T||_F^2
&=2\operatorname{Tr}(PFQFP)
 =2\operatorname{Tr}(PF^2-PFPF)\\
&=2\operatorname{Tr}(CW^2-CWCW)
 =2\operatorname{Tr}(W^2(C-C^2))\\
&=2\operatorname{Tr}(W^2C(I-C))
=-2\operatorname{Tr}W=2S.
\end{aligned}
$$

Here the last two steps use `[W,C]=0` and `W²C(I−C)=−W`. Substitution yields the claimed line:

$$
\dot\tau^2\le ||T||_F^2||\dot P||_F^2=2S(2g)=4gS.
$$

Equality in this real Hilbert-space Cauchy–Schwarz step is exactly `Ṗ=λT` for real `λ` (including the zero case). Moreover `T` is off-diagonal, so `[P,[P,T]]=T`; if `H=iλ[T,P]`, then `H` is Hermitian and

$$
-i[H,P]=\lambda[[T,P],P]=\lambda[P,[P,T]]=\lambda T.
$$

This verifies both the equality clause and the generator named in WPMK A.5 (p. 13). Corollary 9 then follows from WPMK's independently proved `(g=E_B)` identity in Proposition 4/(3), not from Atlas B109 or B180.

## 3. One-mode specialization and exact gap

For `m=1`, `C=A` is scalar, so

$$
S=\frac1{A(1-A)},\qquad \dot\tau=-\frac{\dot A}{A(1-A)}.
$$

Substitution into Theorem 8 gives, in two lines,

$$
\frac{\dot A^2}{A^2(1-A)^2}\le\frac{4g}{A(1-A)}
\quad\Longleftrightarrow\quad
\dot A^2\le4gA(1-A),
$$

using `0<A<1`. With `P=|ψ〉〈ψ|` and `Ṗ=−i[H,P]`, WPMK Proposition 4/(3) gives `g=E_B=VarψH`. These are the few-line steps required for **COROLLARY**. The inequality itself uses only the rank-one path and general `g`; the further equality `g=VarψH` uses Hamiltonian unitary evolution.

For `P=[[c,b],[b̄,1−c]]`, idempotence gives `|b|²=c(1−c)` and `2Re(b̄ḃ)=(1−2c)ċ`. Since `g=ċ²+|ḃ|²`, WPMK A.5's exact gap follows:

$$
4gS-\dot\tau^2
=\frac{4(\operatorname{Im}(\bar b\dot b))^2}{c^2(1-c)^2}\ge0.
$$

My script's path check gave zero gap for stationary phase and a strict gap of exactly 16 for phase speed 2, agreeing with the formula to `1.8e-15`.

**Formal-scope check.** `What_the_Present_Must_Keep_v1_1_code_and_proofs/lean/Memory.lean`, lines 45–76, contains `offset_gap_identity`, `offset_gap_nonneg`, and `one_mode_speed`. The latter assumes the already-scaled one-mode bound and rearranges it. Its README maps these declarations to the one-mode gap and equation (6), not to the general matrix Theorem 8. Thus no [L] grade should be inferred for the general Cauchy–Schwarz theorem.

I ran `lean ../../../.scratch/fit/corpus/What_the_Present_Must_Keep_v1_1_code_and_proofs/lean/Memory.lean`; it exited 0 in 3.3 seconds. The output (`s2_memory_lean.out`) contains only eight style-linter warnings about sequencing at lines 34–37, no errors.

## 4. Why orthogonality is essential: exact counterexample to the unqualified MTOD sentence

Take `n=2`, `m=1`, `E=(1,0)^T`, and the differentiable path (near `c=1/5`)

$$
P(c)=
\begin{pmatrix}
c&10\\ c(1-c)/10&1-c
\end{pmatrix},\qquad \dot c=1.
$$

This is idempotent for every `c`: direct multiplication gives `P(c)^2=P(c)`. It is not orthogonal/self-adjoint. Yet `C=E†PE=c` is real scalar and satisfies `0<C<I` near `c=1/5`. At that point,

$$
P=\begin{pmatrix}1/5&10\\2/125&4/5\end{pmatrix},\qquad
\dot P=\begin{pmatrix}1&0\\3/50&-1\end{pmatrix}.
$$

Consequently,

$$
g=\tfrac12||\dot P||_F^2=\frac{5009}{5000},\qquad
S=\frac1{c(1-c)}=\frac{25}{4},\qquad
\dot\tau=-\frac1{c(1-c)}=-\frac{25}{4},
$$

but

$$
\dot\tau^2=\frac{625}{16}=39.0625
\quad>\quad
4gS=\frac{5009}{200}=25.045.
$$

The exact excess is `5607/400=14.0175`. My script also verifies `P²−P=0` using rational arithmetic. Therefore **the missing assumption is precisely self-adjointness/orthogonality**, not `0<C<I`, differentiability, idempotence, or scalarity of `C`.

This is the one place in this seam where a document's own grade is too broad **as locally printed**: MTOD (4) attaches [T] after saying only “a family of projectors.” The missing proof step is Hermitian Cauchy–Schwarz and the Frobenius identity above; orthogonality is used there. The repair is to print “orthogonal projectors” in MTOD §2.2. Its surrounding pure-state discussion may supply that intention, and then the [T] grade is supported by WPMK A.5. The broader convention matters because MTOD §6.1 later explicitly uses a “biorthogonal projector,” so “projector” cannot safely be read as orthogonal everywhere in the document.

## 5. Atlas B109/B180 are different objects

### B109 — INCOMPARABLE

Atlas B109 (`operator_first_atlas_continuous_v4 (3).html`, bridge **B109**, route L1→L0, [theorem]) states:

> “The moving subspace has a Fisher speed.”  
> “`ρ = P/k · L = 2Ṗ · FQ = 4g/k`”  
> “`g = ½Tr(Ṗ²) · Bures speed² = g/k`”

Its Reference row is “IQGT v7.3.1 · §5.1, Lemma 5.1,” not WPMK or *The Offset Speed Limit*. The card's own proof calculates `F_Q=Tr(ρL²)` for `ρ=P/k`. WPMK instead bounds a nonlinear log-determinant readout of `C=E†PE`, with an `A`-dependent factor `S=Tr[(C(I−C))⁻¹]`.

At rank one B109 gives `F_Q=4g`. Holding `g=1/4` fixed, my script computes the same `F_Q=1` for `A=1/5` and `A=1/2`, while the offset data differ: `S=25/4` versus `4`, and `4gS=25/4` versus `4`. Thus Fisher speed does not determine the offset ceiling. One may algebraically substitute `4g=kF_Q` into Theorem 8, but neither document's stated theorem implies the other. This is a shared metric ingredient, not sameness.

### B180 — INCOMPARABLE

Atlas B180 (bridge **B180**, route L1→L0, [theorem]) states:

> “Fisher information is eight times the shape kinetic energy.”  
> “`FQ = 4 g(Ġ,Ġ) = 8K`”  
> “`K = ½ g(Ġ,Ġ)` at unit moment of inertia ...”

Its state is a real qutrit `ρ=G` on four-body shape space; its Reference row is “Black Hole v8.4 · §3.8 · BH-QUTRIT-18.” There is no accessible covariance `C`, offset `τ`, census inverse `S`, or equality direction `[P,[P,F]]`. The symbol `g` here denotes a kinetic metric, whereas WPMK's `g` is a scalar projector speed. No dictionary identifies these objects.

The Atlas contains no exact `4gS`/`[P,[P,F]]` speed-limit card in the supplied 207-card extraction. Accordingly, B109/B180 cannot be cited as independent Atlas confirmations of Theorem 8.

## 6. Independent computation actually run

Command, from this directory:

```bash
python3 s2_offset_checks.py | tee s2_offset_checks.out
```

The script generates its own fixed-seed orthogonal projectors, isometries, and tangents; it reads no shipped result or log. Random tests corroborate the written proof; the oblique control is exact rational arithmetic. Full output:

```text
GENERAL IDENTITIES (120 deterministic random orthogonal-projector instances)
max ||T-[P,[P,F]]||_2                  = 2.175e-14
max relative | ||T||_F^2 - 2S |/(2S)    = 7.669e-15
max |Tr(W Cdot)-Tr(F Pdot)|            = 3.553e-15
minimum Cauchy-Schwarz slack 4gS-taudot^2 = 3.288e+02
largest ratio taudot^2/(4gS)            = 0.379735634882
FINITE DIFFERENCE / EQUALITY
max central-difference vs analytic |td error| (30 paths) = 7.142e-08
max ||-i[H,P]-lambda T|| with H=i lambda[T,P] (50)      = 5.002e-15
max |equality ratio-1| (50 constructed paths)            = 3.220e-15

ONE-MODE EXACT GAP (c(t)=1/3+t, theta(t)=0.2+omega*t)
omega=0: g=1.125000000000, gap=0.000000000000, formula=0.000000000000, residual=0.000e+00
omega=2: g=2.013888888889, gap=16.000000000000, formula=16.000000000000, residual=1.776e-15

OBLIQUE-IDEMPOTENT CONTROL: MTOD'S UNQUALIFIED 'PROJECTOR' WORDING FAILS
P = [[Fraction(1, 5), Fraction(10, 1)], [Fraction(2, 125), Fraction(4, 5)]]
P^2-P = [[Fraction(0, 1), Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1)]]
Pdot = [[Fraction(1, 1), Fraction(0, 1)], [Fraction(3, 50), Fraction(-1, 1)]]
g=5009/5000, S=25/4, taudot=-25/4
taudot^2=625/16=39.062500000; 4gS=5009/200=25.045000000; violation lhs-rhs=5607/400=14.017500000

ATLAS OBJECT SEPARATION: B109 rank one has F_Q=4g regardless of S
A=1/5: g=1/4, F_Q=1, S=25/4, offset ceiling 4gS=25/4
A=1/2: g=1/4, F_Q=1, S=4, offset ceiling 4gS=4
```

## 7. Scope limits

* The full *Offset Speed Limit* v1.1, *The Weight Between*, IQGT v7.3.1 and Black Hole v8.4 texts are absent. I did not invent their contents or verify MTOD's external numbering “Theorem 1 and Corollary 3.” The proof verdict rests on WPMK's fully reproduced A.5 argument and my independent derivation.
* Atlas B109/B180 are quoted from the Atlas itself. Their cited source lemmas were unavailable, so this report does not certify those external sources.
* I did not repeat WPMK's separate 500-driven-case numerical scan or neutrino simulations, and I rely on none of those reported numbers. The mathematical [T] comparison does not need them. All numbers in the output above are fresh results of `s2_offset_checks.py`.
