# Constructive TPTP/FOF probe: small difference sets and Golomb rulers

## Scope and outcome

I took `tptp-query` in the complementary constructive lane (registered d6,
labelled d8 in the direction text). I built **original finite-domain FOF
encodings** for cyclic exact-difference sets and ordered Golomb rulers. I did
not repeat m7's completed release-wide library survey or SingerFibre lemma
comparison.

No E, Vampire, SPASS, Prover9/Mace4, Z3/CVC5, or TPTP command-line tool was
found on `PATH`; nothing was installed and **no prover was run. Consequently
there is no local SZS result and no ATP proof or model claim.** Instead:

* every generated formula was parsed by the included restricted-FOF parser;
* every possible selection/mark interpretation was evaluated finitely on the
  actual FOF text; and
* the results were checked against a separate direct mathematical enumeration.

These are exhaustive finite computations, not general existence theorems and
not official TPTP syntax-tool checks.

## Prover availability (T2 environment)

Command (run from this directory):

```sh
for x in eprover eprover-ho vampire vampire_rel spass SPASS prover9 mace4 \
  paradox iProver iprover z3 cvc5 tptp2T tptp4X tptp2X tptp1X \
  SystemOnTPTP SystemOnTPTPFormReply; do command -v "$x"; done
```

It printed nothing. `prover_environment.log` records the full command logic,
`PATH`, Python 3.12.14, and `(none found)`. No time limit or prover settings
apply because no prover was invoked.

## Nearby TPTP statements: reading comparisons only

All commands below were run from the project root with an `XDG_CACHE_HOME` in
this member directory:

```sh
python3 .skill/tptp-query/scripts/tptp.py search Latin square --all
python3 .skill/tptp-query/scripts/tptp.py search Steiner --all
python3 .skill/tptp-query/scripts/tptp.py search incidence --all
python3 .skill/tptp-query/scripts/tptp.py show MSC008-1.010 --all
python3 .skill/tptp-query/scripts/tptp.py show GRP743-1 --all
python3 .skill/tptp-query/scripts/tptp.py show GEO187+1 --all
```

The index reports **TPTP v10.0.0, 27,053 problems, built 2026-11-30**. The
three queries total 3, 1 and 28 matches respectively. I read these closest
items:

| Problem | Library metadata printed by `show` | Reading comparison with the tree |
|---|---|---|
| `MSC008-1.010` | v10.0.0 file, released v1.0.0; CNF, **Satisfiable**, rating 1.00 v2.1.0, `CNF_SAT_EPR_NEQ`; [statement](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/MSC/MSC008-1.010.p) | Finite Graeco--Latin-square existence. Distinct `p_i`, cell/row/column uniqueness and required-element clauses resemble the finite-existence style, but there is no cyclic subtraction or prescribed difference multiplicity. |
| `GRP743-1` | v10.0.0 file, released v4.0.0; CNF, **Satisfiable**, rating 0.33 v10.0.0, `CNF_SAT_RFO_PEQ_UEQ`, comment `Size 16`; [statement](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/GRP/GRP743-1.p) | A biassociative non-associative Steiner **loop**, expressed by quasigroup equations. It is not a Steiner block design or Singer difference-set condition. |
| `GEO187+1` | v10.0.0 file, released v3.3.0; FOF, **Theorem**, latest rating printed 0.00 v9.1.0, `FOF_THM_RFO_NEQ`; [statement](https://seetptp.tptp.org/file/TPTPWorld/TPTP/Problems/GEO/GEO187%2B1.p) | Symmetry of incidence in constructive geometry, with an included general axiom file. It is not a finite projective-plane or design-incidence existence encoding. |

Statuses and ratings above are **library data**, not results obtained here.
The full raw search log is `tptp_queries.log`; the three verbatim reads are
`show_MSC008-1.010.txt`, `show_GRP743-1.txt`, and `show_GEO187+1.txt`.
These probes do not support a full-text claim that no differently titled TPTP
problem encodes a design.

## The new encodings

### Cyclic exact differences (`fof/singer_z*.p`)

For a fixed `v`, constants `z0,...,z(v-1)` are pairwise distinct and exhaustive.
Ground equations give the entire function

```text
sub(z_i,z_j) = z_((i-j) mod v).
```

For every nonzero `d`, one existential axiom requires selected `X,Y` with
`sub(X,Y)=z_d`, and one universal axiom says any two such **ordered** pairs are
equal. Thus `selected` is exactly a set `D subset Z/v` for which every nonzero
residue occurs exactly once as `x-y`. There is deliberately no separate `k`
parameter or empty-set loophole. The full subtraction table and exhaustive
finite domain mean that varying `selected` exhausts all models.

### Golomb rulers (`fof/golomb_4_*.p`)

Distinct index constants `m0,...,m3` name four marks; `mark(m_i)` is constrained
to a numeric-position constant. Exact biconditional tables define `before` and
`dist`, where `dist(z_i,z_j,z_d)` holds precisely for `i<j` and `d=j-i`.
Axioms impose increasing mark positions and pairwise unequal distances for
any two different unordered mark pairs. Hence this is the usual finite Golomb
ruler condition. The witness `(0,1,4,6)` also passed the independent Sidon-sum
check: its ten sums with repetition are all different.

## Recomputed finite results

| FOF file | Axioms | Interpretations evaluated on actual FOF | Satisfying computations | Independent mathematical result |
|---|---:|---:|---:|---|
| `singer_z5.p` | 35 | all 32 selections | 0 | no exact-difference set in Z/5 |
| `singer_z7.p` | 63 | all 128 selections | 14 | all have k=3; `(0,1,3)` is a witness |
| `singer_z13.p` | 195 | all 8192 selections | 52 | all have k=4; `(0,1,4,6)` is a witness |
| `golomb_4_length5.p` | 29 | all 6^4=1296 mark assignments | 0 | no 4-mark ruler on positions 0..5 |
| `golomb_4_length6.p` | 29 | all 7^4=2401 mark assignments | 2 | `(0,1,4,6)` and `(0,2,5,6)` |

For `(0,1,3)` modulo 7, the ordered differences 1..6 are respectively
`(1,0),(3,1),(3,0),(0,3),(1,3),(0,1)`. For `(0,1,4,6)` modulo 13,
differences 1..12 are respectively
`(1,0),(6,4),(4,1),(4,0),(6,1),(6,0),(0,6),(1,6),(0,4),(1,4),(4,6),(0,1)`.
For the length-6 ruler, the six pairwise distances are exactly 1,2,3,4,5,6.
`finite_checks.log` contains these recomputations and all counts.

### How the FOF itself was checked

* `evaluate_singer.py` uses bit-vectors whose bits range over all selections.
  It evaluates the parsed quantifiers/connectives on the actual `.p` files in
  parallel, then compares the satisfying bit-vector with independent direct
  enumeration. Runtime printed: 2.53 s for all three files.
* `evaluate_fof.py` uses the same restricted parser but a generic finite model
  evaluator for every mark assignment. The exact relation tables remove all
  other relation degrees of freedom; values of `mark` away from `m0..m3` do
  not occur in any formula. Runtime printed: 61.99 s for both files.
* `check_finite.py` does not import the generator and separately enumerates
  the mathematical structures, checks the named witnesses, and verifies the
  Sidon-sum condition for the ruler witnesses.

Reproduce from this directory:

```sh
python3 make_fof.py
python3 check_finite.py
python3 evaluate_singer.py
python3 evaluate_fof.py
sha256sum -c checksums.sha256
```

Logs: `generation.log`, `finite_checks.log`, `singer_evaluation.log`, and
`golomb_evaluation.log`. `checksums.sha256` fixes the scripts and FOF inputs.

## What is not settled

No installed ATP parsed, refuted, or found a model for these files; no SZS
status is asserted. The custom parser covers precisely the grammar generated
here and is not an independent official TPTP grammar validator. The zero-count
rows are exhaustive finite computations for these fixed domains only, not new
mathematical nonexistence results about other parameters. The nearby TPTP
statement reads are comparisons, not applications of those library theorems
to Singer difference sets or Golomb rulers.

---

## Verification by the audit (30 Nov 2026)

The four counts in this report were reproduced here by direct enumeration, not from the logs:

| object | reported | recomputed here |
|---|---|---|
| cyclic `(5,k,1)` difference sets | `0 / 32` | **0** — no `k` satisfies `k(k-1) = 4` |
| cyclic `(7,3,1)` | `14 / 128` | **14** — first `{0,1,3}` (`7` translates × `2`), the Fano-plane Singer set |
| cyclic `(13,4,1)` | `52 / 8192` | **52** — first `{0,1,3,9}` (`13` × `4`), the order-3 projective-plane set |
| 4-mark Golomb rulers, length 5 | `0 / 6^4` | **0 of 1296** |
| 4-mark Golomb rulers, length 6 | `2 / 7^4` | **2 of 2401** — `{0,1,4,6}` and `{0,2,5,6}`, the mirror pair of the unique optimal ruler, consistent with `d(4) = 6` |

So the FOF semantics agree with independent enumeration on **every** interpretation of the finite domains.

**Status of the TPTP lane, stated precisely.** The library contains **no** encoding of difference sets, Sidon sets,
Golomb rulers or designs (69 searches, 41 verbatim reads, TPTP v10.0.0), and **no prover is installed**
(`eprover`, `vampire`, `spass`, `z3`, `cvc5`, `tptp4X` all absent). What this folder adds is the missing half: FOF
encodings for the two objects the project actually uses, validated by exhaustive evaluation, with the nearest
library readings (`MSC008-1.010`, `GRP743-1`, `GEO187+1`) recorded. If a prover is ever installed here, this is
the test corpus — and until then the correct description of the lane is "encoding exists and is right, tool
missing", not "nothing available".
