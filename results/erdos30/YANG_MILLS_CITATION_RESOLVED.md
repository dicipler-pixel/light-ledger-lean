# `gap_transfer_of_nonuniform_tail`: read, compiled, and it is trivial

**Status: resolved 30 Nov.** For three weeks the transfer-tests package's key citation was recorded as
"unverifiable in this environment". It is now verified — and the verification downgrades it.

## What was wrong with the blocker

The platform's GitHub connector is bound to `dicipler-pixel/light-ledger-lean` and cannot address another
repository. That is a connector scope limit, and it was correctly reported as such. But it was mistaken for a
*fact about the repository*: `dicipler-pixel/yang-mills-lean` is **public** (GitHub reports
`"private": false`, `"size": 1265` KB, default branch `main`, last push `2026-11-21`), so its content is
readable over the public web even though the connector cannot reach it. "Unverifiable here" was true of the
tool, not of the source.

## The declaration

`TailGapTransfer.lean`, line 55, in namespace `CrossTheorem`:

```lean
theorem gap_transfer_of_nonuniform_tail
    (base : ℝ) (tail eps : ι → ℝ) (δ scale : ℝ)
    (hbase : δ * scale ≤ base)
    (htail : ∀ i, tail i ≤ eps i * scale) :
    (δ - ∑ i, eps i) * scale ≤ base - ∑ i, tail i
```

**Compiled here**, Lean 4.35.0 with the VM's Mathlib, in dependency order
`CrossTheorem → MatrixResolvedBoundary → SchurCongruence → TailGapTransfer`: all four exit 0, and
`#print axioms` gives `[propext, Classical.choice, Quot.sound]` for every theorem in the file — no `sorryAx`,
no added axioms. The repository's own badge claims `1286` theorems and `sorry 0`, which is consistent with
what the chain I compiled shows.

## What it actually says, and what that implies for `6/79`

The proof is three lines: `Σ tail ≤ Σ eps · scale` by `Finset.sum_le_sum`, then `ring` and `linarith`. There
is no Sidon set, no capacity matrix, no pool and no ledger anywhere in the statement or the proof.

So the package's sentence "the `6/79` margin is an exact application of the finite theorem
`gap_transfer_of_nonuniform_tail`" is true in a narrow and misleading way. Substituting `scale = a_A`,
`δ = 1`, `base = a_A`, `tail = b_A`, `eps = 73/79` turns the lemma into exactly "from `b_A ≤ (73/79)a_A` and
`a_A > 0` conclude `a_A − b_A ≥ (6/79)a_A`". That is correct, and it is the arithmetic of a ratio and nothing
more: **the lemma cannot fail, and it certifies nothing about Sidon sets.** The load-bearing content of
`6/79` is the *verified inequality* `b ≤ (73/79)a` on the 886-row residual certificate — which this project
established by its own exact integer arithmetic (`TRANSFER_TESTS_AUDIT_2026-11-30.md`) and which does not
depend on this citation at all.

Consequences for the record:

* The obligation "the theorem instantiation is unverified, keep the arithmetic and the citation separate"
  is **discharged**. Both halves are now checked.
* The theorem is **not** load-bearing and cannot be: it is content-free bookkeeping. Nothing in the Erdős 30
  work should be described as "an application of a Yang–Mills theorem" without saying that.
* Nothing here changes any number: `6/79`, the 886 rows, `2,517`, `15,116` and the `73/79` ratio stand exactly
  as independently verified.

## Reproduce

```sh
curl -sL https://api.github.com/repos/dicipler-pixel/yang-mills-lean | grep '"private"'      # false
curl -sL https://api.github.com/repos/dicipler-pixel/yang-mills-lean/git/trees/main?recursive=1
curl -sL -o yml.tgz https://codeload.github.com/dicipler-pixel/yang-mills-lean/tar.gz/refs/heads/main
tar xzf yml.tgz && cd yang-mills-lean-main
export LEAN_PATH="$PWD/out:$LEAN_PATH"
for f in CrossTheorem MatrixResolvedBoundary SchurCongruence TailGapTransfer; do
  lean -o out/$f.olean $f.lean          # each exits 0; the last prints the axiom lists
done
```

*The compiled `.olean`s and the extracted tree are scratch, under `.scratch/yml/` — not committed. The
statements above are the record; the commands above are how to re-obtain them.*
