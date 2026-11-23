# S8 fit report: object typing, notation, and shared Lean core

**Direction.** Audit the requested names `Γ`, census, offset, ledger, record, weight, wall, and memory, with particular attention to generator/projector/covariance cross blocks and to orthogonal projectors versus oblique idempotents versus positive contractions.

**Overall verdict: merge the typed finite core, not the names.** The scalar window census, pure orthogonal block identity, Cayley coordinate, and finite gap-moment dictionary fit exactly. The raw mixed covariance census and cross-boundary covariance weight do not automatically have the generator-based memory interpretation. The empty/full probability formula needs a Gaussian-state hypothesis. The two uses of an affine shift of `K` are different transformations. No genuine **CONFLICT** between correct, equally scoped primary statements was found in this direction; apparent conflicts disappear after typing. MTOD's empty/full `[T]` wording is too broad without that qualification, and its weight `[T]` must be read only as the literal substitution it states.

Sources below are primary WPMK/MTOD text, the Atlas cards themselves, and Lean source. The source audit is used only as a pointer, not in place of an available primary statement.

## 1. Verdict table

| ID | Seam and exact locators | Verdict | Fit decision |
|---|---|---|---|
| T1 | Scalar window census: Light `LightBridges/Census.lean:40–68`, `transition_window_iff_weight` and `census_equals_coupling_count`; MatterGas `Scalar.lean:54–78`, `census_factorization` and `census_threshold_iff` | **SAME** | The new statement is the old equivalence with its sides reversed. Under the new strict assumption `eps < 1/2`, the old weaker assumption `eps ≤ 1/2` is immediate. The compiled translation is proved in §2. |
| T2 | Pure orthogonal block census: WPMK p.4 §4, “`C = E†PE`, with `0 < C < I`. Then `C − C² = P₁₂P₂₁`”; MTOD p.2 eq. (3); Atlas **B133 [theorem]**; old `projector_block_coupling`; new `MatterGas.boundary_projector` | **SAME** | Use `A=C_A`, `B=C_AB`, `D=C_BB`, `C=[[A,B],[B†,D]]`, with `C²=C`, `C=C†`. Then `thermalDefect=0`, `boundary=BB†`, and both libraries state `A−A²=BB†` up to equality symmetry. |
| T3 | Raw/mixed occupation census versus cross-boundary census: MTOD p.2 eq. (3) and p.3 §2.3; Atlas B133 closed clause; MatterGas `block_defect_identity`, `boundary_le_local_defect` | **INCOMPARABLE** | For general mixed `C`, `C_A−C_A²=(C−C²)_AA+C_ABC_BA`. Neither term is the other. MTOD's own warm-ring sentence “raw 32, boundary 0” already reports the distinction. The pure-state equality must not be exported to arbitrary thermal covariance. |
| T4 | `weight between`: WPMK p.2 eqs. (1)–(2), `B=PH(1−P)`, `Tr K(0)=||B||_F²=E_B`; MTOD p.2 §2.2, `Tr X_A=||P_A C(1−P_A)||_F²`, called `E_B` “with the correlation matrix in place of the generator” | **EXTRA-HYPOTHESIS** | The literal substitution `H:=C`, with the same kept/cut split, makes the formulas identical. It does **not** show that the original generator energy `E_B(H,P)` equals `Tr C_AB C_BA`; that needs `H=C` or an explicit dynamical relation. Purity of `C` alone is insufficient; see §3. |
| T5 | `memory`: WPMK pp.2–3, Theorems 1–3 (`N∞`, present closure) versus p.2 eq. (1), operator-valued `K(u)=Be^{-iH_QQ u}B†`; Atlas **B161 [theorem]** | **INCOMPARABLE** | A predictive quotient/subspace is not a convolution kernel. The hidden-channel construction is one realization of retained predictive information, not a notation change. Atlas B161 correctly adds that a nonzero kernel alone does not ensure a particular retained reading sees it. |
| T6 | Algebraic offset: MTOD p.2 eq. (2), WPMK p.4 eq. (4), Atlas **B151 [theorem]** | **SAME** | In all three, for `0<C<I`, `τ=Tr[log(I−C)−log C]=log det(I−C)−log det C`; eigenvalue-wise this is `Σν log((1−ν)/ν)`. This algebraic identity does not by itself supply the empty/full probability reading in T7. |
| T7 | Empty/full log-odds: MTOD p.2 eq. (2) and p.7 summary versus Atlas B151, which explicitly begins “For a Gaussian fermion state” | **EXTRA-HYPOTHESIS** | Add a gauge-invariant Gaussian fermion state (with the stated one-body `C`). Unrestricted one-body occupation data do not determine `P(0)` and `P(full)`. An exact same-`C` counterexample is in §4. MTOD's unqualified `[T]` for this probability reading is too broad. |
| T8 | Zero/Span shift of `K`: MTOD p.1 §1, generator `K↦K+cI` and `K↦cK`; Atlas B151, regional entanglement Hamiltonian `K_A↦K_A+kI`; WPMK p.5 Prop. 10(c), positive operator in a contour ledger | **INCOMPARABLE** | The generator fixes spectral projectors; `K_A=log(I−C_A)−log C_A` is built from the resulting covariance; and Prop. 10(c) is a third log-determinant. Shifting them has different meanings. This is not a Zero/Span contradiction. See §5. |
| T9 | `ledger`: WPMK p.5 Prop. 10 contour `Z_Γ(K)` versus pp.9–10 §7.4 emitted-light `S(ε)=Σ_k w_k|a_0(k,ε)|²`, `L(ε)=−dS/dε`; old `LightBridges/Ledger.lean` | **INCOMPARABLE** | One is a contour spectral logarithm, one a nonnegative streamed-intensity ledger and its listening functional, and the old Lean file finite determinant identities. Do not transfer affine-contour conclusions to the neutrino ledger. `LIMITATIONS.md` explicitly excludes analytic contour integrals from the old Lean certification. |
| T10 | Scalar `Γ`: MTOD p.2 Prop. 1 and p.4 §4; **MatterGas.gamma**; Atlas **B97 [theorem]** and **B189 [theorem]** | **SAME** | With `z=I′/I=b/a=d_i/d_j`, all are `Γ=(z−1)/(z+1)=(b−a)/(b+a)=tanh((log z)/2)`. B189 uses this same scalar form for an edge; that is a shared coordinate, not proof that the physical systems are identical. |
| T11 | Other `Γ`: WPMK Prop. 10 contour; Atlas **B119 [theorem]** Christoffel `Γ_ij,k`; Atlas **B186 [theorem]** sector involution `Γ` with `Γ²=I` | **INCOMPARABLE** | Respectively these are a contour, indexed connection coefficients, and an operator. No change of notation identifies them with the scalar Cayley coordinate in T10. |
| T12 | Sign-wall chart: WPMK pp.5–6, Theorem 13 and Prop. 14, eq. (8); Atlas **B124 [theorem]** | **SAME** | Both give `P=(1,z)ᵀ(1,w)/(1+zw)`, `z=x+iy`, `w=x+iy²`, and at `x=0`, `g=(1−y³)^{-2}diag(1,−2y)`. Both locate the self-adjoint/null line at `y=0`. This chart is formalized only in small algebraic steps in `Neutrinos.Memory`, not wholesale in old Light Lean. |
| T13 | Sign wall versus opened-matter disk exit: WPMK Theorem 13 (“wall without an exceptional point”); MTOD p.6 §6.2, `E(0)E(π)=u²`, exit before criticality, and criticality `|v−w|=u` | **INCOMPARABLE** | The first is a signature/null locus of a tangent bilinear form for an oblique idempotent. The second is where a complex census level crosses `|Γ|=1`, with a separate band-average Petermann-condition experiment. Different observables and loci; neither can serve as the definition of the other. |
| T14 | `record`: WPMK offset record and contour record versus Atlas **B67 [theorem]** (an open lift valued in `SO(d)`) and **B157 [theorem]** (an integer knot signature) | **INCOMPARABLE** | These are scalar log-odds/spectral logs, a group element, and an integer signature respectively. “Record” is an organizational noun here, not one object type. |
| T15 | Gap-resolved weight: WPMK p.3 ground-row `S_k=Σ_n≠0 |K_n0|²Δ_n^k`; old `LightSpectral.metric`, `static`, `budget` | **SAME** | Set `w_n=|K_n0|²`, `t_n=Δ_n>0`. Then Light `metric=S_-2`, `static=2S_-1`, and `budget=S_+1`; the WPMK variance is `S_0=Σw`. This is a direct substitution, not an additional physical identification. |
| T16 | The grade vocabulary itself: WPMK p.1 “Grades”; MTOD p.1 “Grades”; Atlas card grade fields | **INCOMPARABLE** | WPMK `[C]` means **cited result, restated**, whereas MTOD `[C]` and Atlas `conjecture` mean conjecture. WPMK `[T]` requires a proof here; MTOD `[T]` also permits a proof in a cited paper of the author. Atlas also has `derived`, absent from the other tags. Tags must be translated, not pooled. |

## 2. T1/T2: the two formal libraries really can share the core

### Exact statements

The old scalar theorem (`LightBridges/Census.lean:40`) is

```lean
(eps ≤ x ∧ x ≤ 1-eps) ↔ eps*(1-eps) ≤ x*(1-x)
```

under `eps ≤ 1/2`. The new one (`MatterGas/Scalar.lean:59`) is

```lean
eps*(1-eps) ≤ nu*(1-nu) ↔ eps ≤ nu ∧ nu ≤ 1-eps
```

under `eps < 1/2`. Rename `x` to `nu` and apply `Iff.symm`.

The old block theorem takes `fromBlocks C B B.conjTranspose D` and assumes that it is idempotent. MatterGas instead starts with a Hermitian idempotent `P` on `m⊕n`, takes `P.toBlocks`, and defines `boundary P = P.toBlocks₁₂ * P.toBlocks₁₂ᴴ`. Hermiticity supplies `P.toBlocks₂₁=P.toBlocks₁₂ᴴ`; `Matrix.fromBlocks_toBlocks` reassembles `P`.

`S8Translation.lean` implements precisely this dictionary. The essential proof lines are

```lean
(LightBridges.transition_window_iff_weight eps nu (le_of_lt he)).symm
```

and, after establishing the block dictionary,

```lean
have h := LightBridges.projector_block_coupling
  C.toBlocks₁₁ C.toBlocks₁₂ C.toBlocks₂₂ hP
exact h.symm
```

The local run used Lean **4.35.0**, compiled the selected old `Algebra` and `Census` modules and new `Scalar` and `Boundary` modules into this member's scratch build directory, and then compiled the import-level translation. Result:

```text
'census_threshold_translation' depends on axioms: [propext, Classical.choice, Quot.sound]
'MatterGas.boundary_projector_via_light' depends on axioms: [propext, Classical.choice, Quot.sound]
status=0
```

Selected pristine files `MatterGas/Scalar.lean`, `MatterGas/Boundary.lean`, and WPMK `Memory.lean` also each exited 0 when checked directly. This was not a `lake build`, not a reproduction of either package's full manifest verification, and not a check under their pinned older point releases.

### Mixed and oblique scopes

MatterGas states the correct general identity in `Boundary.lean:29–39`:

```lean
localBlock C - localBlock C * localBlock C = thermalDefect C + boundary C
```

and adds `0≤C≤I` only for positivity of `thermalDefect`. Its `arbitrary_block_idempotent` further emphasizes that idempotence alone does not provide Hermiticity or positivity. The three types must stay separate:

* orthogonal projector: `P²=P=P†`, with orthogonal-block Frobenius identities;
* oblique idempotent: `P²=P`, with no adjoint-block or positive-form conclusion;
* positive contraction: `0≤C≤I`, with `C−C²≥0`, but not normally idempotence.

The numerical run gives the explicit distinction `P_ob=[[1,1],[0,0]]`, which is idempotent but has `P_ob≠P_ob†` and `||P_ob||₂=√2`, while `C=I/2` is a positive contraction with `C²−C=−I/4`.

## 3. T4/T5: covariance weight cannot silently replace generator weight

WPMK defines the generator cross block `B_H=PH(1−P)` and the hidden-channel kernel from that same block. MTOD defines the covariance cross block `B_C=C_AB`. They are not interchangeable merely because both are off-diagonal.

Take the kept-sector projector `P=diag(1,0)`, the generator `H=P`, and the pure covariance `C=(1/2)[[1,1],[1,1]]`. Then `C²=C`, yet

```text
||P H (1-P)||_F² = 0,     Tr(C_AB C_BA) = 1/4.
```

So even idempotence/purity of `C` does not imply the original WPMK energy equality. The missing assumption is the actual substitution `H=C` in the same decomposition, not just “both are couplings.” The `[T]` in MTOD is defensible only for the algebra **after that declared substitution**. If it is read as identifying the two pre-existing physical quantities, the missing step is exactly a dynamical hypothesis relating `H` to `C`; that reading should be `[H]`, not `[T]`.

The distinction also blocks a false memory corollary. With `C=I/2`, the covariance boundary trace is zero. With `H=[[0,1],[1,0]]` and the same `P`, `B_H` is the scalar 1 and `H_QQ=[0]`, so WPMK's hidden-channel kernel is `K(u)=1`, not zero:

```text
Tr(C_AB C_BA) = 0.0 ; ||P H (1-P)||_F² = 1.0 ; |K(0.7)| = 1.0
```

This does not refute WPMK eq. (1), which uses `B_H`; it refutes replacing `B_H` by `B_C` in that theorem without an extra relation.

## 4. T7: exact counterexample to unrestricted empty/full odds

MTOD p.2 eq. (2) goes from `τ=Tr log[(I−C)C^{-1}]` directly to `log(P(N_A=0)/P(N_A=|A|))`. Atlas B151 states the necessary Gaussian-fermion context explicitly. It is not a consequence of a general one-body correlation matrix.

Take two modes and let both states have `C=(1/4)I_2`. Then, algebraically,

```text
τ = 2 log((3/4)/(1/4)) = log 9.
```

For an independent product occupation state (the Gaussian example),

```text
P(empty)=(3/4)²=9/16, P(full)=(1/4)²=1/16,
log[P(empty)/P(full)] = log 9 = τ.
```

For the non-Gaussian, number-diagonal state

```text
ρ = (3/4)|00⟩⟨00| + (1/4)|11⟩⟨11|,
```

both modes still have occupation 1/4, so its one-body matrix is exactly the same `C=(1/4)I_2`. But now

```text
P(empty)=3/4, P(full)=1/4,
log[P(empty)/P(full)] = log 3 ≠ log 9 = τ.
```

The rerun gives `log 9=2.1972245773362196`, `log 3=1.0986122886681098`, and difference `1.0986122886681098`. The missing step is many-body Gaussian/Wick factorization (and an ordinary number-conserving interpretation), not another matrix logarithm identity. MTOD p.7's compact summary “Offset = summed level rapidity = log-odds empty/full `[T]`” must carry that hypothesis; the first equality remains `[T]`.

## 5. T8/T9: three different shifts and ledgers

For the entanglement operator in Atlas B151, define `K_A=log(I−C_A)−log C_A`. Since `τ=Tr K_A`, shifting it by `kI` on `L` modes gives tautologically

```text
τ′ = Tr(K_A+kI) = τ+kL.
```

The covariance does **not** undergo `C_A↦C_A+kI`. If `K_A` has eigenvalue `ε=log((1−ν)/ν)`, then

```text
ν′ = 1/(1+e^{ε+k}) = ν/(ν+e^k(1−ν)).
```

For `C_A=diag(0.2,0.8)` and `k=log 2`, the new occupations are `1/9` and `2/3`; the rerun finds `τ=0` up to `2.3×10⁻16` and `τ′=2 log 2=1.3862943611198908`. This is fully consistent with MTOD §1, whose generator shift preserves the spectral projectors from which `C` is constructed.

By contrast, WPMK Prop. 10(c)'s selected eigenvalue `λ` contributes to a **contour** ledger. The rerun with `K=diag(2,5)` and `K↦K+(1/2)I` gives zero projector change and selected-level change `ΔZ=log(1+(1/2)/2)=0.2231435513142`. Neither statement contradicts B151: different operator, different transformation, different ledger.

Likewise, the emitted-light ledger `S(ε)` and `L(ε)=−dS/dε` in WPMK §7.4 is not `Z_Γ(K)`. Old Light's `LIMITATIONS.md` says analytic contour integrals are not formalized; `Neutrinos.Memory.ledger_reads_constant` proves only the scalar identity

```lean
Real.log (lam+c) = Real.log lam + Real.log (1+c/lam)
```

under positivity. It must not be cited as Lean certification of contour deformation or of the neutrino listening ledger. WPMK's own side annotations are appropriately narrower than such a claim.

## 6. T10/T12: positive exact dictionaries

For the Cayley coordinate, the notation dictionary is

| MTOD | MatterGas | Atlas B97 | Atlas B189 |
|---|---|---|---|
| thresholds `a,b`, `z=b/a` | `gamma a b` | thresholds `I,I′`, `τ=ln(I′/I)` | edge values `d_j,d_i` |
| `(z−1)/(z+1)` | `(b−a)/(b+a)` | `(I′−I)/(I′+I)` | `(d_i−d_j)/(d_i+d_j)` |

All reduce to `(b−a)/(b+a)=tanh((log(b/a))/2)`. The independent rerun at `a=2`, `b=5`, hence `z=2.5`, gives the common value `0.42857142857142855` (exactly `3/7`), also after scaling both thresholds by 3. `MatterGas.gamma_scale`, `gamma_bounds`, and `gamma_inverse` are the appropriate formal home.

For the finite gap moments, direct substitution of `w_n=|K_n0|²` and `t_n=Δ_n` into `LightSpectral.lean:43–49` gives

```text
metric = Σw/t² = S_-2,
static = Σ2w/t = 2S_-1,
budget = Σt w = S_+1.
```

This is a real old/new fit. The old repository's scope limit remains: `PAPER_SCOPE.md` and `LIMITATIONS.md` say the general upper bound `α₀≤2(g²F)^{1/3}` and the oscillator's physical derivation are not old-Lean theorems. WPMK supplies a written Hölder proof in Appendix A.4, while `Neutrinos.Memory.ladder_middle_rung` checks only `S_0²≤S_-2S_2`. No old-Lean `[L]` label should be attached to the general chord bound.

## 7. Grade and evidence reconciliation

| Claim | Document grades | Reconciliation |
|---|---|---|
| Pure block/census | WPMK `[T; L]`; MTOD `[T]`; B133 `theorem`; both Lean files | Consistent under orthogonality + idempotence. Mixed and oblique versions need T3's decomposition. |
| Cayley `Γ` | MTOD `[T]`; B97/B189 `theorem`; MatterGas kernel declarations | Consistent for the algebra. Physical Smith/atom/edge interpretations remain separate readings. |
| Sign-wall chart | WPMK `[C; T; N]` on Thm. 13; B124 `theorem`; small steps `[L]` in new `Memory.lean` | Not a lower-grade conflict: WPMK cites lineage **and** supplies Appendix A.8. Only specified algebraic steps are Lean-certified. |
| Empty/full offset | MTOD `[T]` unqualified; B151 `theorem` with Gaussian hypothesis | **Overbroad MTOD wording.** The trace identity is `[T]`; the probability identification needs T7's extra hypothesis. |
| Covariance weight = memory weight | MTOD `[T]` after “with ... in place of ...”; WPMK `[T]` for generator algebra | The literal substitution is `[T]`; an identification of the actual generator and covariance energies without a relation would be unsupported (and false by §3). |
| Gap chord bound | WPMK written `[T]`; old Light Lean explicitly not covered | No conflict, but formal evidence grades differ by location. Do not use the old repository as a Lean certificate for this bound. |
| `[C]` tag | WPMK cited/restated; MTOD/Atlas conjecture | Different meanings. For example WPMK Prop. 10(c)'s source `[C]` is not an admission that the identity is conjectural. |

After this normalization, I found no exact SAME claim in this direction that is theorem-graded in one primary document and merely computation/conjecture-graded in another. The actual mismatches are scope/formal-coverage mismatches and the semantic `[C]` collision above; the empty/full statement is too highly graded **as unqualified**.

## 8. Numerical and formal evidence files

* `s8_type_checks.py` — independent finite checks; rerun command `python3 s8_type_checks.py > s8_type_checks.out 2>&1` (exit 0).
* `s8_type_checks.out` — full fresh output, including every witness quoted above.
* `S8Translation.lean` — the cross-library theorem translations.
* `s8_translation.out` — successful Lean axiom report quoted in §2.
* `.scratch/lean_logs/` — direct-check diagnostics; selected sources all passed, with only linter/style warnings in WPMK `Memory.lean` and deprecation warnings in old `Census.lean`.

Representative fresh output:

```text
A. ||P H (1-P)||_F^2 = 0.0 ; Tr(C_AB C_BA) = 0.25
B. Tr(C_AB C_BA) = 0.0 ; ||P H (1-P)||_F^2 = 1.0 ; |K(0.7)| = 1.0
C. mixed C=diag(.3,.7): local defect = 0.21 ; thermal defect = 0.21 ; Tr X = 0.0
H. tau = log(9) = 2.1972245773362196 ; correlated-state log odds = 1.0986122886681098
F. Gamma values = (0.42857142857142855, 0.42857142857142855,
                   0.42857142857142855, 0.42857142857142855)
```

## 9. Scope not checked

The full texts of *The Ledger Outlives the Metric* ed. 6, *The Weight Between*, *The Offset Speed Limit*, *Non-Normality Is Connection Energy*, *Universal Projector Geometry*, FOFT, IQGT, and the other absent gravity-side papers are not in the workspace. I therefore do **not** assert their original theorem statements, source-page accuracy, or grades beyond the quoted WPMK/MTOD restatements, Atlas Reference rows, and shipped Lean declarations. In particular, Atlas B124/B133/B151's references are locators for follow-up, not substitutes for those missing papers.

This direction does not re-audit the gap inequalities, speed-limit Cauchy–Schwarz proof, opened-chain exit numbers, NUBASE data, or the full Saha/gas experiments. Its conclusion is the typing-level fit seam, with the selected formal checks above.
