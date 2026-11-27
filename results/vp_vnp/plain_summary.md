# The tree-bound paper, in plain words

*No formulas. The paper itself is [`note_grid_k33.md`](note_grid_k33.md); this page says the same
things without the machinery.*

## The question

There are exactly sixteen 2×2 matrices whose entries are 0 or 1. Any two of them are either "close"
(their difference has rank 1 — 72 pairs of the 120 are like this) or "far" (rank 2 — the other 48).

Now take a tree: dots joined by edges of chosen lengths. Put each of the sixteen matrices on one of
the dots. Measure distances between dots along the tree. Average the squared distances over the 48
far pairs, and separately over the 72 close pairs, and divide the first by the second. Call the answer
`R`.

**The claim: `R` is never more than 5/3, whatever tree you use and however you place the matrices.**
And 5/3 is actually reached, by one arrangement — a star with three equal legs, the seven "not close"
matrices sitting at the centre and the nine close ones spread three to a leg.

Why it might matter: the same ratio has different ceilings in different kinds of space — 3/2 for
ordinary flat space, 5/2 for a particular product space, 4 if you allow any distance at all. So trees
sit between 3/2 and 5/2, and knowing exactly where tells you how much distortion a tree can absorb.

## What is now proved

- **Every path**, of any length.
- **Every tree with at most five dots.**
- **Every tree with exactly six dots** — all six possible shapes of such a tree.

In other words: **every tree with at most six dots, with no exceptions and no leftover cases.**

Two of the six-dot shapes were stubborn enough to need computer searches over billions of
arrangements. Each of those was done twice, by two genuinely different methods, and both times the
answers agreed — which is the only reason I am willing to call them done.

## What is not proved

Trees with **seven or more** dots. The computer method cannot be stretched that far — the number of
arrangements grows faster than any machine — so the general claim needs a human argument, and nobody
has one yet.

We do know quite a lot about what such an argument has to look like. Three obstacles are named in the
paper (§10); the most promising unfinished route is a "one dot at a time" induction that has survived
49,402 exact tests without either failing or being proved.

## How to check any of this yourself

Each claim in the paper is tagged: *proved*, *counted* (a finite check, with its counts and its
script), or *re-checked here* (recomputed by `verify_paper_claims.py`). Every number marked with a tick
is reproduced by that one script. The heavy computer certificates live in `certificates/` and rebuild
from source in minutes; nothing they need sits in a temporary folder.

## Where the honest doubts are

- The paper's own older drafts had several wrong numbers; they are listed in [`check.md`](check.md)
  with what they should have been. The most embarrassing: one count was 41 values where the truth is
  40, and one bound quoted 0.9723 when the number that matters is 3/4.
- A subtle trap bit three separate attempts: a dot of the tree that carries no matrix **cannot** be
  deleted unless it has exactly two edges. Two of the six-dot shapes have such a dot (degree four and
  degree three), so those arrangements are genuine six-dot cases and cannot be waved away. The paper
  now says this three times, in three different places, because it kept being missed.
