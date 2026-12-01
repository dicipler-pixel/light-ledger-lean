# Index — what is in this folder and where to start

This is the working tree of the audit, on branch `handoff/erdos30`. Everything here is Jeromie Beasley's
mathematics; the audit's job was to check it, correct it, and record what survives. **Read
[`results/STATE_OF_WORK.md`](results/STATE_OF_WORK.md) first** — it is the whole of the most recent session in
one document, with every retraction named.

## Start here

| file | what it answers |
|---|---|
| [`results/master_record/ERDOS30_MASTER_RECORD_v1.md`](results/master_record/ERDOS30_MASTER_RECORD_v1.md) | **1 Dec 2026: the cross-referenced master record** of all Erdős 30 work (this branch, the Drive workbench, the Open Math ledger): credit, graded results, walls, Jeromie's instruments, the false and true sides, housekeeping |
| [`results/STATE_OF_WORK.md`](results/STATE_OF_WORK.md) | the session's findings in one document: the Erdős 30 floor, the gap lane, the literature corrections, the open items |
| [`results/INDEX.md`](results/INDEX.md) | the earlier fit audit: do *Light 7.2* and the gravity papers fit, statement by statement |
| [`results/erdos30/BOARD.md`](results/erdos30/BOARD.md) | the Erdős 30 board: every lane, what closed it, and why |
| [`results/formal/README.md`](results/formal/README.md) | what is machine-checked, and how to rebuild it |
| [`results/retry/INDEX.md`](results/retry/INDEX.md) | every claim that did **not** pass, with the obstruction and the next step |

## The four bodies of work, in one line each

| where | what |
|---|---|
| [`results/erdos30/`](results/erdos30/) | **Erdős 30.** `L1_analytic/` the `0.9428095` certificate, its family limit `2√2/3`, the COT improvement `1.88607→1.8860636`, the effective bound `+0.4483`, and a self-built 129-inequality certificate. `L2_instrument/` the gap and projection lanes, `M(q)`, and the blocking-set reformulation. |
| [`results/corpus/`](results/corpus/) | **The papers**, fetched from Drive and extracted to text, with a manifest of ids and hashes so each is re-fetchable |
| [`results/vp_vnp/`](results/vp_vnp/) | **The tree-bound conjecture** on `M₂(F₂)`: the grid reformulation, the `K₃,₃` extremiser, the conjecture in four equivalent forms, and the eleven excluded routes |
| [`results/formal/`](results/formal/) | **The Lean package** that reproduces the machine-checked claims, with `build.sh` and `FAILURES.md` |

## What this folder is not

* Not a claim that any paper is right. Every finding has an evidence class; `results/retry/INDEX.md` exists
  precisely because some of it is not.
* Not attributed. The mathematics and the instruments are the owner's. Where a result was reinvented from the
  literature, the prior source is named in the relevant note; where the audit itself was wrong, it says so in
  place and names the correction.
* Not complete. The open items and their priority are at the end of `results/STATE_OF_WORK.md`.
