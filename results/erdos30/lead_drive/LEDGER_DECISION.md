# Should the four-mark ledger be built now? No — and here is the reason on the record

Asked 30 Nov after the three 14-mark files arrived. The arity bound in
`BALL_MAPPER_FOURTH_READING_2026-11-29.md` says Sidon-ness of an extension is decided by its 4-subsets. The
tempting inference is: *then a ledger can be built from four-mark data, and the "quadruple form" the board
already tried is worth a second attempt.* The inference does not hold, and the record already contains the
reason.

## The three steps, and where the inference breaks

1. **4-locality is about the decision problem, not about counting.** The arity bound is a complete *test of
   membership*: `A ∪ Q` is Sidon iff every subset of `Q` of size ≤ 4 extends `A`. It is not a statement of the
   form "if `A` satisfies all 4-local conditions then `|A| ≤ …`". A bound on `h(N)` lives entirely on the
   quantitative side, which this theorem does not touch.
2. **The arity-4 *counting* relaxation is already recorded as vacuous.** `BOARD.md`, closed list: *"count-only
   relaxations — a relaxed support exists with every short difference present (missing mass 0)"*. That is
   precisely the failure mode a 4-mark ledger would inherit: every 4-local counting condition can be satisfied
   by a support with no size bound. This was tested here, not merely suspected.
3. **The lead already fired the kill line on S8.** `00_LEAD_NOTE_v23.md`: *"Both S8 baselines are saturated at
   `R = floor(D/k)`: the kill line fired, 'fails in this setup'. … If both are saturated, S8 is diagnostic
   only and the bound effort moves to S9."* S8 **is** the crowding-ledger order. It was run, saturated and
   closed by the lead, with the numbers in the board series now in this directory.

## What 4-locality does buy, stated so the "no" is not a shrug

* It makes any *search* over rulers a 4-local check — a speed and verification fact, useful for the
  placement loop and for checking a candidate in bounded work.
* It sharpens *diagnostics*, which is what S8 became in the lead's hands (the adaptive face menu, `206` vs
  `2 752` directions at `k = 14`).
* Neither is a bound, and the task is the bound. The floor lane is S9 and the arity bound does not touch it:
  `γ` is a functional of kernels and boundary vectors, not of marks.

## What would change this decision

Only one thing: evidence that the arity-bounded *counting* relaxation is non-vacuous at some arity ≤ 4 — i.e.
a class of supports with unbounded size that nonetheless satisfies all 4-local constraints. The record says
the opposite is true at arity 4, so as things stand there is nothing to build.

## The prior-art question, which is the owner's to settle

The three files are the owner's instrument, not this project's: they say so themselves (*"Instrument and loop:
Jeromie Beasley"*, *"supplied by Jeromie; independent reconstruction and adaptive reading by Dot"*). The
arity/locality structure and the adaptivity principle may already be the content of *Connection Energy*, which
is **not in this workspace** — one of ~17 of the owner's papers the Atlas names and the tree cannot read. Until
that text is here, this file should not describe the arity bound or the adaptive menu as new, and the
"four-mark ledger" idea should be treated as possibly a re-derivation of the owner's own book.
