# Failure register

Everything in this audit that did **not** pass, kept so it can be retried a different way later.
Three kinds: statements false as printed (**A**), true statements not yet formalized and why
(**B**), numerical claims that did not reproduce (**C**), and formalization attempts that failed
during this run (**D**, filled from the worker reports).

Nothing here is discarded. An entry is closed only by a compiling theorem or a corrected paper.
**One entry, A9, was withdrawn because the finding itself was wrong; it is kept, with the reason,
as the record of the one time this audit manufactured a defect.** A15 is the same failure in another
form and is *not* withdrawn: the sentence this audit wrote to repair A11 asserts a consequence that is
false, so the repair itself became a defect (open until P4 is applied).

---

## A. False as printed — refuted, three of them machine-checked

**A1. MTOD eq. (4) prints "projectors" where WPMK Theorem 8 needs *orthogonal* projectors.**
Refuted in Lean: `Fit.MThm8_fails_without_orthogonality` (in `Refutations.lean`). The path
`P(c) = [[c, 10], [c(1−c)/10, 1−c]]` is idempotent, `C = P(c)₀₀ = c ∈ (0,1)`, and at `c = 1/5`
the printed bound fails: `τ̇² = 625/16` against `4gS = 5009/200`. Fix: one word.
*Retry:* none needed for the statement. The **true** theorem in general form (`P = P†` ⟹ `τ̇² ≤ 4gS`,
WPMK A.5) is not in Lean yet — that is a live target. **The one-mode case is**: WPMK proves
`offset_gap_identity`, `offset_gap_nonneg` and `one_mode_speed`, and
`formal/Thm38_one_mode.lean` restates the inequality in the paper's own symbols
(`Fit.RedTeam.thm38_one_mode`, axioms standard). What is missing is the general `‖T‖² = 2S` step.

**A2. MTOD (2) and WPMK §4 give the empty/full log-odds without a Gaussian hypothesis.**
Refuted in Lean: `Fit.empty_full_needs_gaussian`. Two two-mode states with the same one-body
`C = diag(1/4,1/4)`: the product state has log-odds `log 9`, the correlated state
`¾|00⟩⟨00| + ¼|11⟩⟨11|` has `log 3`. Atlas B151 prints the hypothesis ("For a Gaussian fermion
state"); the two papers drop it.
*Retry:* formalize the Gaussian version — `P(empty) = Π(1−νᵢ)` for a product state — which is
finite and doable, and would restore the `[T]` on the right hypothesis.

**A3. MTOD §5's complex chain is asserted for `z ≠ −1` but is ill-posed at `z = 0`.**
`Fit.gamma_at_zero`: `‖Γ(0)‖ = 1` while `Re 0 = 0`, and `Log 0` is undefined. The repaired
statement is machine-checked: `Fit.gamma_norm_lt_one_iff` holds for every `z ≠ −1`, including
`z = 0`, with both sides false.
*Retry:* none — the Lean statement is the repair.

**A4. WPMK Prop 10(c) omits the branch-domain condition on the shifted contour.**
*Not* refuted in Lean (needs contour integration). Analytic counterexample: `K = diag(1,10)`,
`Γ` the ellipse `1.1 + 0.9cos t + 0.2i sin t` (real range `[0.2,2]`, principal-log admissible,
encloses 1 not 10), `c = −0.8`. Then `K + cI` is positive, `λ + c = 0.2 > 0`, `Γ + c` still
encloses `0.2` and excludes `9.2` — but `Γ + c` has real range `[−0.6,1.2]`, crosses the cut and
winds once about the origin, so the integral is undefined as printed.
*Retry:* for a diagonal `K` the ledger is a finite sum, so this is formalizable without complex
analysis — a good next target.

**A5. Atlas B124: "the two eigenvalues stay three units apart."** The gap is `3 + y/10`
(`3.01` at `y = 0.1`); WPMK prints it correctly. Wording only.

**A6. Atlas B126 prints `q_C(b) ≥ 0` without `K = K† > 0` and without `[P,K] = 0`.**
Witness for the missing positivity: `K = [[2,9],[0,5]]`, `P_Γ = [[1,−3],[0,0]]`, `b = (1,1)` gives
`q = −1` while `spec K = {2,5}`. **CLOSED in the commuting case, OPEN in general**, by `Fit.b126_nonneg`: under `K.PosDef`,
`P = Pᴴ = P²` and `P K = K P`, the form is `(P b)† K⁻¹ (P b) ≥ 0`. The commutation hypothesis is
not in the card either and is required — and it is not cosmetic: `P K = K P` means `K` preserves
the retained and discarded sectors separately, so the coupling block `P K (1−P)` vanishes. That is
the *uncoupled* case. A coupled sector split need not give a positive form, and that harder case is
what the Yang–Mills Schur-inertia certificate is built for. Record the entry as proved under the
commuting hypothesis and open to the extent the card claims more.

**A10. The audit's own universality sentence was false in four successive drafts.** Not a paper claim.
Draft 1 ("an example, not a consequence of the data") was false at fixed transverse `H`; draft 2 ("the
Hamiltonian is part of the preparation") false at fixed oblique `H`; draft 3 ("two levels, fixed
transverse") false at purely longitudinal `H`; draft 4 ("two levels, transverse or purely longitudinal;
nothing else, and never at `n ≥ 3`") false in the opposite direction — with `v = (1,0,1)` at `ν = ¾`,
`g = 1` the fibre `s = (½, ±1/√2, ½)` gives `R = 2/3` for **both** states, and at `n = 3` a transverse `H`
at `ν = ¼` gives `R = (4g−‖χ‖²)/(3g)` for every state (4,000 states to `1.6e-15`). Draft 5 states the
fibre condition instead of guessing a classification.
*Retry:* none — but note the pattern: every draft was built by generalising from the counterexample
that had just been found, and each died to the next one. The five failure axes were always right; it
was the attempt to turn them into an "iff" that kept failing.

**A9. WITHDRAWN — this finding was wrong, and the error was mine.**
It claimed the proof of Thm 5.4(b) prints a quadratic with an extra `u²` and that the arithmetic after
it does not close. Both claims came from misreading one symbol. The paper writes *"Put `W = w′` and
`r = √(E₀E_π)`"* — `r` is the **square root** of `E₀E_π` — and *"Lemma 5.1 makes `w²` and `v²` the
roots"* — the roots are the **opened** hoppings, not `w′²`, `v′²`. The entry above was computed with
`r := E₀E_π` (so `w′² − v′² = r` instead of `r²`) and evaluated at `w′²`, `v′²`. With the paper's own
convention every step is an exact identity:

* `2W² − r² = w′² + v′²` and `W²(W² − r²) = w′²v′²`, so `x² − (2W² − r² + u²)x + W²(W² − r²)` is
  `(x − w²)(x − v²)` — the `+u²` is `u²` in `v² + w² = 2W² − r² + u²`, and it belongs there;
* `w² − v′² = ½(u² + r² + D)` exactly;
* `F(D)F(−D) = W r²u²(W+r)²(W−r)(u²−r²)` exactly, and `F = 0` on `u² = r²`.

Both witnesses in the old entry are what the misreading computes: on `(v,w,u) = (3/10,1,1/2)` they are
`−21/200 ± 3√6/100` = `−0.031515`, `−0.178485`, while the paper's quadratic vanishes at its own roots
`{9/100, 1} = {v², w²}`. Reproduce with `results/scripts/exit_v4_thm54_check.py`, which runs the
paper's convention and A9's side by side. The theorem was never in doubt, and neither is its proof.
`results/edits/08` is withdrawn with it. **This is the one entry in this register that was not a defect
in a paper but a defect in the audit, and it is kept rather than deleted because the same misreading
would otherwise be made again.**

**A12. §2's signed offset is stated without the hypothesis that makes it defined: `0 < C < I`.**
Found by the v4 swarm (member m7) and checked here symbolically. `C = diag(0,1)` is a valid occupation
list — one filled mode, one empty — and then `det C = det(I−C) = 0`, `∏(1−ν) = ∏ν = 0`, so the printed
`τ = Tr[log(I−C) − log C] = log(det(I−C)/det C) = log P(N_A=0)/P(N_A=|A|)` is `0/0` and both matrix
logarithms are singular. **There is no continuity repair**: along `C_t = diag(at, 1−bt)` inside the open
interior, `τ(C_t) → log(b/a)`, which is `0` for `a = b` and `log 2` for `b = 2a`, so two admissible paths
to the same endpoint give two different limits.
**Repair, one clause:** state eq. (offset) for `0 < C < I` — the same hypothesis Theorem 3.8 already carries
three pages later — or, if saturated modes are to be kept, remove them and require the two probabilities to
be nonzero. Note what is *not* wrong: the `[T]` on `P(0) = ∏(1−ν)` and `P(|A|) = ∏ν` is correct at
endpoints; it is only the unqualified ratio that fails. Related but distinct from A2, whose Gaussian
hypothesis this paper does state. Reproducer: the swarm's `offset_domain_counterexample.py` (sympy, exits 0).
**Closed by the corrected paper.** `edits/13` is applied — eq. (offset) opens "For `0<C<I`" and carries the
saturated-mode sentence — and the abstract's copy of the formula got the same hypothesis in the final pass
(P6, `.tex` md5 `cd444596…`).

**A11. The commuting operator needs the cut to fall on a zero-weight bond, and the paper says so only four
pages later.** Two independent findings of the same fact (this audit's own probe, and the v4 swarm's member
m13, whose witness is exact). §5.2's sentence *"What is new here is that it uses only `h(k)² = E(k)²I`"*
(line 255) omits the other hypothesis; the theorem statement omits it too. §5.5 item 4 does say "nearest-cell
hopping", so the paper is not misdescribing itself in the end — but as printed, `T = T_L ⊕ T_R` fails as soon
as a hop spans two cells, and `[C_R,T_R]` is then no longer *forced* to vanish (it still can; **A15** gives
`h = 3q` with `h² = 9I`, a `15/8` crossing entry and `[C_R,T_R] = 0` exactly).
**Exact witness (m13).** `z = e^{ik}`, `e(k) = 3 + z + z^{−1} ≥ 1`,
`q = [[3i/4, 5z²/4],[5z^{−2}/4, −3i/4]]`, `h = e·q`, `E = e`, `P = (I−q)/2`. Then `q² = I`, so `h² = E²I`; `P`
is idempotent with range two; the **global** `[P,T] = 0` holds; and on the half-chain
`[C_R,T_R]_{(1,b),(2,b)} = 25/32` exactly (antisymmetric partner `−25/32`), while nearest-cell hopping gives
`½(−1+0+1) = 0` for the one crossing bond. Verified here independently (0.7812499999999959 against 25/32).
**Repair, one clause:** in Thm 5.2 and at line 255, add "with nearest-cell hopping" (or "assuming the cut
falls on a bond of weight `½(x_i+x_j+1) = 0`"), and note that `[P,T] = 0` alone does not descend to the block.
**Status: the repair is applied and the entry is closed** (line 256 of the applied `.tex`, `.tex` md5
`cd444596…`). The sentence that repair added over-claimed in its last clause; that is **A15**, also closed.
The line reference in this entry is the pristine file's; after the edits the sentence is line 256.
Reproducers: `results/scripts/exit_v4_commutator_scope.py` (numeric, `t₂ = 0.3`, interior commutator `7.8e1`)
and the swarm's `check_commutation_counterexample.py` (exact).

**A15. A11's repaired sentence asserts a consequence that is false: dropping the second hypothesis does not
force `[C_R,T_R] ≠ 0`.** In prose this audit itself added. Found by the check swarm (member m5) and
reproduced here in exact arithmetic independently of its scripts. The applied line 256 ends *"Without the
second hypothesis `[P,T]=0` survives but `T` no longer splits at the cut, and `[C_R,T_R]\ne0`."* The first
two clauses hold; the third does not. Keep the footnote's `q` and put `e_t = 3 + t(z+z^{-1})`,
`h_t = e_t q`, `E = e_t ≥ 1` (so `E > 0` for `|t| ≤ 1`), `P = ½(I−q)`, which is independent of `t`. Then
`q² = I`, so `h_t² = E²I` for every `t`, and `P = ½(I − h_t/E)` is an idempotent with the global `[P,T] = 0`.
Exactly, the only nonzero entries of the half-chain commutator are
`[C_R,T_R]_{(1,b),(2,b)} = 25t/32` and its antisymmetric partner. At `t = 0` the hopping is purely two-cell:
`h = 3q`, `h² = 9I`, `T_{(-1,a),(1,b)} = ½(−1+1+1)·15/4 = 15/8 ≠ 0` so `T` does **not** split, and yet
`[C_R,T_R] = 0` identically. So "a hop spans two cells" does not force the commutator to be nonzero: the
nonvanishing is carried by the dispersive `±1` hops, and is proportional to their weight. The paper's intent
is right — the natural dispersive two-cell analogue `h = [[iu, v+wz^{-2}],[v+wz², −iu]]` does have
`[C_R,T_R] ≠ 0` (`max 6.45e-2` interior) — only the universal wording is wrong.
**Repair, one clause:** line 256 "and `[C_R,T_R]\ne0`" → "and `[C_R,T_R]` need no longer vanish (for the
example in the footnote it is `25/32`)". Carried as **P4** in [`exit_v4_pass.md`](../exit_v4_pass.md) §13.
**Checked here** ([`results/scripts/exit_v4_thm52_counterexample.py`](../scripts/exit_v4_thm52_counterexample.py),
exact sympy on a 60-cell window; `[P,T]` vanishes on every interior entry at each `t`): `t = 1` gives `25/32`,
`t = ½` gives `25/64`, `t = 0` gives `0` with the crossing entries `T_{(-2,a),(0,b)} = −15/8` and
`T_{(-1,a),(1,b)} = 15/8` present. Reproducers: that script, and the swarm's `check_thm52.py` §D and
`pure2cell_num.py`.
**Closed by the corrected paper.** P4 is applied: the sentence now reads "…and `[C_R,T_R]` need no longer
vanish (for the example in the footnote it is `25/32`)". A11's own over-claim was corrected at the same time.


**A14. The abstract contradicts the body on the same number, and the body is right.** Line 41 says the
eigenvector residual is "below `8×10⁻¹²`"; line 287 says it is "at most `8.4×10⁻¹²`"; the shipped
`outputs/s15_exit_ladder_v2.txt:2` prints `8.37e-12`, and two independent reruns reproduce `8.37e-12`. One
number, three sentences, two pages apart — this needs no rerun and no environment to refute, only reading.
**Repair, one word:** "at most `8.4×10⁻¹²` in the reference run", which is what line 287 already says
([`edits/04`](../edits/04_spacing_bound.md) carries the wording). The same edit also carries the two
tolerance figures that are reference values rather than bounds (`2×10⁻⁸` → observed `2.2–2.4×10⁻⁸`,
`4.2×10⁻⁷` → observed `2.9–6.6×10⁻⁷`). Found by the v4 swarm (members m11, m16) and by this audit's own
reruns.
**Closed by the corrected paper.** `edits/04` is applied (`.tex` md5 `cd444596…`): the abstract now reads "at
most `8.4×10⁻¹²` in the reference run … the spacing agrees to `2.5×10⁻⁸` and the phase to `7×10⁻⁷`", the
evidence bullets print the same two protocol values, and `s18`'s `7.2×10⁻⁷` is now `8×10⁻⁷` in both the
§5.5 sentence and the status table. Three independent environments now sit under the printed figures
(`2.22–2.42×10⁻⁸` spacing, `6.59×10⁻⁷` phase, `7.57×10⁻⁷` for `s18`).

**A13. The proof of Thm 5.4(b) needs `v = 0` separated: at `v = 0`, `W = r` and its factorisation
proves nothing.** A real proof gap (found by the v4 swarm, member m10, and checked here symbolically in
the paper's symbols). The proof writes *"Since `0 < r < W` and `u > 0`, `F(D) = 0` forces `u² = r²`"*, using
`F(D)F(−D) = W r²u²(W+r)²(W−r)(u²−r²)`. At `v = 0` one has `E₀ = E_π`, so `W = w′ = E₀` and `r = √(E₀E_π) = E₀`,
i.e. **`W = r`** and the factor `(W−r)` vanishes; the identity then reads `0 = 0` and carries no
implication. It is not a formality: at `(v,w,u) = (0,1,½)`, `r = W = √3/2`, `D = 1` and `F = −√3/4`, so
`F(D) = 0` is false while `F(D)F(−D) = 0` is true.
`v = 0` is inside the stated domain (the domain lemma says `0 ≤ v < w`) and (b) is quoted at `v = 0`.
**And `v = 0` is the only such point**: `W² − r² = ((E₀−E_π)/2)²` identically, so `W = r` iff `E₀ = E_π` iff
`2vw = 0` iff `v = 0`. The conclusion is not in doubt — (c) already proves `θ = π/2 ⟺ u² = E₀E_π` at `v = 0`,
and at `v = 0` the paper's `F` reduces exactly to `E w²(2u² − w²)`, which vanishes iff `u² = w²/2 = r²`.
**Repair, one clause:** either restrict the forward implication to `v > 0` and invoke (c) at `v = 0`, or add
the dimer computation `F = E w²(2u² − w²)` for `v = 0`. Reproducer:
`results/scripts/exit_v4_thm54_v0_check.py`; ready-to-paste wording in
[`results/edits/10_thm54_v0.md`](../edits/10_thm54_v0.md).
**Closed by the corrected paper.** `edits/10` is applied: Thm 5.4(b)'s proof now separates `v>0` (where
`W²−r²=((E₀−E_π)/2)²>0`) from `v=0`, where the printed `F` reduces exactly to `F=E₀w²(2u²−w²)`.

**A8. The exit paper's Thm 3.1(1) prints a clause that is false: "and this needs no Hermiticity".**
With the paper's own definition `X_A = B_C B_C^*` and the corpus's own oblique idempotent
`C = [[2,1],[−2,−1]]` (`C² = C`, `C ≠ C*`): `A_C = 2`, so `A_C − A_C² = −2`; `T_A = (C−C²)_{AA} = 0`;
`B_C = 1`, so `X_A = 1`. The printed split `F_A = T_A + X_A` therefore asserts `−2 = 1`. The correct
non-Hermitian object is the product of the two off-diagonal blocks, Thm 4.1's `Y_A = BE` (the `(2,1)` block
times the `(1,2)` block; in §3's notation the `(2,1)` block is written `B_C^*`) — block multiplication gives
`F_A = T_A + Y_A`, and for idempotents `Y_A = A_C − A_C²`. **Not** `B_C D_C`: §3's `D_C` is the `(2,2)`
block, so that product is `a×b`, and on the witness below it is `−1` against `−2` (caught by the check
swarm, which is why this line no longer says `E_C` either — `E` is the isometry in Thm 3.8). That is exactly what Thm 4.1 already uses,
so §3 and §4 disagree. Two repairs, either suffices: delete the clause, or replace `X_A` by `Y_A`
throughout §3 (and stop writing the `(1,0)` block as `B_C^*`, which is what makes the identity look
free). The same witness is already in the shipped exit-filter protocol (`Y_A = −2`).
*Retry:* none for the statement; the formalised `boundary_posSemidef` and `boundary_le_quarter_C` are
scoped to Hermitian `C` and stay valid. **Added when v4's own Lean was compiled (24 Nov 2026):** the
package contains both halves and the paper's sentence straddles them. `MatterGas.block_defect_identity`
carries the hypothesis `hC : C.IsHermitian` — the [L] badge on item (1) points at *that* theorem — while
`VOTKP.MatterDisk.idempotent_cross` proves `B * E = A - A * A` from `C² = C` alone, **with no
Hermiticity**, i.e. exactly the sentence the paper should have printed. The repair is therefore not new
work: it is to make item (1) say what `idempotent_cross` says, or to drop the clause. Both files
typecheck (see `results/exit_v4_pass.md`).

**A7. My own spec's complex shift law was false.** `ledger_shift_log` was written for complex
`λ, c` with only `λ ≠ 0` and `λ + c ≠ 0`. It fails: `λ = −1, c = 2` gives `log(λ+c) = log 1 = 0`
against `log(−1) + log(−1) = 2πi`. Refuted in Lean by `Fit.ledger_shift_log_as_stated_false`, with
the singleton witness `ledger_shift_log_fin1_counterexample`. The repairs are proved:
`ledger_shift_log_real` (the paper's actual positive-real domain) and
`diagonalLogLedger_shift_of_arg` (complex, with the argument window that legitimises
`Complex.log_mul`). *Retry:* none — this one is closed, and it is a reminder that a branch cut is a
hypothesis, not a technicality.

---

## B. True, not formalized — with the exact obstruction

**B1. `α₀ ≤ 2(g²F)^{1/3}` for a general finite spectrum** (Light Cor. 4.8 = WPMK Cor. 7).
Obstruction: real cube roots combined with Hölder at exponents `3/2` and `3`. Attempted in batch
E; see D.
*Retry:* prove the weighted AM–GM form `3·Σw/t ≤ 2·Σw/t²·?`… the clean route is
`Real.geom_mean_le_arith_mean_weighted` with weights `wᵢ`.

**B2. The wall metric `g(0,y) = diag(1,−2y)/(1−y³)²`** (WPMK Thm 13). Obstruction: derivative of
a matrix-valued function of two real parameters; needs a Fréchet-derivative layer over
`ℝ × ℝ → Matrix (Fin 2) (Fin 2) ℂ`. The *algebraic* parts (idempotence, trace, self-adjointness
locus) are formalized — batch D.

**B3. The contour ledger. CLOSED for diagonal `K`.** `Fit.ledger_diagonal` proves
`(2πi)⁻¹∮_{|z−c|=R} f(z) Tr(z−K)⁻¹ dz = Σ f(λᵢ)` for a diagonal `K` whose spectrum lies inside the
circle, from Mathlib's Cauchy formula — the paper's ledger as an integral, not a definition. With
`f = log` it is the trace-log. The scalar parts are also proved: the shift law on its real domain,
the complex shift under an argument window, the scale law, and `τ = log det(I−C) − log det C`
(MTOD eq. (2)). What remains open is a **general** `K`: the Riesz projector and the contour
transport need the spectral theorem, so that is a genuine next target, not a variation.

**B4. `A = 2c/π²`, the census logarithm coefficient** (MTOD §1). Obstruction: a CFT asymptotic,
not finite algebra — no formal statement is even available. Also unreproduced numerically (C1).

**B5. The census exit at `⟨K⟩ = 2`** (MTOD §6.2). Obstruction: a finite-block spectral
computation whose continuum limit is not established; the value moves with the endpoint filter
(C2). MTOD itself grades the crossing `[V]` and the explanation `[C]`.

**B6. The neutrino ledger test `W` and the factor ≈ 2** (WPMK §7.4). Obstruction: external
simulation code; recomputed only from the shipped artifacts (ratio 0.5124).

**B7. Every `[H]` reading** — light as carrier, matter as source, `Γ` as a physical reflection
coefficient. Not propositions; nothing to formalize.

---

## C. Numerically unreproduced

**C1. `A = 2c/π²` to five digits.** My own free-fermion count, block sizes up to 800, gives
`N/(ln ℓ · ln 1/ε) ≈ 0.23–0.26`, not 0.2026. Pre-asymptotic, so inconclusive rather than
refuted; the script behind `0.202692` is not in the shipped package.
*Retry:* block sizes ~10⁴ with an extrapolation in `1/ln ℓ`, or locate the original script.

**C2. The exit digits at filter `1e-12`. DIAGNOSED — a resolution floor, not a protocol bug.**
Shipped record `review/incoming_exit_filter_results.json` has `0.1227913656` and `0.4742279558`; the
paper's `s09` prints `0.122721579` and `0.474123961`. The frozen script is in the package and was
rerun unchanged: it does not reproduce its own JSON at `1e-12` (`0.122768981916`, `0.474127178788`),
while at `1e-9` the two agree to `2.5e-9`. The level that sets the exit sits at the filter edge
(`|ν| = 1.21e-12` and `|1−ν| = 1.002e-12`), so its logarithm is only as good as that eigenvalue's
relative accuracy: a `1e-14` perturbation moves the exit by `7.0e-5` and `1.6e-4`, exactly the spread
of the three artifacts. The exit is stable to eight digits at `1e-9` and to three or four at `1e-12`;
below `1e-11` the filter also changes which exit is found (`0.16917` at `3e-12` versus `0.12277` at
`1e-12` for `m = 0.4`). *Retry:* quote filter `1e-9` with at most eight digits, or `1e-12` to three
digits beside the filter table. Evidence: `results/scripts/c2_filter_stability.py`.

**C3. K2 fails at `0.10069 > 0.05`.** Kept as a designed failure: the paper's own kill line, and
the reason the ledger's linear reading cannot carry the whole memory claim.

---

## D. Formalization attempts in this run — what failed and what it cost

The batches were run in parallel against the spec in `.scratch/fit/FORMALIZE_SPEC.md`. Result:
**18 of 18 targets proved exactly as stated, none weakened**, including the two the spec expected
to resist — `alpha0_cube_bound` (real cube roots and Hölder) and `wallChart_metric_formula` (a
derivative-defined metric).

| batch | target | outcome |
|---|---|---|
| A | `smithPower_eq_normSq`, `gamma_norm_lt_one_iff`, `gamma_norm_eq_one_iff` | proved as stated |
| B | `exit_quadratic`, `exit_closed_form`, `exit_lt_critical` | proved as stated |
| C | `books_ratio_scalar_edge`, `traceless_sq_eq_q_smul_one`, `q_eq_zero_iff_sq_eq_zero` | proved as stated |
| D | `wallChart_idem`, `wallChart_trace`, `wallChart_selfAdjoint_iff`, `wallChart_metric_formula` | proved, including the optional metric formula |
| E | `ladder_cauchy`, `alpha0_cube_bound` | proved as stated — E2 was expected to resist |
| F | cross-library dictionary | proved as stated |

**D1. Build-order failure in votkp-lean (tooling, not mathematics).** The first sweep reported
`built=13 failed=4`; all four errors were `object file ... does not exist` for `VOTKP.Smith.olean`
and `VOTKP.Observer.olean`. Recompiling in dependency order gave 15/15 with no errors.
*Retry note:* a `lake build` would have ordered these; with plain `lean` the order is manual.

**D2. The spec's own omission.** Batch C's definitions (`edge`, `bookMinus`, `bookPlus`, `q`) were
described in words but not given as Lean code; the worker reconstructed them from WPMK's text and
added `q_eq_half_symmetric_sub_skew` to certify that `q` is the trace form the paper means.
*Retry note:* a spec for a formalization should ship the definitions, not only their prose.

**D3. What resists and why** — see §B above. Of the two entries I expected to cost a project,
the B126 positivity turned out short — `P * K⁻¹ = Pᴴ K⁻¹ P` from Hermitian idempotence and
`[P,K] = 0`, then `K⁻¹ ⪰ 0` — and is now `b126_nonneg` in the package. The contour ledger for a
diagonal `K` is the one still open.

**D5. The audit's own reading of Prop 3.4 was wrong, and it made the paper look weaker than it
is.** `coverage_wb_exit.md` recorded the boundary coordinate as `Γ_b = |1−2λ|` and claimed a global
`2`-Lipschitz bound, concluding that the paper's `√`-Hölder form was slack on positive contractions.
Both are false. The coordinate is `Γ_b = √(1−4λ)`; `λ ↦ √(1−4λ)` has unbounded derivative at
`λ = ¼`, and `λ: 0 → ¼` gives `|ΔΓ| = 1` against `2|Δλ| = ½`, so no global `2`-Lipschitz bound
exists and the paper's `√` is **necessary**. Corrected in the coverage row and in its item 2.
*Retry note:* a "checked by hand" verdict must name the function it used. This one named the wrong
function and still agreed with itself.

**D4. `Matrix.PosDef` over `ℂ` needs `open scoped ComplexOrder` — and I got this wrong first.**
The B126 spec was written with `(hK : K.PosDef)` on a complex matrix and failed with
`failed to synthesize PartialOrder ℂ`. I recorded that as "`PosDef` does not exist over ℂ"; that is
false. Mathlib supplies a scoped `PartialOrder ℂ` through `ComplexOrder`, and with
`open scoped ComplexOrder` everything works, including `Matrix.PosDef.inv`, so no explicit
`PosDefC` predicate is needed. The worker found this and proved the target unchanged.
*Retry note:* a missing `open scoped` looks exactly like a missing instance. Check the scoped
namespaces (`ComplexOrder`, `MatrixOrder`, `Matrix.Norms.L2Operator`) before concluding that a
Mathlib notion is unavailable over a type.
