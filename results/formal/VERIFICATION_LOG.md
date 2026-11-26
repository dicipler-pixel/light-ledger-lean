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
