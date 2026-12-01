# TPTP audit for the Singer / Sidon / design tree

Member: **m7**. Skill: **tptp-query**. No repository tree files were edited.

## Findings

1. **T1:** In TPTP **v10.0.0** (27,053 problems), the title/known-name searches below located **no named encoding of a perfect/Singer/planar/cyclic difference set, Sidon set, Golomb ruler, or the ordered-difference relation used by `SingerFibre.lean`**. The only `singer` hit asks for the singer of U2. There are genuinely related-but-not-equivalent records: one equational Steiner-loop problem, three finite Graeco--Latin-square problems, 28 geometry problems whose titles contain `incidence`, and two Pappus problems whose formulae use an `incident` predicate. None of the statements read encodes a $(v,k,1)$ difference set or derives $k(k-1)=v-1$ from one.
2. **T2:** No E, Vampire, SPASS, SystemOnTPTP, or TPTP command-line executable was found on `PATH`. Nothing was installed and **no local prover was run; consequently there is no local SZS result**. The comparisons in §4 are explicitly reading comparisons of library statements to `results/formal/SingerFibre.lean`, not proofs by this audit.

These are search results, not nonexistence theorems. The skill searches only the one-line abstract-problem title and known names, at the starts of words, with all supplied words required. I did not perform a full-text search of every formula.

## 1. Provenance and exact method

All commands were run with `python3` **from the project root**, using

```sh
python3 .skill/tptp-query/scripts/tptp.py search WORD... --all
python3 .skill/tptp-query/scripts/tptp.py show PROBLEM --all
```

The index identifies itself as **TPTP v10.0.0, 27,053 problems, index built 2026-11-30**. A zero-result line below therefore means exactly **0 of 27,053 for that query**, under the title/known-name semantics just stated. The rating column is the index's v10.0.0 rating column: 0.00 means every state-of-the-art system in that release's test solved it, 1.00 none did, and `?` means unrated. Library statuses are not local prover results.

Evidence files in this member directory:

- `search_core.log`: exact T1 commands and all rows/no-result messages;
- `search_support.log`: broader controls and searches used to choose reading comparisons;
- `show_reading.log`: verbatim statements and headers for the nearest records, with their printed links;
- `show_incidence_headers.log`: a separate header and printed source link for each of the 28 incidence hits;
- `environment.log`: the prover/`PATH` check.

TPTP problem text and comments are data from the TPTP, (c) G. Sutcliffe and C. Suttner, reproduced by the skill verbatim from v10.0.0.

## 2. T1 query totals

Each entry in a cell was run as a separate `search ... --all` command.

| Query or queries | Exact outcome |
|---|---:|
| `perfect difference`; `singer difference`; `planar difference`; `cyclic difference`; `difference family` | **0 each** |
| `singer` | **1**: `CSR112+1`, “Who is the singer of the band U2?” |
| `sidon`; `sidon set` | **0 each** |
| `golomb`; `golomb ruler`; `ruler` | **0 each** |
| `distinct difference`; `unique difference`; `perfect ruler`; `costas`; `distinct sums` | **0 each** |
| `all interval`; `distinct distance`; `sparse ruler`; `optimal ruler`; `modular ruler`; `difference triangle`; `graceful permutation`; `singer cycle`; `cyclotomic` | **0 each** |
| `block design`; `balanced incomplete`; `bibd`; `steiner triple`; `triple system`; `symmetric design` | **0 each** |
| `kirkman`; `room square`; `orthogonal array`; `transversal design`; `packing design`; `covering design`; `tactical configuration`; `balanced design` | **0 each** |
| `projective`; `projective plane`; `projective geometry`; `finite geometry`; `finite plane`; `fano`; `desargues`; `desarguesian`; `hadamard`; `incidence structure` | **0 each** |
| `steiner` | **1**: `GRP743-1`, Steiner loop |
| `mendelsohn` | **8**, all “Fitting and Mendelsohn problem” logic records, not designs |
| `latin square` | **3**: the `MSC008` records below |
| `pappus` | **2**: `GEO167+1`, `GEO168+1` |
| `incidence` | **28**: the geometry records tabulated in §3 |
| `difference` | **146**, arithmetic/set-difference/ordinary-language uses rather than difference sets |
| `difference set` | **58**, titles about set difference, not planar difference sets |
| `design` | **62**, one NAND-gate and 61 VHDL/hardware records, not block designs |
| `block` | **52**, planning, blocking laws, description logic, and permission examples, not block designs |

The eight `mendelsohn` rows are `SYO565^7` (THF, CounterSatisfiable, 0.33), `SYO569^7` (THF, CounterSatisfiable, 0.33), `SYO887_22` (TFF, Theorem, 0.00), `SYO887^22` (THF, Theorem, 0.00), `SYO889_16` (TFF, Theorem, 0.00), `SYO889^16` (THF, Theorem, 0.17), `SYO891_16` (TFF, Theorem, 0.00), and `SYO891^16` (THF, Theorem, 0.08). A full read of representative `SYO887_22` gives Domain “Syntactic”, Released v8.2.0, and cites Fitting & Mendelsohn, *First-Order Modal Logic* (1998), via QMLTP. This rules out that name as a design hit without relying on its title alone.

### Closest named records

“Released” below is the initial release printed in the file header; status/rating/SPC are exactly the v10.0.0 index values. The links are those printed by `tptp.py show`.

| Problem | Released | Form; SZS status; rating; SPC | What the statement actually contains |
|---|---|---|---|
| [`CSR112+1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/CSR/CSR112%2B1.p) | v4.0.0 | FOF; Theorem; 0.60; `FOF_THM_RFO_NEQ` | Commonsense question about U2; irrelevant to Singer difference sets. Header read only (10,189 formulae). |
| [`GRP743-1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/GRP/GRP743-1.p) | v4.0.0 | CNF; Satisfiable; 0.33; `CNF_SAT_RFO_PEQ_UEQ` | Size 16, biassociative non-associative Steiner loop. Ten unit/equational clauses: quasigroup divisions, unit, `mult(A,mult(A,B))=B`, commutativity, biassociativity, and a negated associativity equality. **No point/block/incidence or residue-difference predicate.** |
| [`MSC008-1.002`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/MSC/MSC008-1.002.p) | v1.0.0 | CNF; Unsatisfiable; 0.00; `CNF_UNS_EPR_NEQ_NHN` | Order-2 Graeco--Latin-square instance: `latin`/`greek` predicates, row/column/cell uniqueness and existence, and ordered-pair uniqueness. This is finite first-order combinatorics, but **not a Golomb/Sidon or difference-set condition**. |
| [`MSC008-1.010`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/MSC/MSC008-1.010.p) | v1.0.0 | CNF; Satisfiable; 1.00; `CNF_SAT_EPR_NEQ` | Order-10 analogue with 61 clauses and ten explicitly distinct labels. Same structural comparison. |
| [`MSC008-2.002`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/MSC/MSC008-2.002.p) | v1.0.0 | CNF; Unsatisfiable; 0.00; `CNF_UNS_EPR_NEQ_NHN` | Alternative theorem formulation, known as `LATINSQ [SPRFN]`; header calls its 2x2 formulation “Buggy”. That comment is reported, not silently repaired. |
| [`GEO167+1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/GEO/GEO167%2B1.p) | v3.2.0 | FOF; Theorem; 0.80; `FOF_THM_RFO_NEQ` | Pappus1 implies Pappus2, with `colinear`, `incident`, point/line equality and join/meet axioms. Genuine abstract incidence geometry, **not a finite design**. |
| [`GEO168+1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/GEO/GEO168%2B1.p) | v3.2.0 | FOF; Theorem; 0.80; `FOF_THM_RFO_NEQ` | Converse Pappus statement; same conclusion. |

For `MSC008-1.002`, `-1.010`, and `-2.002`, the latest rating entries printed in the headers are respectively 0.00 at v9.3.0, 1.00 at v2.1.0, and 0.00 at v9.3.0; the table deliberately quotes the separate v10.0.0 index column and does not relabel those older header entries as fresh local runs.

## 3. The 28 `incidence` hits

All are in **TPTP v10.0.0**. Individual `show --header` commands, printed source links, initial releases, full rating histories, and SPCs are in `show_incidence_headers.log`. Grouping below changes no row: the first four are singleton rows; every later set contains its explicitly listed `+1,+2,+3` variants.

| Problem(s) | Form; status; v10 index rating; SPC | Title/content indicated by the row |
|---|---|---|
| `GEO127-1` | CNF; Unsatisfiable; 0.33; `CNF_UNS_RFO_SEQ_NHN` | Incidence on oriented curves defined using precedence |
| `GEO127+1` | FOF; Theorem; 0.48; `FOF_THM_RFO_SEQ` | Same |
| `GEO135-1` | CNF; Unsatisfiable; 1.00; `CNF_UNS_RFO_SEQ_NHN` | Ordering from betweenness and incidence |
| `GEO135+1` | FOF; Unknown; 1.00; `FOF_UNK_RFO_SEQ` | Same |
| `GEO187+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Symmetry of incidence |
| `GEO188+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | “Collary” [sic] to symmetry of incidence |
| `GEO189+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Same |
| `GEO190+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Same |
| `GEO196+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Symmetry of incidence |
| `GEO197+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Corollary to symmetry of incidence |
| `GEO198+1,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Corollary to symmetry of incidence |
| `GEO198+2` | FOF; Theorem; 0.20; `FOF_THM_RFO_NEQ` | Same |
| `GEO199+1,+2,+3` | FOF; Theorem; 0.00 each; `FOF_THM_RFO_NEQ` | Same |

Count check: $4+8\times3=28$. These records establish that TPTP contains **geometric incidence reasoning**. Their titles/domains do not supply the tree's finite cyclic ordered-difference relation, and no $(v,k,1)$ design parameter identity was identified. The fully read Pappus pair in §2 illustrates the kind of incidence content present; I did not claim to have read all 28 bodies.

## 4. T2: installed-prover check and reading-only comparisons

### No executable found

The exact checks and `PATH` are in `environment.log`. `command -v` returned no path for every one of:

```text
eprover eprover-ho eprover_ltb vampire vampire_sat spass SPASS
tptp4X tptp2T tptp2X tptp2f tptp2dfg SystemOnTPTP
```

A case-insensitive basename scan of every `PATH` directory for `eprover|vampire|spass|tptp|prover|prover9` found only `/usr/bin/sg_emc_trespass` and the duplicate `/bin/sg_emc_trespass` (matched by the substring `spass`), not an ATP. **No installation, SystemOnTPTP run, or local SZS test was attempted.** The fallback below is solely a reading comparison, as requested for this case.

### Comparison to `SingerFibre.lean`

The source file was read directly. Its relevant assertions include:

- `rootBlockMap_injective`: if `p` is injective, equality of `(p i,p(i+r))` and `(p j,p(i+t))` implies equality of `(i,r)` and `(j,t)`;
- `zero_differenceReps`: zero-difference ordered pairs are precisely the diagonal, of cardinality `D.card`;
- `sq_fibreCard_sum`: summing squared fibre sizes equals the cardinality of same-projection ordered pairs;
- `equal_projection_pairs` / `sq_fibreCard_sum_eq`: under one representation per nonzero kernel difference, that cardinality is `D.card + kernel.card - 1`;
- downstream cyclic/Singer support and second-moment identities.

The closest library statements read are:

| Problem and library metadata | Reading comparison, **not a run** |
|---|---|
| [`SET707+4`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/SET/SET707%2B4.p), Released v2.2.0; FOF, Theorem, 0.48, `FOF_THM_RFO_SEQ` | Proves components of equal Kuratowski ordered pairs are equal, using the included `Axioms/SET006+0.ax` naive-set definitions. This corresponds only to the pair-decomposition step in `rootBlockMap_injective`; it has no injective `p`, no modular indexing, and no cancellation step. |
| [`SWX033+1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/SWX/SWX033%2B1.p), Released v9.1.0; FOF, Theorem, 0.74, `FOF_THM_RFO_SEQ` | Its conjecture is cancellation of `@+` in its second argument on its `nat_succeeds` domain. The 53-formula software-verification development includes listed arithmetic lemmas and a purpose-built induction axiom. It resembles the final `add_left_cancel`, but is natural-number addition, **not `Fin s`/`ZMod s` wraparound**, and does not prove the pair-map theorem. |
| [`NUM877_1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/NUM/NUM877_1.p), Released v5.0.0; TFF, Theorem, 0.00, `TF0_THM_EQU_ARI_NDT` | The entire conjecture is $\forall X,Y:\mathbb Z,\ X-Y=0\Rightarrow X=Y$. This is the arithmetic ingredient behind the diagonal case of `zero_differenceReps`, not the finite-set cardinality equality, the fibre second moment, or the `D.card+K.card-1` identity. |
| [`NUN134-1`](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/NUN/NUN134-1.p), Released v8.1.0; CNF, Unsatisfiable, 0.11, `CNF_UNS_RFO_PEQ_UEQ` | A purely equational induction step for $2\sum_{i\le n}i=n(n+1)$, with successor/addition/multiplication axioms. It shares consecutive-product algebra with $k(k-1)=v-1$ but contains **no difference-set axiom, orbit/fibre count, or double-counting argument**, so it is not an encoding of that arithmetic consequence. |

Supporting exact searches: `plus function injective` = 1 (`SWX033+1`); `components equal ordered pairs` = 27 (including `SET707+4`); `difference identity` = 2 (`ARI093_1`, `NUM877_1`); `sum first natural numbers` = 1 (`NUN134-1`). Searches for `fibre`, `fiber`, `cardinality pairs`, `cardinality product`, `cardinality relation`, and `surjective kernel` each returned **0**. A broader FOF `cardinality` search returned 11 ontology/web-language cardinality problems, not finite fibre-counting identities.

## 5. What remains unsettled

- This audit does **not** rule out a differently named or body-only TPTP encoding, because the available search is over titles/known names rather than all formula text.
- It does not validate or refute any of the tree's floor, Sidon-constant, or fibre claims. In particular, TPTP's `Theorem`/`Unsatisfiable` statuses above belong to those library problems, not to the tree's lemmas.
- No local first-order prover was available, so none of the hand-restatements suggested in the task was executed, and no proof/model output was checked. The conclusions in §4 are comparisons of statements read verbatim.