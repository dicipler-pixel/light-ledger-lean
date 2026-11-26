# Fit report: *Light Keeps the Ledger* × the gravity papers × *Matter / What the Present Must Keep*

**Authorship of the corpus.** Every document named in this report is by **Jeromie Beasley**
(Zenodo, ORCID 0009-0006-4645-5643), sole creator on every record checked — *Light Keeps the
Ledger* 7.2 (23043570), *The Ledger Outlives the Metric* ed. 6 (22959910), *Beyond the Event
Horizon* (23493466), *What the Present Must Keep* v1.1, *Matter, Then On Down* v1, *Matter at a
Scale* v5 (22019893), *The Dirac Time of the Gigantefermion* (22979186), *The Weight Between*
(23690415), *The Offset Speed Limit* (23689131), *When the Neutrinos Leave* (23858157), *VOTKP*
(23340757), and the Operator-First Atlas with the papers it routes through (*Gravity Ledger*,
*UPG*, *FOFT*, *IQGT*, *Connection Energy*, *Black Hole*, *Ladder*, *Three-Body*, *Price of a
Direction*, *What Transport Keeps*, *Suns*, *Offset v31*, *Coboundary*, *Paper XI*, *Filament*,
*Obstruction Interfaces*, *Directional Transport Geometry*). Labels such as "Light 7.2", "WPMK"
or "Gravity Ledger Ed. 6" are short names for **his** papers, not other authors. No third party
is credited with any result in this report.

Prepared 23 Nov. Every verdict below is backed by a locator and, where numerical, by a run in
this VM. The seam checks were run in parallel by eight machine workers inside this workspace and
all eight were accepted after spot-checks; no part of this note is third-party work, and no
authorship of the source papers is assigned to anyone but their author. Sources: `attachments/we-are-going-to-vt2t/`;
the Light 7.2 PDF (Zenodo record 23043570, MD5 checked when fetched); the two shipped code
packages; this repository's Lean.

---

## 1. Verdict

**The finite mathematics fits. The prose does not yet.**

* Both halves are machine-checked and both still compile here: Light 7.2 — **122** named
  theorems, 0 `sorry`, 13 modules, all **six** false controls rejected with unsolved goals;
  Matter/Gases/VOTKP — **34** named theorems, 0 `sorry`, 5 modules, all **five** false controls
  rejected. 156 theorems, 11 negative controls, all re-checked on this VM's Lean.
* Where the two halves touch they state the *same facts*, usually the same formula. Precisely: the
  gap-ladder dictionary is exact **on the ground row** (`S_k^(0)`, not the full two-sided `S_k`), the
  census window is one lemma proved twice with the hypotheses differing only at `ε = ½`, and the ledger
  is the same contour integral in both papers with the branch-domain hypothesis stated in one and
  missing from the other. Section 2 carries the scope difference per row.
* What does not fit is the join. The Atlas — the only document that attempts one — keeps the
  light lane and the gravity lane apart. The counts below were taken from the **v4 reference strings**
  over the 207 original cards (the parsed copy is now regenerated from v5 with the 48 four-field
  splits, so a recount from it would answer a different question): **48** name no paper of his own,
  **139** cite exactly one, **20** cite two or more; none of those 20 pairs Light with *Gravity
  Ledger*, *Black Hole*, *IQGT* or *Connection Energy*. Light meets the rest only through UPG
  (B30, B128) and *Price of a Direction* (B17).
  **Read that as provenance, not as the map.** Those counts come from the `reference` fields — which
  papers each bridge cites. The Atlas's own structure is dense and connected: eight strata, routes
  `Lᵢ → Lⱼ` on every card, **26 of the 28** stratum pairs bridged, no island, and the Wall stratum the
  busiest with **52** of the 207 original bridges (54 of the 211 in v5). See [`atlas_map.md`](atlas_map.md). The map joins the ideas;
  what it does not yet do is name, per bridge, which of the papers supplies the proof — and that is
  the only sense in which the lanes are apart.
* **Seven** repair items are real errors of statement, not taste: a dropped hypothesis in MTOD (4), a
  dropped branch-domain hypothesis in WPMK Prop 10(c), an over-graded substitution in MTOD §2.2,
  a dropped Gaussian hypothesis in the empty/full reading, a missing `z ≠ 0` in MTOD's complex
  Log chain, one slogan that contradicts WPMK §5 if read literally, and — found by the red team, after
  this report first claimed there were six — the clause *"and this needs no Hermiticity"* in the exit
  paper's Thm 3.1(1), which fails on the corpus's own oblique idempotent. Each is a one-clause fix.

---

## 2. What is the same identity, and at what scope

**Read the last column before the row.** These are the same *identities*, but not always the same
*theorem*: in two cases one library proves the general statement and the other a strict specialization,
and in one case the two sum over different index sets. A red-team pass found that a flat "literally the
same" grading overstated the join in five of the seven rows — the mathematics is sound, the word was
too strong. The scope column says what each pair actually shares.

| # | Statement | Where | Evidence | Scope, and what differs |
|---|---|---|---|---|
| S1 | The cut identity `C_A − C_A² = (C−C²)_AA + X_A`, `X_A = C_AB C_BA ≥ 0` | MTOD (3) | MatterGas `block_defect_identity`, `boundary_posSemidef`; Light's `projector_block_coupling` | **Same identity, incomparable hypotheses — not a corollary either way.** Light's theorem assumes the **block matrix** `fromBlocks C B Bᴴ D` is idempotent (and no Hermiticity) and concludes `C − C² = B Bᴴ`; MatterGas's assumes `C` Hermitian (and no idempotence) and concludes `C_A − C_A² = thermalDefect + boundary`, the thermal term vanishing on the idempotent locus. Neither hypothesis implies the other: `fromBlocks [[1,1],[0,0]] 0 0 0` is idempotent and **not** Hermitian, so Light applies there and MatterGas does not. An earlier version of this row graded Light a corollary — too harsh — and gave a false witness (`C = ½I`): with `\|b\|² = ¼` the block is idempotent and Light reads `¼ = ¼` |
| S2 | Census window `ν(1−ν) ≥ ε(1−ε) ⟺ ν ∈ [ε, 1−ε]` | Light Thm 5.1 / Atlas B133; the Lean twin is `MatterGas.compiled.md` L25 (MTOD §2.3 only contrasts the counts, it states no iff) | `transition_window_iff_weight` **and** `census_threshold_iff` — same lemma, two libraries, no shared name | **Same lemma, hypotheses differ at the boundary.** Light takes `ε ≤ ½`, MatterGas `ε < ½`; `Seams.lean` carries both a strict bridge and `census_threshold_iff_of_le`, which is the package itself conceding the gap. Only `ε = ½` separates them |
| S3 | The ledger `Z = (1/2πi)∮_Γ f(z) Tr(zI−H)⁻¹dz` | Light (1.2); WPMK Prop 10(c); Atlas B78 | same definition; Light's `Z_f` with `f=log` *is* WPMK's `Z_Γ` | **Same definition, different hypotheses.** WPMK's Prop 10(c) omits the branch-domain condition that Light §8.4 states — repair (b), and `B3` remains open for general `K` |
| S4 | Gap-ladder moments `S_k = Σ w_n t_n^k` | WPMK §3.1; Light `LightSpectral` `metric/budget/static/moment3` | dictionary `w_n = \|K_n0\|²`, `t_n = Δ_n > 0` is exact term by term (`g=S₋₂`, `α₀=2S₋₁`, `F=S₊₁`, `M₋₃=S₋₃`) | **Exact only on the ground row.** WPMK introduces a two-sided `S_k = Σ_{i≠j}\|K_ij\|²\|Δ_ij\|^k` and then switches to `S_k^(0) = Σ_{n≠0}\|K_n0\|²Δ_n^k`; Light's measure is ground-row by construction. Three levels with `d = (0,1,2)`: `S₋₂^(0) = 1.25` against `S₋₂^full = 4.5`. The dictionary is exact for `S_k^(0)` and says nothing about the full `S_k` |
| S5 | Peel coordinate = book ratio on a scalar edge, `E⁻/E⁺ = Γ²` | Atlas B189 vs MTOD §3–5 | worst error `4.4e-16` over 200 random complex-amplitude edges; independent of the amplitude | **Same theorem; the evidence is narrower than the claim** — the 200-edge check covers scalar edges, not the rank-one matrix case the section is about |
| S6 | The wall chart `P = (1,z)ᵀ(1,w)/(1+zw)` | WPMK Thm 13 / Prop 14 ≡ Atlas B124 | idempotent exact; `P=P† ⟺ y=0`; `g(0,y)=diag(1,−2y)/(1−y³)²` exact; `sign det g = sign(−y)` on 72/72 grid points; `∂_zP`, `∂_wP` nilpotent | **Both statements need the box `\|x\|,\|y\| < 1/4`.** Outside it `y = −1` is Hermitian too, and B124's constant "three units" is `3 + y/10` — repairs the red team forced |
| S7 | The peel coordinate itself: `\|Γ\|² = ((x−1)²+y²)/((x+1)²+y²)` | Light `ScalarOptics.smithPower` vs MTOD p.5 / VOTKP §8 | `smithPower` **is** `\|Γ\|²`; `smith_power_identity` is the trichotomy `1−\|Γ\|² = 4x/\|z+1\|²`; `smith_passive` is the disk. Three libraries, three slices, no shared name | **Same, modulo `z = 0`.** MTOD's complex-log chain writes `W = Log z` for `z ≠ −1` and is ill-posed at `z = 0` — repair (f) |

## 3. What is a corollary

| # | Statement | Direction |
|---|---|---|
| C1 | Light Cor. 4.8 `α₀ ≤ 2(g²F)^{1/3}` | one Hölder step of WPMK Prop 5 (exponents 3/2, 3; equality iff one gap). Light prints the same proof line: "Hölder gives ∫t⁻¹dμ ≤ g^{2/3}F^{1/3}" |
| C2 | Light `static_sq_le` (`α₀² ≤ 4F M₋₃`) | the `(a,b,c)=(−3,−1,1)` rung; WPMK's `[L]` covers only `S₀² ≤ S₋₂S₂` |
| C3 | MTOD (2)–(4) speed limit | WPMK Thm 8/Cor 9 with `g = E_B` |
| C4 | MTOD one-mode bound | the `m=1` case of Thm 8; the exact gap `4gS − τ̇² = 4(Im b̄ḃ)²/(c(1−c))²` is Lean-checked (`offset_gap_identity`, `offset_gap_nonneg`) |
| C5 | The three "predicted exits" of MTOD §6.2 | closed form `v_exit = √(1+u² − u√(u²+4))`; residual `E(0)E(π) − u²` ≤ 4e-15 at nine values of u, and `v_exit < 1−u` for all u ∈ (0,1) |
| C6 | The cone paper's round-trip `Q = M_{+-}M_{-+}/(E_+−E_-)²` | on a simple occupied band `Tr D² = 2Q`, so `Re Q = ½ Re Tr D²` — the wall form `q` restricted to the regular band. This is why "`Re Q ≥ 0` at a Hermitian point" and "`q` changes sign" coexist: different slices of one form |

## 4. Seven repairs before merging

**(a) MTOD eq. (4) drops "orthogonal".** WPMK Thm 8 says *orthogonal projectors*; MTOD prints
"a family of projectors". Exact witness: `P = [[1/5,10],[2/125,4/5]]` is idempotent,
`C = E†PE = 1/5 ∈ (0,1)`, `g = 5009/5000`, `S = 25/4`, so `τ̇² = 625/16 = 39.06 > 4gS = 25.05`.
The surrounding paragraph supplies the intention; the printed sentence does not. Fix: one word.

**(b) WPMK Prop 10(c) drops the branch-domain hypothesis.** It requires `λ_j+c>0` and "the
shifted contour still separating the cluster". Take `K=diag(1,10)`, `Γ` the ellipse
`1.1+0.9cos t+0.2i sin t` (real range `[0.2,2]`, principal-log admissible, encloses 1 not 10),
`c=−0.8`. Then `K+cI` is positive, `λ+c=0.2>0`, `Γ+c` still encloses `0.2` and excludes `9.2` —
but `Γ+c` has real range `[−0.6,1.2]`, crosses the negative axis and winds once about the origin.
`Z` is not defined by the printed principal-log integral. **Light already states the missing
clause**: §8.4, "For a logarithmic ledger, the analytic logarithm domain must also remain
available." Fix: import that sentence.

**(c) MTOD §2.2 renames a covariance block `E_B`.** WPMK proves `g = ½‖Ṗ‖² = E_B = ‖PH(1−P)‖²`
for a *generator*. MTOD keeps the name and the `[T]` after substituting the correlation matrix.
The identity of the two expressions is algebra; the identity that makes either the *speed of the
kept sector* needs the generator. Fix: print "with the correlation matrix in place of the
generator" as an `[H]` reading, or define a second symbol.

**(d) MTOD §1 "Only ratios are observable" contradicts WPMK §5.** The contour ledger reads the
constant directly: `Z(K+cI) = Z(K) + Σ log(1+c/λ_j)`. The slogan survives only if "observable"
is narrowed to the projective/ratio class; the ledger's *shift* is a ratio, its *value* is not.
Fix: one qualifying clause.

**(e) MTOD (2) and WPMK §4 drop "Gaussian" from the empty/full reading.** The identity
`τ = log P(N_A=0)/P(N_A=|A|)` needs independent occupations. Atlas B151 opens "For a Gaussian
fermion state" and its proof uses `P(empty)=Π(1−ν_i)`, which is Wick's theorem; the two papers
keep the conclusion and drop the hypothesis, with `[T]`. Witness: `C = I/4` on two modes gives
`τ = log 9`; the Gaussian state has log-odds `log 9`, but `¾|00⟩⟨00| + ¼|11⟩⟨11|` has the *same*
one-body `C = I/4` and log-odds `log 3`. Fix: restore the hypothesis, or grade the reading `[H]`.

**(f) MTOD's complex-log chain omits `z ≠ 0`.** "Write `Γ = tanh(W/2)` with `W = Log z`, so for
`z ≠ −1` …" — at `z = 0` the logarithm is undefined, so the displayed equivalence is ill-posed
on a point it claims. The real slices are already machine-checked elsewhere: VOTKP
`Smith.lean` has `negative_ratio_leaves_disk` for `z<0`, Light has `smithPower` for complex `z`.
Fix: state `z ∉ {0} ∪ (−∞,0]` for the complex form.

**(g) The exit paper's Thm 3.1(1) says "and this needs no Hermiticity".** With `X_A = B_C B_C^*` and
the corpus's own oblique idempotent `C = [[2,1],[−2,−1]]`: `A_C − A_C² = −2`, `T_A = 0`,
`X_A = B_C B_C^* = 1`, so the printed split asserts `−2 = 1`. The object that makes the split true off
the Hermitian locus is `Y_A = B_C E_C` — which Thm 4.1 already uses, so §3 and §4 disagree. Fix:
delete the clause, or replace `X_A` by `Y_A` throughout §3 and stop writing the `(1,0)` block as
`B_C^*`. One clause either way.

Three card-level fixes, not paper-level repairs: B124's "the two eigenvalues stay three units
apart" is false as printed — the gap is `3+y/10` (WPMK prints it correctly); B56's codimension
count for exceptional points presumes an unrestricted complex perturbation, which the PT class
violates because `E²` is real there; and B126's displayed `q_C(b) ≥ 0` needs `K = K† > 0`, not
merely positive eigenvalues — `K=[[2,9],[0,5]]`, `P_Γ=[[1,−3],[0,0]]`, `b=(1,1)` gives `q = −1`
with `spec K = {2,5}`.

**One provenance item the author should fix now.** WPMK §7.4 says the ledger numbers "can yet be
checked against stored output" and that the burst/ledger/predict scripts are in no archive. The
shipped v1.1 package contains `neutrinos/ledger_test/` with those scripts and their JSON, and the
ratio can be postprocessed from them: `0.015675 / 0.0306 = 0.5124`, with K2 at `0.10069 > 0.05`.
The caveat is stale for this bundle, not wrong about the older public repository.

## 4a. What is *not* an error

The list above is short because the bar is: **a statement false as printed, with an exact witness** —
a counterexample or a machine check. Everything that failed that bar is here instead, and none of it
needs changing. This list is part of the audit, not an appendix to it: an audit that cannot say
"nothing wrong here" is just polishing.

| item | why it looked like a fault | what it actually is |
|---|---|---|
| WPMK/exit paper's saturation sentence (Prop 3.9 and the abstract) | the four data do not force saturation in general | the sentence is **true**, and inside its own model the data even force it — at two levels with `H` transverse *or* purely longitudinal (both found by red teams, which also showed the statement dies at `n ≥ 3`). The abstract invites a universal reading; that is taste, not error. The scope clause in `edits/05` is **optional** |
| MTOD `s09`'s exit digits at filter `1e-12` (C2) | they disagreed with the shipped JSON in the fifth digit | not a defect: at that filter the level that sets the exit sits at the filter edge, so the number is reproducible only to three or four digits. A resolution floor, not a protocol bug. Quoting fewer digits is a *precision* choice |
| the spacing tolerance `1.7e-8`/`2e-8` against observed `2.22–2.42e-8`, and the phase `4.2e-7` against `6.59e-7` | reads like a wrong bound | implementation-sensitive, and two implementations exceed it, so it is a reference value rather than a bound; *this row said "no change needed" and that was wrong* — `edits/04` is applied (`cd444596…`): the abstract now prints `8.4e-12`, `2.5e-8`, `7e-7` with the protocol named |
| K2 fails its kill line | a failed pre-registered test | the paper **prints its own failure three times** and nothing downstream treats the predictor as established. Exculpatory, not a repair |
| the `[H]` readings (light as carrier, matter as source, Γ as reflection) | unproved sentences | scope, not propositions; WPMK §Limits already grades them `[H]`. Only the abstract restates them ungraded |
| Prop 3.9 having no characterisation of its equality case | a "gap" in the paper | an *addition*, not a fault. The paper proves what it claims |

The distinction matters in the other direction too: the non-normal finding
([`nonnormal_speed_limit.md`](nonnormal_speed_limit.md)) is real precisely because it is a statement
**false as printed** — A1's witness, machine-checked, `39.06 > 25.05` — and not because anyone
disliked the wording.

## 5. Vocabulary — the collisions worth a dictionary

**First, the grade alphabets clash.** WPMK's `[C]` means "cited result, restated"; MTOD's `[C]`
means "conjecture". WPMK's `[T]` is "proved here"; MTOD's `[T]` is "proved here or in a cited
paper of the author". `[V]` in MTOD corresponds to `[N]`/`[M]` in WPMK; Atlas has `conjecture`
and `derived` but no `[R]`. A merged edition must pick one alphabet and translate the tables.

* **ledger** — (i) Light eq. (1.2) / WPMK Prop 10 / B78: the contour trace-log; (ii) WPMK §7.4:
  the time-integrated population written by light (`S(ε)=Σ w_k|a_0|²`); (iii) B94/B104:
  sofic-trace and moment-silence ledgers. Only (i) is shared, and it is shared exactly.
* **wall** — five loci share the word: (i) the metric-sign wall of the idempotent chart (WPMK §6,
  B124); (ii) the band-metric/EP wall `|v−w|=u` of the PT chain; (iii) the finite-block census exit
  before it; (iv) capacity overflow (B17); (v) the Gram/coplanar and horizon/fold "walls" (B66,
  B179), which cannot change sign at all. Only (i) and (ii) are the same kind of quadratic form.
* **peel** — VOTKP: a ladder of removal steps composed by `u⊕v`; Light §4.9c: deleting channel
  weights (`weighted_mono`, `peel_null_persists`). Kin, not the same operation.
* **Γ** — peel coordinate; book ratio (B189); contour (WPMK Thm 15); Christoffel symbols (B142);
  the sector-flip gauge (B186).
* **K** — WPMK's Hermitian probe; Light's reduced excitation-energy operator; MTOD's Petermann
  factor `K(k)`. A merged text cannot write `F = ⟨K⟩` (as B131 does) and stay readable.

## 6. Numbers re-run here

| claim | result |
|---|---|
| `∫ H(ν(ε))dε = π²/3` | 3.28986813374 vs 3.28986813370 ✓ |
| 5He / 5Li / 8Be outside the disk | z = −28.00, −10.08, −80.24 → 1.074, 1.220, 1.025; bound 7Li 0.123, 4He 0.579 ✓ |
| `K = 1+u²/E²` and band average `1+u²/(E(0)E(π))` | machine zero on 4000 k-points where `A>\|B\|` ✓ |
| MTOD exits 0.7474014 / 0.5291503 / 0.2357262 | ✓ and closed form proven |
| `E⁻+E⁺ = 2‖DA‖²`, `T²=q(T)I` | 50/50 and 1.9e-15 ✓ |
| wall chart | ✓ (see S6) |
| Light false controls / MatterGas false controls | 6/6 and 5/5 rejected on goals ✓ |
| `A = 2c/π²` | **not reproduced**: my free-fermion count at block ≤ 800 gives 0.23–0.26, pre-asymptotic. The script behind 0.202692 is not in the shipped package |
| empty/full log-odds need Gaussian | `C=I/4`: `τ=log 9`, Gaussian log-odds `log 9`, correlated `¾\|00⟩⟨00\|+¼\|11⟩⟨11\|` with the same `C` gives `log 3` |
| Light (5.15) vs Atlas B24 | `2c₂ = ‖J‖²_F` to `1e-16`; pair-sum form of `Z(t)−Z(0)` reproduces `slogdet` to `1e-12` |
| WPMK ledger ratio / K2 | `0.5124` reproduced from the shipped artifacts; K2 fails at `0.10069 > 0.05`, as the paper itself reports |
| exit digits at filter 1e-12 | **shipped records disagree with the paper's own `s09`**: package `review/incoming_exit_filter_results.json` has 0.1227913656 / 0.4742279558; the paper prints 0.122721579 / 0.474123961 |

## 7. Two joins the Atlas does not have

**(i) The peel chart is already Lean, in the wrong file.** Light's `ScalarOptics.smithPower` is
`|Γ|²`, `smith_power_identity` is the trichotomy `Re z>0 ⟺ |Γ|<1`, and `smith_passive` is the
disk; VOTKP's `Smith.lean` proves `negative_ratio_leaves_disk` for real `z<0` and the `⊕`
composition; MatterGas proves `gamma_scale`, `gamma_bounds`, `gamma_inverse`. Three libraries
formalise three slices of one chart and none of them names the others. A merge that does not
say so will prove it a fourth time.

**(ii) The ledger parity is the transpose symmetry.** Light §5.4 proves the ledger is even to
every order under `H(t) = H₀ + tE`, `H₀ᵀ=H₀`, `Eᵀ=−E`, and gives
`Z(t) − Z(0) = Σ_pairs log(1+t²ω_j²)` with `Z''(0) = ‖J‖²_F`, `J = M^{−1/2}EM^{−1/2}`
(I re-checked both: `2c₂` of Atlas B24 equals `‖J‖²_F` to 1e-16, and the pair sum reproduces
`slogdet(M+tE) − slogdet(M)` to 1e-12). On that family `H(−t) = H(t)ᵀ`, and Atlas B202 proves
both books are blind to transposition. So B24 gives the ledger half and B202 the quadratic half,
but no bridge observes that the fixed family *is* the transpose family. That is the cleanest
candidate for a new B-number if the corpus is to be joined rather than merely stacked.

## 8. What a merge needs

1. **One cut module.** `C_A`, `X_A`, `ν`, `Γ`, `τ`, with MatterGas's hypotheses canonical and
   Light's pure-case lemmas as corollaries. This is a rename-and-link job, not new mathematics.
2. **One ledger definition, three typed readings.** `f=log` contour (shared), `log det` (the
   full-contour case), and the neutrino `S(ε)` (a different object, keep the word but type it).
3. **One grade policy.** `[T]` only with every hypothesis printed; `[L]` only with a declaration
   name; each physical reading `[H]` at the point of use, not only in the summary table.
4. **One toolchain.** Light pins 4.33.0, MatterGas 4.34.1, this VM has 4.35.0; both build here,
   so the split is a policy choice. The linking is already done and it compiles: a two-file
   translation module importing `LightBridges.Census` and `MatterGas.Boundary` proves
   `census_threshold_iff` from `transition_window_iff_weight` and `boundary_projector` from
   `projector_block_coupling`, with axioms `propext, Classical.choice, Quot.sound` only.
   Adopt that file as the seam module rather than writing the lemmas twice.
5. **Two proofs that would make the join real rather than verbal**: the biorthogonal form of the
   offset speed limit (MTOD §6.3, open), and the census exit at `⟨K⟩=2` (MTOD §6.2, open — and,
   per the filter sweep, currently a property of the finite filtered instrument).

## 9. The formal side

`results/formal/` turns the joins into Lean and keeps every failure. Three libraries, all
recompiled on one toolchain here: Light 7.2 **122** theorems, MatterGas **34**, VOTKP-lean
**140** — 296 in total, with **26** negative controls all correctly rejected.

On top of that, **72 theorems in this package**:

| file | theorems | what it holds |
|---|---:|---|
| `Seams.lean` | 33 | the corpus joined to itself: the Γ chart in complex form, the census identity as one proposition, the exit line and its closed form, the two books, the wall chart with its metric, the contour ledger, the ledger laws, B126's positivity |
| `Joins.lean` | 25 | the outside joins: Haynsworth's inertia additivity, the Schur dictionary, the reflection-word ↔ boost bridge and its obstruction, the spectrum sharing of `X_A` and `X_B`, and the complex quarter bound |
| `Refutations.lean` | 11 | four machine-checked refutations of statements false as printed, plus their supporting lemmas |
| `Thm38_one_mode.lean` | 3 | the offset speed limit in the one-mode chart, in the paper's own symbols (`one_mode_gap`, `thm38_one_mode`, plus the restated corpus lemma) |

Every one depends only on `propext`, `Classical.choice`, `Quot.sound`; there is no `sorry` and no
project axiom outside `retry/stubs/`, which is excluded from the build. `MANIFEST.json` maps all 69 of the first three files
to the paper claim each formalizes, and `FAILURES.md` is the register of everything that did not
pass, with the exact obstruction and what a retry needs.

---

## 10. Second pass, 23 Nov (evening)

Three items closed after this report was written. None changes a verdict above; one sharpens a
sentence in *The Weight Between and the Exit Line*.

* **The saturation sentence is scoped, and Prop 3.9 gains a characterisation it does not have**
  ([`saturation_hunt.md`](saturation_hunt.md), "The hunt, run"). The ratio is a squared cosine,
  `R = τ̇²/(4gS) = cos²∠(Ċ,[C,[C,F]])`. With the Hamiltonian free the four data fix the state and the
  *length* of the velocity but not its direction: in the paper's own qubit, `R = sin²φ` over a circle
  of Hamiltonians at constant data, spanning `[0,1]`, and in `n = 4` there is an explicit pair with all
  four data equal to machine zero and `R = 1` against `R = 0`. At **fixed** `H` the two-level data *do*
  determine `R`, by `R = s_y²/((1−s_z²)(s_y²+s_z²))`, so the bound is saturated exactly when `ν = ½`
  or `⟨σ_x⟩ = 0`. The abstract's clause should name the Hamiltonian rather than the data
  ([`edits/05`](edits/05_saturation_parenthetical.md), reworded twice as the counterexamples came in),
  and the characterisation is worth printing.
  WPMK's own exact gap formula is the `2×2` case of the same identity. The data fix the ratio in
  two settings — **two levels**, Hermitian Hamiltonian transverse *or* purely longitudinal (at `n ≥ 3` even
transverse `H` fails: two states *close* in data (`Δν = 5.6e-5`, `Δg = 6.3e-5`, not exact) give `R = 1` against `0`); an oblique component
  (`H = σ_x+σ_z`, `R = 44/93` against `4/31`), a free Hamiltonian (`R = sin²φ ∈ [0,1]`) and `n = 4`
  (`176/651` against `16/217`) all break it, each exactly.
* **C2 is a resolution floor, not a protocol dispute** ([`retry/C2_filter_digits.md`](retry/C2_filter_digits.md)).
  The frozen estimator is in the shipped package; rerun unchanged it does not reproduce its own JSON at
  filter `1e-12`, and a `1e-14` perturbation moves that exit by `7×10⁻⁵`. At `1e-9` everything agrees to
  eight digits. Quote `1e-9`, or three digits at `1e-12`.
* **C3 audited** ([`retry/C3_k2.md`](retry/C3_k2.md)). Nothing in WPMK or in any downstream summary
  treats the failed K2 predictor as established — the paper prints the failure three times. Two
  one-clause hedges in the abstract and summary are the whole of it.

New reproducible scripts: [`scripts/sat_converse.py`](scripts/sat_converse.py) and
[`scripts/c2_filter_stability.py`](scripts/c2_filter_stability.py), with their outputs beside them.
