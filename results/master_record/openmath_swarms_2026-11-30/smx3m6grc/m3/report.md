# TPTP / SingerFibre hypothesis-minimality audit (direction d8)

## Outcome and limits

No E, Vampire, SPASS, Prover9/Mace4, iProver, Paradox, Darwin, Z3, CVC5, or
TPTP2X/TPTP4X executable was found on `PATH`. The exact inventory is in
`prover_inventory.txt`. I installed nothing and made no SystemOnTPTP request.
Consequently **there are no local ATP runs, time limits, or SZS results to
report**. The three hand-written FOF files were not ATP/parser validated.
What follows consists of (i) reading comparisons with TPTP v10.0.0,
(ii) a Lean recheck of the tree file, and (iii) explicit finite mathematical
countermodels checked by `python3 minimality_checks.py` (Python 3.12.14,
exit status 0). These are deliberately not called ATP models or SZS statuses.

The mathematical minimality audit did settle a useful point: for the fibre
formula, the pointwise nonzero-difference hypothesis is stronger than
necessary. An aggregate condition is exactly what the pairwise-counting proof
requires.

## Tree proof recomputation

Command, run from the repository root:

```sh
lean results/formal/SingerFibre.lean
```

Lean 4.35.0 (commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`) exited 0.
There were only linter/deprecation warnings. The `#print axioms` outputs list
`propext` and `Quot.sound` for the root-map theorems, with
`Classical.choice` additionally for the finite-set/fibre declarations; no
other axioms were printed. Full output: `lean_recheck.txt`.
This verifies elaboration by the installed toolchain, not any TPTP translation.

## 1. Root/length map in FOF

`rootblock_full.p` relativizes the index and value types with `idx/1` and
`val/1`. Its mathematical core is

```text
p injective:       idx(X) & idx(Y) & p(X)=p(Y)  => X=Y
left cancellation: idx(X) & idx(Y) & idx(Z) & add(X,Y)=add(X,Z) => Y=Z

conjecture:
  p(I)=p(J) & p(add(I,R))=p(add(J,T)) => I=J & R=T
```

under the displayed index guards. The proof is direct: injectivity of `p`
gives `I=J`; after substitution, its second use gives
`add(I,R)=add(I,T)`; left cancellation gives `R=T`. No induction,
finiteness, or numerical arithmetic is needed in this abstract step.
`NeZero s` is used in the Lean setting to supply the `Fin s` cancellation
law, not as an extra logical premise of this derivation.

The probes `rootblock_without_p_injective.p` and
`rootblock_without_left_cancel.p` delete one premise each. Explicit finite
interpretations show that the respective remaining axiom set does not entail
the conjecture:

* **Delete injectivity of `p`.** Indices are `{0,1}`, the value sort is
  `{a}`, `p` is constant `a`, and index addition is XOR. Left cancellation
  holds, but `(0,0)` and `(1,0)` have the same image `(a,a)`.
* **Delete left cancellation.** Indices and values are `{0,1}`, `p` is the
  identity (hence injective), and addition is Boolean OR. This operation is
  associative, commutative, and has identity 0, but `(1,0)` and `(1,1)` both
  map to `(1,1)` since `1 OR 0 = 1 OR 1 = 1`.

The checker validates the sort conditions, every displayed universal
condition over these finite sets, and the collisions. These tests show that
simple premise deletion admits countermodels; they do not classify every
possible alternative axiomatization.

## 2. Fibre identity: a weaker exact hypothesis

Let `pi : E -> F` be additive, `K = ker(pi)`, and for `h in E` put

```text
R_h = {(a,b) in D^2 : a-b=h},   T = {(a,b) in D^2 : pi(a)=pi(b)}.
```

Additivity gives `pi(a)=pi(b)` iff `a-b in K`, so `a-b` partitions `T` over
`h in K`. Conversely, for every `h in K`, all of `R_h` lies in `T`. Group
cancellation gives `R_0` as the diagonal in `D^2`, hence `|R_0|=|D|`.
Therefore the exact identity is

```text
|T| = |D| + sum_{h in K\{0}} |R_h|.                                      (1)
```

Since `0 in K`, the original conclusion `|T| = |D|+|K|-1` is equivalent to

```text
sum_{h in K\{0}} |R_h| = |K|-1.                                         (2)
```

The tree's `hrep` says every summand in (2) is 1. It implies (2), but is
strictly stronger. By `sq_fibreCard_sum`, condition (2) therefore also
suffices for `sq_fibreCard_sum_eq`. Source inspection of
`support_deficit_bounds` shows that it invokes `hrep` only through
`sq_fibreCard_sum_eq`, so the same weakening propagates there. This
aggregate generalization is a hand-checked mathematical deduction; I did not
add a new Lean declaration for it.

The following independently checked finite examples establish both that the
old premise cannot simply be erased and that it is not necessary.

| Test | Explicit instance | Counts and result |
|---|---|---|
| Delete `hrep` | `pi : Z4 -> Z2`, reduction mod 2; `D=Z4` | `K={0,2}`, `|R_2|=4`; `|T|=8`, RHS `4+2-1=5`: conclusion false. |
| Delete additivity, retain `pi(0)=0` and `hrep` | `pi : Z4 -> Z2` has values `(0,0,1,0)`; `D={1,2}` | `K={0,1,3}`, `|R_1|=|R_3|=1`, but `|T|=2` and RHS `2+3-1=4`. |
| Delete zero preservation (also additivity) | `pi : Z4 -> Z2` is constant 1; `D={0,1}` | `K` is empty, so `hrep` is vacuous; `|T|=4`, natural-truncated RHS `2+0-1=1`. |
| `hrep` is unnecessary | `pi : Z10 -> Z2`, reduction mod 2; `D={0,1,2,3}` | `K={0,2,4,6,8}` and `(|R_2|,|R_4|,|R_6|,|R_8|)=(2,0,0,2)`. `hrep` fails, yet their sum is 4 and `|T|=8=4+5-1`. |

Over additive groups, full additivity already implies zero preservation:
`pi(x)=pi(x+0)=pi(x)+pi(0)`, then cancel `pi(x)`. Thus there is no
independent model retaining additivity while losing only zero preservation;
the third example intentionally relaxes both.

All tables in this section were recomputed by `minimality_checks.py`;
`minimality_checks.out` records its successful output, including Lean-style
truncated natural subtraction.

## 3. TPTP v10.0.0 reading comparison

Exact commands and unedited outputs are in `tptp_reading.txt`. All were run
as `python3 .skill/tptp-query/scripts/tptp.py ...` from the repository root.
The index identified itself as **TPTP v10.0.0, built 2026-11-30**.

Search totals (title/known-name prefix matching, not full-text search):

* `search injective --all`: 27 of 27053.
* `search cancellation --all`: 22 of 27053.
* `search fibre --all`, `search fiber --all`, `search kernel --all`,
  `search finite cardinal --all`, and `search pair injective --all`:
  no matches each.

Nearest statements actually read with `show NAME --all`:

| Problem | v10.0.0 search status / rating / SPC | Reading comparison |
|---|---|---|
| `SET716+4` | Theorem / 0.59 / `FOF_THM_RFO_SEQ` | Composition of injective mappings is injective, using the included set/mapping axioms. It shares generic injectivity reasoning but has neither cyclic addition nor equality of root/length pairs. |
| `GRP011-4` | Unsatisfiable / 0.11 / `CNF_UNS_RFO_PEQ_UEQ` | A five-clause group-cancellation problem. It isolates algebraic cancellation, not the injectivity-then-pair-recovery argument. |
| `RNG003-1` | Unsatisfiable / 0.00 / `CNF_UNS_RFO_SEQ_HRN` | Left cancellation for addition with `Axioms/RNG001-0.ax`; closer to the additive step, but contains no root/block map or fibre cardinality statement. |
| `MSC014+1` | Satisfiable / 0.00 / `FOF_SAT_RFO_NEQ` | A four-formula model-finding problem for a functional injective relation (`n=4`). Closest in model-finding method, but it uses `equalish`, not built-in equality, and has no addition or fibre counts. |

The library ratings above reproduce the script's v10.0.0 search table; they
are library data, not results from a local prover. The zero-hit keyword
queries do **not** justify a global claim that no relevant encoding exists:
the tool searches titles and known names, not all formula bodies. No TPTP row
reproves or refutes the tree's statements.

## Unsettled

* No ATP execution or independent TPTP parser validation was possible from
  the checked local tools, so the three `.p` files remain unrun hand
  transcriptions.
* The generalized aggregate fibre theorem and its propagation to the support
  inequality were proved by the displayed elementary counting argument and
  source-dependency inspection, not separately formalized in Lean.
* This direction did not perform the swarm's release-wide Singer/Sidon/
  Golomb corpus survey or the difference-set arithmetic-lemma proof; those
  belong to the other TPTP directions.
