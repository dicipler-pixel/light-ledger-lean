# What was actually run, and what it printed

Lean 4.35.0, Mathlib prebuilt at `/opt/mathlib`, no `lake` build (the checkout is root-owned).
Every check below was run in this VM; the counts are from those runs.

## 1. The three sibling libraries

```
Light (this repo)      13 modules   -> 0 errors each
MatterGas               5 modules   -> 0 errors each
votkp-lean             15 modules   -> 0 errors each
```

Build used for each file: `lean -o <file>.olean <file>.lean` with `LEAN_PATH` set to that
library's root ahead of the preset Mathlib path. The first attempt at votkp-lean reported
`built=13 failed=4`; the four were build-order failures (`VOTKP.Smith.olean`,
`VOTKP.Observer.olean` missing when their dependants were compiled first), not proof failures —
after building in dependency order all 15 compile with 0 errors.

## 2. Negative controls (all must fail to compile)

```
light-ledger-lean   6/6 rejected, each with `unsolved goals`
MatterGas           5/5 rejected, each with `unsolved goals`
votkp-lean         15/15 rejected
```

## 3. Theorem counts (declaration count in source)

```
light-ledger-lean  122   (LightBridges/*.lean + OpticalMetric + Rigidity + LightCompletion + LightSpectral)
MatterGas           34
votkp-lean         140   (VOTKP/*.lean; the separate two-trees/ project adds 177 more and is
                          not part of this corpus)
total              296
```

## 4. The formal package here

`./build.sh` compiles six files: `Seams.lean` (33 theorems), `Refutations.lean` (11), `Joins.lean` (25)
— 69 in the three the MANIFEST covers — plus `Thm38_one_mode.lean` (3), `VpVnp.lean` (21) and
`Section2.lean` (3), 96 in all. Every `#print axioms` line lists only
`propext, Classical.choice, Quot.sound`; there is no `sorry` and no project axiom outside
`retry/stubs/`, which the build does not touch.

`MANIFEST.json` maps all 69 theorems of the first three files to the paper claim each formalizes; `Thm38_one_mode.lean` (3 more, 72 in total) was added later and is not yet in the manifest.

**Final run of `./build.sh` (26 Nov 2026, after `Section2.lean` joined the build):** exit 0 in 26 s,
last line `== Seams, Refutations, Joins, Thm38_one_mode, VpVnp and Section2 compiled`, 0 error lines,
0 `sorryAx`, and 48 `depends on axioms` lines, every one of them
`[propext, Classical.choice, Quot.sound]` and nothing else (27 style warnings, no `sorry`). The quote
that stood here before — `== Seams, Refutations and Joins compiled`, 29 axiom lines — was the
**three-file** run from before `Thm38_one_mode`, `VpVnp` and `Section2` were added; it could not have been
produced by this `build.sh`, and the check swarm's member m2 caught it. Run from `results/formal` with
`./build.sh`; the log is deterministic, so a rerun reproduces the same set of lines.

## 5. What is not in this log

The numerical and symbolic checks of the fit audit itself (the wall chart, the Petermann integral,
the exit bisections, the free-fermion count) — those are in `results/fit_report.md` §6 and the
seam reports in `results/fit_appendix/`. They are computations, not proofs, and they carry the
grades the report gives them.

## 6. The three Singer files join the build (30 Nov 2026)

`SingerSelection.lean`, `SingerFourier.lean` and `SingerFibre.lean` are the Erdős 30 gap lane's formal
side, taken from swarm `smx3fol7a` submissions m4 and m6 and re-checked here from independent copies with
the `#print axioms` exports appended. They import only `Mathlib` — no sibling library, so they do not depend
on `LIGHT`/`MATTERGAS`/`VOTKP`.

| file | what it pins down | what it leaves on paper |
|---|---|---|
| `SingerSelection.lean` | the extremal selection lemmas **with their equality cases**: density `0 ≤ f ≤ 1`, mass 1, minimum mean `a+1/2` ⟹ `f` is uniform on `(a,a+1]`; the maximum-mean dual; and the two block-law specialisations (`first_law_eq_base`, `block_law_eq_base`) | compactness and stationarity of the rescaled gap process |
| `SingerFourier.lean` | the uniform-law character `∫ e^{3πix} = −2/(3π)` by exact antiderivative; `6 − 20/π < 0`; and `no_six_gram`, the contradiction for a PSD real bilinear form with six unit vectors and every off-diagonal `−2/(3π)`, with **no independence hypothesis** | the identification of the stationary correlations with that value, and the passage from capacity to measures |
| `SingerFibre.lean` | `(root, length) ↦ (p i, p (i+r))` is injective, so the `h` block families are disjoint and the capacity has **no factor `h`**; `Σ_y f_y² = k + n − 1` for any planar difference set; and `2(k−s)+1 ≤ n`, i.e. `0 ≤ k−s ≤ (n−1)/2`, **without** any fibre-size hypothesis | the asymptotic rewrites that turn these into `s = q + O_n(1)` |

**Run of `./build.sh` (30 Nov 2026, with the three files in the build):** exit 0 in 32 s, last line
`== Seams, Refutations, Joins, Thm38_one_mode, VpVnp, Section2 and the three Singer files compiled`,
**0 error lines, 0 `sorryAx`, 75 `depends on axioms` lines** (the 48 of the previous run plus 27 new), every
one of them `[propext, Classical.choice, Quot.sound]` or the `[propext, Quot.sound]` of the two injectivity
lemmas, and nothing else. `MANIFEST.json` carries 12 new entries for these theorems with their statements and
the paper or report claim each one backs.

**Scope, stated narrowly because it is easy to overclaim here.** These files do not prove the strict
`3/2 + ε` improvement, and they do not supply an `ε` or a threshold. What they remove is the possibility that
the two load-bearing steps are *false*: the equality cases in the selection lemmas, and the exactness of the
`h`-free capacity. The analytic bridge between them stays a paper argument, and the record says so in
`results/erdos30/L2_instrument/lambda/SWARM_smx3fol7a.md`.
