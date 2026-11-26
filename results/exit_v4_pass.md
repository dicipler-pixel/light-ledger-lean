# The exit paper v4, tested: what its own archive says when it is run

**What this pass had that the earlier audit did not.** *The Weight Between and the Exit Line* v4 arrived
complete: the LaTeX (`paper/weight_between_exit_line_v4.tex`, 414 lines as deposited and 416 after the edits), ten Python scripts, their outputs,
two Lean projects, and the five false controls — plus a v3→v4 review ledger. Until now the paper was a PDF
and a rendered page, so every claim about it was a claim about prose. Everything below is a claim about
something that was run.

Sources are under `.scratch/fit/exit_v4/` (extracted from the attachment, untouched); the runner's copy is
`.scratch/exitrun/`, and the pristine outputs it is compared against are `.scratch/pristine/`. The `.scratch/`
tree is the cache the audit's own index describes; nothing here is a tracked artefact except this note, the
reproducer it names, and the two corrections it records.

---

## 1. The one defect that survives, now with a formal witness

**Thm 3.1(1): "… with `C² = C`, `X_A = A_C − A_C²`, and this needs no Hermiticity."** False as printed.
On the corpus's own oblique idempotent `C = [[2,1],[−2,−1]]`: `A_C = 2`, `F_A = −2`, `T_A = 0`,
`B_C = 1`, `X_A = B_C B_C^* = 1`, so the printed split asserts `−2 = 1`; the block identity gives
`F_A = T_A + B_C E_C` with `E_C` the `(1,0)` block, and `B_C E_C = −2` is right.

**New evidence, from the paper's own Lean.** The package proves both halves of the sentence and the
sentence straddles them:

| file | theorem | hypothesis on `C` | conclusion |
|---|---|---|---|
| `MatterGas/Boundary.lean:27` | `block_defect_identity` | `hC : C.IsHermitian` | `A − A² = T_A + X_A` |
| `VOTKP/MatterDisk.lean:57` | `idempotent_cross` | none | `B E = A − A*A` |

So the `[L]` badge on item (1) points at a theorem that *assumes* the Hermiticity the sentence says is not
needed, while the paper's Thm 4.1 states the correct non-Hermitian form (`Y_A = BE = A − A²`) and cites it.
The repair is to make item (1) say what `idempotent_cross` says — no new formalisation required.
Registered as **A8** in [`formal/FAILURES.md`](formal/FAILURES.md); [`edits/07`](edits/07_thm31_no_hermiticity.md)
carries the wording.

## 2. The other defect was mine, and it is withdrawn

**A9 is wrong.** It claimed the proof of Thm 5.4(b) carries a spurious `+u²` and that its arithmetic does
not close. The paper defines `r = √(E₀E_π)` and says the quadratic's roots are `w²`, `v²` (the opened
hoppings). A9 substituted `r := E₀E_π` and evaluated at `w′²`, `v′²`. In the paper's reading every step of
the proof is an exact identity — the quadratic is `(x−w²)(x−v²)`, `w² − v′² = ½(u²+r²+D)`,
`F(D)F(−D) = W r²u²(W+r)²(W−r)(u²−r²)`, and the converse closes on `u² = r²`. The two numbers A9 printed
(`−0.031515`, `−0.178485`) are `−21/200 ± 3√6/100`: precisely what the wrong-roots misreading computes. A9's real
witness is `−21/200 + 3√6/100`; the paper's quadratic vanishes at `{9/100, 1} = {v², w²}`.

Reproduce: `python3 results/scripts/exit_v4_thm54_check.py` (prints the paper's four identities and A9's
two numbers side by side). FAILURES A9 now reads as a withdrawal, [`edits/08`](edits/08_thm54_quadratic.md)
is withdrawn, and the reason is recorded in the file rather than deleted.

## 3. The Lean package, compiled

Lean 4.35.0, Mathlib prebuilt at `/opt/mathlib`, one file at a time with `LEAN_PATH` (no `lake build` here).

| file | result |
|---|---|
| `MatterGas/Boundary.lean` | 0 errors |
| `MatterGas/Saha.lean` | 0 errors |
| `MatterGas/Scalar.lean` | 0 errors |
| `MatterGas/Witness.lean` | 0 errors |
| `MatterGas.lean` (umbrella) | fails **only** for want of the four `.olean`s — `lean file.lean` does not emit them |
| `VOTKP/MatterDisk.lean` | 0 errors |

**The five false controls do fail for the intended reason — once the oleans exist.** Without them every
control dies at `import MatterGas` with "object file … does not exist", which demonstrates nothing; that is
the state the archive ships in, and it is what the earlier review flagged as unaudited. Building the oleans
by hand (`lean -o MatterGas/X.olean MatterGas/X.lean`, four times, then the umbrella) makes all five fail
with `unsolved goals` at their own asserted-false line:

```
LowMomentsDetermineThird.lean:5:59  QuarterTooSmall.lean:4:39  ReverseChargeOrder.lean:4:69
ScaleSensitivity.lean:4:63          ThermalAsBoundary.lean:4:35     — all "unsolved goals"
```

That is a positive result for the package and a one-line fix for it: ship, or document, the olean build.

**Elaboration is not a cost here** (measured, warm cache, one file at a time): `MatterGas/Boundary.lean`
1.77 s at 3.2 GB RSS (it imports five targeted Mathlib modules, not all of Mathlib);
`VOTKP/MatterDisk.lean` 3.62 s at 6.8 GB against a bare `import Mathlib` floor of 3.23 s at 6.8 GB — so
the paper's real content adds about 0.4 s over the import. Nothing needs profiling; the only build
obstacle is that this environment has no `lake build` (Mathlib is root-owned), which is why the oleans had
to be written by hand.

## 4. The scripts, rerun

`python3` 3.12.14, numpy 2.5.3, sympy 1.14.0, mpmath 1.3.0, scipy 1.18.1 (the README names 3.13.18; the
libraries match).

| script | verdict |
|---|---|
| `s16_weight_between_checks_v2.py` | every quoted line reproduces; two last-digit differences (defect-split residual `3.99e-16` vs `1.87e-16`; projector recovery `5.27e-16` vs `6.80e-16`) — BLAS-rounding, inside the README's tolerance statement |
| `s17_exit_converse_sympy.py` | output identical |
| `s05b_predict_exit.py` | exits `0.7474015 / 0.5291503 / 0.2357262`, differences `+3.83e-8, −5.06e-10, −1.39e-8` — inside "about 5×10⁻⁸ or less" |
| `s06_second_model_exit_law.py` | KILLED at three of four settings, `⟨K⟩ = 1.0224 / 1.0188 / 1.0150`; the paper's "≈1.02" matches |
| `s11_exit_quarter_turn_v2.py` | KILLED at its own bar; gaps `3.9e-6 … 3.35e-2`, matching the paper's "4×10⁻⁶ to 3.4×10⁻²" |
| `s15_exit_ladder_v2.py` | verdict 200/200 and residual `8.37e-12` reproduce **exactly**; **spacing `2.22e-8` and phase `6.59e-7` exceed the quoted `2e-8` and `4e-7`** |
| `s18_census_rotation_vs_abel.py` | `7.57e-7` against the quoted `7.2e-7` — exceeded by 5% |

**Three accuracy figures in the paper are reference-run values, not bounds.** The abstract says "the
spacing agrees to `2×10⁻⁸`, the phase to `4×10⁻⁷`", and §5.5 says the rotation "equals `θ/π` to
`7.2×10⁻⁷`". On this machine the corresponding maxima are `2.22×10⁻⁸`, `6.59×10⁻⁷`, `7.57×10⁻⁷` — each
above the printed figure, the phase by 57%. The conclusion is unaffected (200/200 verdicts, and the
agreement is still four to six digits), and the README already says quoted values are "the reference run
quoted in the paper". The *abstract* is where the over-precision sits, and one word fixes it: "to" →
"to about", or quote the three numbers as a reference run. This is the second environment on which the
ladder's spacing exceeds its stated bound; the first was recorded in the earlier pass at `2.42×10⁻⁸`.

**And the rendered page makes a fifth claim about itself that its own JavaScript breaks.** The Conventions
say the browser's Carlson-`R_F` integrals match the scripts "to `10⁻¹⁵`". The page computes
`kp = sqrt(1-k*k); Kp = Kk(kp)` with `Kk(k) = RF(0, 1-k*k, 1)`, so the parameter `kp²` is the square of a
rounded root: at the seed-15 point `k = 0.03127755104545996` the page gives `4.852091395600401` where the
scripts give `4.852091395600344` (80-digit truth `4.85209139560034339…`) — a disagreement of `5.7 × 10⁻¹⁴`,
58 times the claim. The repair is an identity rather than an approximation: `K(k′) = R_F(0, k², 1)`, since
`K(m) = R_F(0, 1−m, 1)` with `m = 1−k²`, so `kp` need never be formed. Two caveats when it is applied:
the claim should also be softened, because both routes degrade as `k → 0` (`k = 10⁻³`: page `4e-11`, scripts
`−1.4e-11`) and the slider reaches `v = 0.001`; and this touches nothing mathematical — not the ladder, not a
quoted number, only the page's arithmetic about itself. (Found by the swarm's member m2; verified here.)

One robustness note from the same audit, recorded because it is *not* a contradiction and could be mistaken
for one: `s11`'s per-point gate at `(u,v) = (0.7, 0.0656)` flips PASS→FAIL between runs, because the gate's
non-increase slack is `1e-9` and the displayed gap moves from `9.93e-6` to `9.94e-6`. The paper quotes no
per-point PASS, so nothing printed is wrong; the gate is just too tight to be portable.

**A fourth needs no rerun at all, because the paper contradicts itself.** Line 41 says the residual is
"below `8 × 10⁻¹²`"; line 288 of the applied file (287 deposited) says it is "at most `8.4 × 10⁻¹²`"; the shipped output prints `8.37e-12`. One
number, three sentences, two pages apart — that is readable without running anything, and it is the sharpest
form of the defect (swarm member m11's phrasing, which replaces my earlier rerun-based version).

**A fifth, in the same family.** The abstract says "the eigenvector
residual is below `8×10⁻¹²`". Its own `s15_exit_ladder_v2` prints `8.37e-12`, and this rerun reproduces
`8.37e-12` to three digits — so the residual is *not* below `8×10⁻¹²`, on the reference run or on this
one. That is a printed bound violated by the printed evidence beside it, not an environment effect. The
earlier pass recorded the same thing (`coverage_wb_exit.md`, `edits/04`); it stands, and it is the one
number here that a reader can refute without running anything.

## 5. Two database checks on the corpus the paper sits in

**KnotInfo (release 2026.11.2, Livingston–Moore).** The twist-knot Alexander polynomials used by Atlas
B50/B51/B52 are confirmed independently of the earlier derivation: `3_1: 1−t+t²`, `4_1: 1−3t+t²`,
`5_2: 2−3t+2t²`, `6_1: 2−5t+2t²`, `7_2: 3−5t+3t²`, `8_1: 3−7t+3t²`. Their roots give the reducible
locus `M = t + 1/t = 2 − 1/n` on the unit circle exactly for `n ≥ 1` (`M = 1, 1.5, 5/3` for 3₁, 5₂, 7₂)
and off it for `n ≤ −1` (`M = 3, 2.5, 7/3` for 4₁, 6₁, 8₁) — Klassen's odd/even split, as B50's row says.
And KnotInfo's own `signature_function` jumps at `θ/π = 0.3333333333`, `0.2300534562`, `0.1864294987` for
3₁, 5₂, 7₂, which are `arccos(M/2)/π` for those same three `M`: the jump locus of B7 is the unit-circle
Alexander root, confirmed from the database rather than from the derivation.

**LMFDB (via its MCP endpoint).** The two primitive quadratic characters the B11 row needs are `3.b` and
`4.b` (modulus 3 and 4, conductor 3 and 4, order 2, real) — retrieved. The value query then died:
`lfunc_lfunctions` has no stored special value, and the endpoint dropped the connection mid-query and
would not reconnect (two timeouts). So the L-value half was checked locally instead, to 16 digits:
`2D(e^{iπ/3}) = (3√3/2)L(2,χ₋₃)` (agreement `1.1e-16`) and `4G = 4D(i) = 4L(2,χ₋₄)` (exact), with
Humbert's `|d|^{3/2}ζ_F(2)/4π² = G/3` for `Q(i)` and `12 × G/3 = 4G`. B11's "two L-values of two
different imaginary quadratic fields" therefore stands as written; the LMFDB half is a partial
confirmation (the characters, not the values).

## 6. Thm 5.2: one positive result and one scope defect

**Positive: the author was right to quote a residual and not an operator norm.** The finite-window
commutator `‖[C_R,T_R]‖` on the paper's own chain is *not* small — 12.85, 25.7, 38.5 for windows of
40, 80, 120 cells — because `T`'s entries grow linearly with the cell index and the window's **far** end
is a truncation artefact. Restricted to interior cells `[5,25)` the commutator is `1.24 × 10⁻¹³`, and it
does not change with the window size. So anyone who had quoted the operator norm would have reported a
spectacular failure of a correct identity, and the review ledger's insistence that `8.4 × 10⁻¹²` is "not
an operator norm of `[C_R,T_R]`" is not a hedge — it is the only honest number. (The compressed block is
also not idempotent: `‖C_R² − C_R‖ = 0.55`, again a truncation effect, at the same end.)

**Scope defect: `h² = E²I` alone does not give `[C_R,T_R] = 0`.** Add a next-nearest-cell hop
`t₂ = 0.3` to the same chain. `h(k)² = E(k)²I` still holds exactly — with `q(k) = v + we^{-ik} + t₂e^{-2ik}`
one has `h² = (|q|² − u²)I` for *any* `q` — and the symbol identity `{∂_k(h/E), h} = 0` still holds, so
`[P,T] = 0` survives. But `T = T_L ⊕ T_R` fails: the bond `(−2,b)–(0,a)` crosses the cut with weight
`½(−2 + 0 + 1) = −½` instead of 0, so `(CT)_{RR} = C_RT_R + C_{RL}T_{LR}` keeps its second term and the
**interior** commutator is `7.8 × 10¹` — not an artefact, and stable in the window.

**An exact witness, found independently by the swarm (member m13) and verified here.** Take
`z = e^{ik}`, `e = 3 + z + z^{−1} ≥ 1`, `q = [[3i/4, 5z²/4],[5z^{−2}/4, −3i/4]]`, `h = e·q`, `E = e`,
`P = (I−q)/2`. Then `q² = I` so `h² = E²I`; `P` is idempotent with range two; the **global** `[P,T] = 0`
holds; and `[C_R,T_R]_{(1,b),(2,b)} = 25/32` **exactly** (partner `−25/32`), computed from
`[C_R,T_R] = T_RL P_LR − P_RL T_LR` with rational entries. I reproduced it independently
(`0.7812499999999959`), and the reason my first two attempts read zero is worth recording: they were
computing `[C,T]`'s RR block, which is zero *because* the global identity holds — the zero confirmed the
premise and not the conclusion.

The paper knows the hypothesis: §5.5 item 4 says "Theorem 5.2 uses only `h(k)² = E(k)²I` **and
nearest-cell hopping**". But the theorem's own statement does not say it, and the abstract's "commutes
entrywise with the half-chain correlation block" does not either. **Repair, one clause:** add to
Thm 5.2 "with nearest-cell hopping (`H_{ij} = 0` whenever the sites are more than one cell apart)", or
"assuming the cut falls on a bond of zero weight `½(x_i + x_j + 1)`". Reproduce:
[`scripts/exit_v4_commutator_scope.py`](scripts/exit_v4_commutator_scope.py).

## 7. Four directions that ran out of budget, and what their artefacts show

Four of the swarm's nineteen directions were abandoned before a report was written — the members'
budgets ended, so none of these has a verdict. Their scripts and notes survive under
`.ultramath/smwwninom/`, and the results are worth keeping, labelled for what they are: evidence, not a
submission.

* **Prop 3.4 and 3.5 (member m4).** Both Hölder constants are sharp, including equality at `λ = ¼`. And the
  projector extension is **not unique**: replacing both off-diagonal blocks by `−√(A−A²)` gives another
  Hermitian idempotent with the same diagonal blocks and the same `X_A`. The member's reading is right and
  is the point — line 139 says every `A` "has the projector extension `P_A = …`", i.e. exhibits one, and
  never claims uniqueness. So the obvious attack fails on the paper's own wording. (20,000 seeded complex
  tests; projector residual `2.2e-15`.)
* **Thm 5.2's second half (member m7).** The passage from the entrywise identity to eigenvectors is correct,
  and the proof it gives is what the paper should have: absolute summability from bandedness and exponential
  decay, `‖C‖ ≤ K(1 + 2q/(1−q))` by Young's inequality, hence `Cr ∈ ℓ²` and `T(Cr) = λCr`, so `Cr` lies in
  the same eigenspace; simplicity then gives `Cr = νr`, `ν = 0` included. Degenerate spectra, `Cr = 0`,
  slowly decaying `r = 1/((c+1)log(c+2))` and non-normality do not break it, and the paper's
  simplicity-qualified wording is exactly what the argument needs.
* **Thm 4.1 and Prop 4.2 (member m2).** The algebraic-multiplicity statement holds on a *defective* `A`
  (`Y_A` diagonal `0.25 + 0.18i`, `ν(1−ν)` matching, radial reconstruction error `0.0`), and the band average
  is an exact integral: at `(v,u) = (0.5,0.3)`, `(0.1,0.8)`, `(0.8,0.05)` the quadrature agrees with
  `1 + u²/(E₀E_π)` to `0`–`5e-51`.
* **Thm 3.8 and Prop 3.9 (member m15) — the one I most wanted a verdict on.** Rerun here: on 120 generic
  paths `τ̇² ≤ 4gS` with `max(lhs − rhs) = 0` and `min(rhs − lhs) = 1.46e3`; `‖T‖² − 2S` to `4e-13`
  relative; the trace-pairing identity to `1.3e-10`; constructed `Ṗ ∝ T` paths saturate to `4e-13`
  relative; and the Proposition pair over 4,206 time/sign cases with `|τ₊ + τ₋| ~ 3.7e-08` and
  `|g − ω²| = 4.4e-16`. No violation of the inequality anywhere. That is what a negative result on this
  theorem looks like, and it is the same conclusion the v3 round reached by a different route.

## 8. One strengthening the paper could print

**Every dimension pair attains the quarter bound in norm and in trace at once.** Thm 3.1(2) prints
`C = ½[[1,1],[1,1]]` as the case attaining `‖B_C‖ = ½`, and item (3) prints
`Tr X_A ≤ ¼min(a,b)`; both are attained by that single example only at `a = b = 1`. The swarm's member
m1 exhibits a family that attains both **for every `(a,b)`**:

$$C=\tfrac12\begin{pmatrix}I_a&J\\ J^{\mathsf T}&I_b\end{pmatrix},\qquad J\ \text{a partial isometry }(\min(a,b)\ \text{ones}),$$

for which `U = [[0,J],[Jᵀ,0]]` satisfies `U² = diag(I_a, I_a ⊕ 0) ⪯ I`, so `C ⪰ 0` and `‖C‖ ≤ 1`; and then
`‖B_C‖ = ½` and `Tr X_A = min(a,b)/4` simultaneously. Checked exactly over all 36 pairs with `a,b ≤ 6`, and
I re-derived the `(2,3)` case here. This is a strict sharpening of the printed statement rather than a
correction — the sort of thing a referee would ask for and the paper does not yet say.

## 9. Off the sampled region: the ladder degrades, and by how much

The 200-point test samples `E_π ≥ 0.2`. A stress audit outside that region (swarm member m4) diagonalised
plain `C` blocks with no finite-`T` selection at 1440 cells, at `(v,u) = (0.9, 0.0999)` where the gap is
`0.004471` and `u/(w−v) = 0.999`:

| level | `Re` error | `Im` error | `\|Δν\|` |
|---|---|---|---|
| `j = 0` (the level the paper selects) | `5.8e-15` | `1.1e-8` | `5.9e-9` |
| `j = ±1` | `7.6e-8` | `8.3e-9` | `5.4e-9` |
| `j = ±2` (never selected: `s15` keeps `\|Re ε\| < 1.5Δ`) | `8.2e-7` | `1.6e-8` | `4.1e-9` |

So the ladder's *form* survives far outside the sample — this is a negative result for the direction — but
the **spacing accuracy degrades from the quoted `2×10⁻⁸` to `7.6×10⁻⁸`** at `j = ±1` and `8.2×10⁻⁷` two
levels out. That is a third independent reason the abstract's "the spacing agrees to `2×10⁻⁸`" is a
reference value for the sampled region and not a portable bound (with the near-critical line, where
`s → 1` and occupations approach `0` and `1`, the conditioning is the paper's own §5.5 story). Recorded as a
scope datum, not a defect: nothing printed is contradicted, and the degradation is monotone and explicable.

## 10. The paper is frozen; the documents follow it

After the check swarm found six stale coverage rows, five edit headers still saying "not applied" and a
build log describing a three-file build, the paper itself is frozen at

* `.tex` md5 `65cf9e230b56608651db818eb6c2f225`, 22 pages, `783181` bytes,
  patch still 8 hunks / 10 removed / 12 added;

and no further edit will be made to it until the swarm has finished. Any later change has to move the
documents with it in the same commit, which is the failure mode this audit has now produced twice: a
correction applied to the paper and not to the pages that describe it.

**The freeze is lifted.** The swarm ended solved, 16 submissions accepted across its 21 directions, and
the final pass then applied the six pending edits and `edits/04` in one commit. The paper is now

* `.tex` md5 `cd444596f862a44643ef530ba629026c`, 22 pages, `783861` bytes, PDF md5
  `ebb1a7ef254a40efc0aca24630fd2e05`, patch **13 hunks / 17 removed / 21 added** (twelve in the `.tex`,
  one row added to the package README's Lean-grade table for `Section2.lean`);

built twice with `pdflatex -halt-on-error` (exit 0 both passes, no `LaTeX Warning`, no undefined
reference or citation), and the patch still reconstructs the applied `.tex` byte-identically from
`.scratch/pristine_paper/weight_between_exit_line_v4.tex` with no fuzz and no offset.

`results/formal/Section2.lean` now also sits in the package, at
`lean/formal_suite/Section2.lean` (md5 `873bf19c…`, byte-identical to the audit copy), and compiles there with
`lean -o` against the prebuilt Mathlib — so the paper's Prop 2.1 sentence ("`bridge_general` and
`real_window_iff` in `Section2.lean` of the accompanying formal suite") is backed by a shipped file, and the
README's grade table has a row for it. What is still not decided is whether to re-deposit.

Two build prerequisites worth stating because they are easy to miss: the `.tex` `\input`s `v4/literate.tex`
and lists `../scripts/s15_exit_ladder_v2.py`, so it builds **only inside the package tree** (paper/, v4/,
scripts/, figures/) — the `.tex` alone does not build. Rebuild entry point, verified after this pass: copy
the package, replace `paper/weight_between_exit_line_v4.tex` with the pristine file, `patch -p2` it with
`applied_edits.patch`, then `pdflatex` twice; that gives 22 pages and a PDF whose extracted text is identical
to the shipped one.

## 11. What this pass does not claim

* Edits 07, 10, 11, 12, 13 **and 04 are applied** to the paper (the twelve-hunk patch, md5 `cd444596…`);
  `edits/08` is withdrawn; `edits/01`–`03`, `05`, `06` and `09` are still proposals for other documents
  (MTOD, v15, the Atlas), which are the author's to accept.
* The Lean is typechecked, not axiom-audited: `#print axioms` was not run on the package's theorems here
  (the suite uses no custom axioms by inspection, but that is inspection, not a kernel check).
* `s15`'s 200 points and the verdict are reproduced; the *ladder form itself* is still [V] and the paper
  still says so. Nothing here closes the open step.
* The LMFDB value query failed; that part of §5 rests on mpmath, not on the database.
* §6's next-nearest-hop example is a defect of the *statement*, not of the theorem as used: the paper
  never applies Thm 5.2 outside nearest-cell hopping, and §5.5 says so. Nothing in §5's ladder rests on
  the missing clause.
* The `7.8 × 10¹` interior commutator is quoted as a norm of the window block; the check that it is
  stable in the window (rather than another artefact) is the pair of rows in the script, not a proof.

## 12. One more thing, cross-corpus

The paper's Thm 3.8 (`τ̇² ≤ 4gS` for orthogonal `P`) is Atlas **B208**, and the corpus's own
`Refutations.lean` (`Fit.MThm8_fails_without_orthogonality`) shows the same inequality **fails** for a
non-orthogonal idempotent (`625/16 > 5009/200`). The paper states it for projectors, so it is not in
conflict — but the paper's §3 never says what happens off the orthogonal locus, and the Atlas does
(B210). A reader coming from the Atlas will ask; one sentence pointing at B210 would close it.

## 13. The edits found after the freeze, and how each was applied

**Applied** in the final pass (`.tex` md5 `cd444596…`, patch 12 hunks): the four below, P5, P6 and
`edits/04`, which the swarm's last five submissions added while the paper was frozen. The wording each
one became is quoted, so a reader can check the page against the plan.

**P1. The abstract still contradicts the footnote.** Line 41 says *"The proof uses only `H(k)² = E(k)²I`, so
it holds without Hermiticity"*, while the §5.2 footnote added by A11 exhibits `h = e·q` with `h² = E²I` and
`[C_R,T_R]_{(1,b),(2,b)} = 25/32`. The eight-hunk diff never touched line 41. Repair: *"…uses only
`H(k)² = E(k)²I` together with nearest-cell hopping"*, matching the theorem's new hypothesis.
(Found by the check swarm, member m4.)
**Applied as:** *"The proof uses only `H(k)² = E(k)²I` together with nearest-cell hopping, which puts every
bond across the cut at weight zero, so it holds without Hermiticity."*

**P2. "the one crossing bond" is model-specific.** The clause added to Thm 5.2 reads *"with nearest-cell
hopping, so that the cut … falls on a single bond"*. That implication is false: `h = (3+z+z^{-1})σ_x` is
nearest-cell, has `h² = E²I`, and crosses the cut on **two** bonds — both of weight zero, so `T` still
splits and the theorem survives, but the singular "the one crossing bond" is a fact about the SSH chain, not
about nearest-cell hopping. Repair: *"…so that every bond crossing the cut carries weight
`½(x_i+x_j+1) = 0`"*. (Member m4.)
**Applied as:** *"…with nearest-cell hopping — hoppings only within a cell and between neighbouring cells.
Then `[P,T]=0`, and `T=T_L⊕T_R` has no entries across the cut between cells `−1` and `0`, because every bond
crossing that cut carries weight `½(x_i+x_j+1)=0`."* The proof's sentence moved with it: *"A nearest-cell hop
crosses the cut only from cell `−1` to cell `0`, where `x_i+x_j+1=0`; for this chain the crossing entry … is
the single bond `i=(−1,b)`, `j=(0,a)`."*

**P3. "Nearest-cell hopping" is used but never defined** (it appears at the theorem and at §5.5 item 4 only).
Repair: one clause at its first use — *"hoppings only within a cell and between neighbouring cells"*.
(Member m4.) **Applied** inside the P2 clause above, which is its first use.

A fourth, from the same report: the abstract's *"only `H(k)² = E(k)²I`"* and P1 are the same sentence, so
one edit closes both.

**P4. The sentence that repairs P1/A11 asserts a consequence that is false.** Line 256 ends *"Without the
second hypothesis `[P,T]=0` survives but `T` no longer splits at the cut, and `[C_R,T_R]\ne0`."* The first two
clauses hold; the last does not. (Found by the check swarm's member m5; reproduced here in exact arithmetic,
independently of its scripts — register entry **A15** carries the witness and the numbers.) The nonvanishing is
carried by the *dispersive* `±1` hops, not by the span: `h = 3q`, a purely two-cell chain, has `T` failing to
split and `[C_R,T_R] = 0` exactly. Repair: *"…and `[C_R,T_R]` need no longer vanish (for the example in the
footnote it is `25/32`)"*. Same pass as P1–P3. Two housekeeping items in **A11** go with it: the entry still
reads in the present tense although its repair is applied, and its line reference `255` is now `256`.
**Applied as:** *"…and `[C_R,T_R]` need no longer vanish (for the example in the footnote it is `25/32`)."*

So the final pass carries **four** paper edits (P1–P4), one of which is a correction to prose this audit itself
added, plus `edits/04`/A14.

**P5. The `[V]` tag ended up on a theorem pointer.** Line 327 now reads *"…its dimer branch checks the `k = 0`
reduction `θ = 2 arcsin(u/w)` to `2.2×10⁻¹⁶`. The dimer spectrum itself is Theorem 5.4(c) `[V]`"*, and the
status table grades the same result `[T]`. No shipped script measures the dimer spectrum — `s15`'s `v = 0`
branch compares the closed form with `2 arcsin(u/w)` and never builds the block — so a `[V]` ("verified
numerically with the stated controls") survived on a clause nothing verifies. Repair: move the tag one
clause to the left, `… to 2.2×10⁻¹⁶ [V]. The dimer spectrum itself is Theorem 5.4(c).` (Member m14, who then
measured the spectrum himself: the cut level is `2i arcsin(u/w)` to `1.4×10⁻¹³`, so the theorem is right and
only the tag was in the wrong place.)

**P6. The abstract prints the offset with no domain.** Line 37 says *"The signed boundary offset
`τ = log det(I−C_A)/det C_A` moves no faster than `τ̇² ≤ 4gS`"*, after A12/`edits/13` put `0 < C < I` on the
equation and on Theorem 3.8. At `C_A = diag(0,1)` the abstract's formula is `log(0/0)`. Defensible as a
summary of the theorem, but it is the first place a reader meets the formula. Repair: *"For `0 < C < I` the
signed boundary offset …"*. (Member m10.)
