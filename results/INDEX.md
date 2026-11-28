# The fit audit — everything, and where it is

One corpus: *Light Keeps the Ledger* 7.2, the gravity papers behind the Atlas, *What the Present
Must Keep*, *Matter, Then On Down*, *The Weight Between and the Exit Line*, and the Lean libraries
that ship with them. All of it is Jeromie Beasley's; no third party is credited with any result.

## Start here

| file | what it answers |
|---|---|
| [`fit_report.md`](fit_report.md) | do the papers fit? Verdict, the same/corollary/repair tables, the numbers re-run, and the merge plan |
| [`formal/README.md`](formal/README.md) | what is machine-checked: 296 library theorems recompiled, 69 in the first three files of this package (the count predates `Thm38_one_mode.lean` and `VpVnp.lean`), 26 negative controls |
| [`retry/INDEX.md`](retry/INDEX.md) | every claim that did not pass, with the exact obstruction and the next step |
| [`cross_links.md`](cross_links.md) | the joins to the Yang–Mills, Coxeter and Two Trees projects, and the three corrections they produced |
| [`edits/`](edits/) | ready-to-paste replacement text for the sentences the audit found wrong, and one sharper constant |
| [`saturation_hunt.md`](saturation_hunt.md) | the saturation pair, verified; the converse hunted and killed — `R = cos²∠(Ċ,T)`, so the four data fix the velocity's length, not its direction ([`scripts/sat_converse.py`](scripts/sat_converse.py)) |
| [`coverage_wb_exit.md`](coverage_wb_exit.md) | every numbered statement in the weight/exit paper, and what was done to each |
| [`atlas_map.md`](atlas_map.md) | the Atlas read as a map: eight strata, 26 of 28 pairs bridged, the Wall stratum the hub, and the one hole (no card for the offset speed limit) |
| [`atlas_cards/`](atlas_cards/) | three draft cards in the Atlas's own field structure for the hole — the bound, its saturation, and where it breaks |
| [`wall_exact.md`](wall_exact.md) | the sign wall off the orthogonal locus: neutral inertia `(2k(n−k), 2k(n−k), 0)`, the nilpotent push `D²=0`, the ledger passing through (`Z = log(2+y/10)`), and the `3+y/10` gap |
| [`nonnormal_speed_limit.md`](nonnormal_speed_limit.md) | the speed limit off the orthogonal locus: the printed bound fails there (A1), what replaces it, and the exact step that breaks |
| [`exit_v4_pass.html`](exit_v4_pass.html) | the same record, typeset in the papers' own house style — stylesheet, fonts and MathJax lifted from the v4 page at build time, with the build asserting the stylesheet is byte-identical to it |
| [`exit_v4_pass.md`](exit_v4_pass.md) | the exit paper v4 run against its own archive: the Lean compiled, the ten scripts rerun, A8 confirmed with a formal witness, **A9 withdrawn as an audit error**, and three of its quoted accuracies shown to be reference values |
| [`prior_sources.md`](prior_sources.md) | provenance of the 57 audited Atlas cards: the card's statement beside the earlier statement **quoted from the source**, its class (i)–(v), and an evidence tier per row — 56 quoted, one (B59) with no source, and 14 card defects listed |
| [`atlas_provenance.md`](atlas_provenance.md) | the 48 cards that name no paper: their reference fields, the A–F audit status and its counts, and the five unnamed sources — four of which `prior_sources.md` now identifies |
| [`vp_vnp/check.md`](vp_vnp/check.md) | the sixteen-matrix ratio (vp-vnp-links), re-derived from its definitions: 3/2 flat and 5/3 star reproduce, the `2−2^{1−n}` formula is the full-rank class not the rank-2 class, and nonpositively curved spaces reach 5/2, exceeding the note's cap of 2 |
| [`vp_vnp/plain_summary.md`](vp_vnp/plain_summary.md) | the tree-bound paper **in plain words**: the question, what is proved (every tree with at most six points), what is not, and where the honest doubts are — read this one first |
| [`vp_vnp/note_grid_k33.md`](vp_vnp/note_grid_k33.md) | the sixteen-matrix **tree bound**, stated as a conjecture and kept separate from what is proved: the 4×4 grid, the `K_{3,3}` extremiser at `R = 5/3`, the folding / vertex-slide / matching theorems, and **every tree with at most six vertices** (all six six-vertex shapes, `K_{1,5}` and `arms(1,2,2)` each with two independent proofs); open only in general. Its entry point is [`vp_vnp/verify_paper_claims.py`](vp_vnp/verify_paper_claims.py) |
| [`erdos30/README.md`](erdos30/README.md) | Erdős 30, the computable part: the finite Erdős–Turán count with all constants, sharp `c = 1,2,3` on `N ≤ 6,21,62` and sharp `c = 4` on `196…218` by integer certificates, 54 exact `h(N)` through `h(218) = 18`, the exact audit of the tabulated range (`max(h(N)−√N) = 26−√493` at `N = 493`, `h(N)−⌊√N⌋ ≤ 4` first at 217), **`h(587) = 28`**, one value past the table, by an endpoint lemma and again by a kernel-checked plateau theorem in Lean; **A–C: 107 independent checks, 0 failures**, plus the Lean development rebuilt from source and the certified excess records `0…17` (lower bounds only: `h(4118064) ≥ 2046`) — no progress on the conjecture itself |
| [`atlas/operator_first_atlas_continuous_v6.html`](atlas/operator_first_atlas_continuous_v6.html) | the Atlas with **B212** added: 212 cards, 212 TOC entries, 212 web nodes, 642 links. **[`atlas/card_to_add.md`](atlas/card_to_add.md)** is the card's text; **[`atlas/ball_records/README.md`](atlas/ball_records/README.md)** is the trial that produced it — four crossings with claim, check and kill line, scripts beside it |
| [`igp24/note_24T7418.md`](igp24/note_24T7418.md) | degree-24 fields with Galois group 24T7418: `r1` is the fixed-point count of complex conjugation, an involution, so the attainable signatures are exactly `{0,2,…,18,24}` — `r = 20` and `r = 22` are impossible and the signature table is complete, checked from the group and from LMFDB's fields independently; the `24T713` label of the competing construction is now settled without Magma too — PARI's degree-8 `polgalois` plus a product-action argument in GAP give order 384 and the label exactly (§7.1) |

## The parts

**The audit.** `fit_report.md` is the synthesis; `fit_appendix/` holds the eight seam reports it is
built from, each with its own locators and reruns. `atlas_bridges.md` is the parsed Atlas, **regenerated from the v5 HTML** by
[`atlas/parse_atlas.py`](atlas/parse_atlas.py) — 211 cards (the v6 page carries 212; the parse has
not been rerun against it), with the 48 four-field reference splits
carried through. The citation statistics in the fit report were taken from the earlier 207-card parse
of the v4 strings and are labelled as such there.

**The formal side.** `formal/` — `Seams.lean` (33 theorems joining the corpus to itself),
`Joins.lean` (25 joining it to the outside projects), `Refutations.lean` (11, of which four are
machine-checked refutations of statements false as printed), `Thm38_one_mode.lean` (3, the one-mode
speed limit in the paper's symbols), `MANIFEST.json` (69 entries for the first three, each
mapped to the paper claim it formalizes), and `./build.sh`, which reproduces the check.

**The provenance.** `prior_sources.md` is the audit of what the Atlas's earlier sources actually say: 57 cards,
each with the source's sentence quoted, a class, and a tier saying whether the quote was read in the source, read
by a swarm member with the text kept under `.ultramath/`, or is still only a believed locator. Four of the five
sources the Atlas listed as unnamed are now identified (B33, B62, B76, B77) and one reference was pointing at the wrong
paper (B53); the ready-to-paste field values are in [`edits/09`](edits/09_atlas_reference_fields.md), tested by
regenerating the Atlas and diffing — five lines change and nothing else. `atlas_provenance.md` is regenerated by
[`atlas/prov_doc.py`](atlas/prov_doc.py) from [`atlas/prov_fields.json`](atlas/prov_fields.json); change the JSON
and re-run it, or the document goes stale. Naming a prior source is prior-art attribution only: the Atlas front
matter — kept in the generator so regeneration preserves it — already says every bridge is his own work, and the
named papers are where a result he reached himself also exists.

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

## House style

The audit's documents are also published as HTML in the papers' own look:
`exit_v4_pass.html`, `prior_sources.html`, `coverage_wb_exit.html`,
[`paper/cross_links_to_v31_and_light.html`](paper/cross_links_to_v31_and_light.html),
[`paper/zenodo_and_drive_check.html`](paper/zenodo_and_drive_check.html).
They are generated, not hand-styled:

```sh
python3 results/paper/house_render.py results/exit_v4_pass.md results/prior_sources.md results/coverage_wb_exit.md \
    results/paper/cross_links_to_v31_and_light.md results/paper/zenodo_and_drive_check.md
```

[`house_render.py`](paper/house_render.py) reads the `<style>` block, the four font families and the
MathJax configuration out of `weight_between_exit_line_v4 (1).html` and pastes them in verbatim; the
build fails if the stylesheet in any output differs by one byte from the paper's. Restyle the paper,
re-run it, and every audit page follows.

## Reproduce

```sh
cd results/formal && ./build.sh      # Seams, Refutations, Joins, Thm38_one_mode, VpVnp, Section2 — all six compile
```
Needs Lean 4.35.0 with Mathlib prebuilt and the three sibling libraries' oleans; `build.sh` names
the paths and takes `LIGHT`, `MATTERGAS`, `VOTKP` overrides.
