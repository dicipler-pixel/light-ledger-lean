# The fit audit — everything, and where it is

One corpus: *Light Keeps the Ledger* 7.2, the gravity papers behind the Atlas, *What the Present
Must Keep*, *Matter, Then On Down*, *The Weight Between and the Exit Line*, and the Lean libraries
that ship with them. All of it is Jeromie Beasley's; no third party is credited with any result.

## Start here

| file | what it answers |
|---|---|
| [`fit_report.md`](fit_report.md) | do the papers fit? Verdict, the same/corollary/repair tables, the numbers re-run, and the merge plan |
| [`formal/README.md`](formal/README.md) | what is machine-checked: 296 library theorems recompiled, 69 in this package, 26 negative controls |
| [`retry/INDEX.md`](retry/INDEX.md) | every claim that did not pass, with the exact obstruction and the next step |
| [`cross_links.md`](cross_links.md) | the joins to the Yang–Mills, Coxeter and Two Trees projects, and the three corrections they produced |
| [`edits/`](edits/) | ready-to-paste replacement text for the sentences the audit found wrong, and one sharper constant |
| [`saturation_hunt.md`](saturation_hunt.md) | the saturation pair, verified; the converse hunted and killed — `R = cos²∠(Ċ,T)`, so the four data fix the velocity's length, not its direction ([`scripts/sat_converse.py`](scripts/sat_converse.py)) |
| [`coverage_wb_exit.md`](coverage_wb_exit.md) | every numbered statement in the weight/exit paper, and what was done to each |
| [`atlas_map.md`](atlas_map.md) | the Atlas read as a map: eight strata, 26 of 28 pairs bridged, the Wall stratum the hub, and the one hole (no card for the offset speed limit) |
| [`atlas_cards/`](atlas_cards/) | three draft cards in the Atlas's own field structure for the hole — the bound, its saturation, and where it breaks |
| [`wall_exact.md`](wall_exact.md) | the sign wall off the orthogonal locus: neutral inertia `(2k(n−k), 2k(n−k), 0)`, the nilpotent push `D²=0`, the ledger passing through (`Z = log(2+y/10)`), and the `3+y/10` gap |
| [`nonnormal_speed_limit.md`](nonnormal_speed_limit.md) | the speed limit off the orthogonal locus: the printed bound fails there (A1), what replaces it, and the exact step that breaks |

## The parts

**The audit.** `fit_report.md` is the synthesis; `fit_appendix/` holds the eight seam reports it is
built from, each with its own locators and reruns. `atlas_bridges.md` is the parsed Atlas, **regenerated from the v5 HTML** by
[`atlas/parse_atlas.py`](atlas/parse_atlas.py) — 211 cards, with the 48 four-field reference splits
carried through. The citation statistics in the fit report were taken from the earlier 207-card parse
of the v4 strings and are labelled as such there.

**The formal side.** `formal/` — `Seams.lean` (33 theorems joining the corpus to itself),
`Joins.lean` (25 joining it to the outside projects), `Refutations.lean` (11, of which four are
machine-checked refutations of statements false as printed), `Thm38_one_mode.lean` (3, the one-mode
speed limit in the paper's symbols), `MANIFEST.json` (69 entries for the first three, each
mapped to the paper claim it formalizes), and `./build.sh`, which reproduces the check.

**The failures.** `formal/FAILURES.md` is the register — false as printed, true but not yet
formalized with the exact obstruction, numerically unreproduced, and the formalization failures of
the run itself. `retry/` turns each open entry into a short work item with a `by sorry` stub in
`retry/stubs/`, excluded from the build.

**The joins.** `joins/` holds the three reports behind `cross_links.md`: the Schur dictionary, the
bridge's positive side, and the bridge obstruction. `nilpotent_wall.md` records the one principle
that unifies the ISCO, critical damping, Koenig/Koide and the peel wall, with the constant settled
at 18.

**The edits.** `edits/` — the wall paragraph citing v15's nilpotent principle, the v15 list entry
plus B13's constant, the Landen repair of the ladder modulus, the spacing tolerance, the scope
clause on the saturation sentence, and the sharper `8 ln 2` constant for pure states. `revisions/` holds the reworded
audit HTML and the review-sentence patch, so no outside reviewer is credited with the author's work.

**The specs.** `specs/` keeps the four round specifications as they were issued, so each report can
be read against what it was asked to do. Paths of the form `.scratch/…` in the historical reports
are the session's working cache, not part of the repository.

## Reproduce

```sh
cd results/formal && ./build.sh      # Seams, Refutations, Joins, Thm38_one_mode — all four compile
```
Needs Lean 4.35.0 with Mathlib prebuilt and the three sibling libraries' oleans; `build.sh` names
the paths and takes `LIGHT`, `MATTERGAS`, `VOTKP` overrides.
