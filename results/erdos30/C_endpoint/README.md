# One value past the table: h(587) = 28

The audit in [`../B_table_audit`](../B_table_audit/report.md) stops at `N = 586`, because the
ruler table A003022 ends at `a(28) = 585`. This settles the next value.

$$h(587) = 28,\qquad a(29)\ge 587,\qquad h(588)\in\{28,29\}.$$

**PROOF** — the endpoint lemma. *If `n ≥ 2` and `a(n) = L`, then `a(n+1) ≥ L+2`.*

Let `0 = x_0 < x_1 < ⋯ < x_n = M ≤ L+1` be the marks of an `(n+1)`-mark ruler, translated so its
least mark is 0. Deleting the largest mark leaves an `n`-mark ruler of diameter `x_{n−1} − x_0`,
which is at least `L`; so the last gap `M − x_{n−1} ≤ (L+1) − L = 1`. Deleting the smallest mark
the same way gives `x_n − x_1 ≥ L`, so the first gap `x_1 ≤ M − L ≤ 1`. Both outer gaps are
positive integers and both equal 1 — two different pairs of marks with the same difference, which
Sidon forbids. ∎

Applied at `n = 28`, `L = 585`: an 29-element Sidon set in `{1,…,587}` would be a 29-mark ruler of
diameter at most 586, which the lemma excludes. So `h(587) ≤ 28`.

**COMPUTATION** — the lower half is explicit: the OGR-28 ruler shifted by `+1`,

`{1,4,16,42,67,96,98,107,143,153,221,222,226,243,296,331,339,355,383,389,403,416,487,505,524,547,554,586}`

is 28 marks in `[1,586] ⊂ [1,587]` with 378 distinct positive differences and 406 distinct sums
`a+b`, `a ≤ b`.

**Conditional input, stated plainly.** `a(28) = 585` is the published OGR-28 optimality theorem
(distributed.net, 23 November 2022; OEIS A003022), not reproved here — the same premise under which
`h(N)` is known for every `N ≤ 586`. Everything above the premise is a two-line argument.

**Not done.** `a(29)` is not known: only `a(29) ≥ 587`. `h(588) ∈ {28,29}` because
`h(N+1) ≤ h(N) + 1`; the deciding question is whether a 29-mark ruler of diameter ≤ 587 exists.
The constraint runs in `results/` were all `UNKNOWN` at their time limits and contribute nothing to
either side — a timeout is not an unsatisfiability proof, and the report says so.

## Files

| file | what it is |
|---|---|
| `report.md` | the member's report: the lemma, the case reduction at `N = 588`, the search logs and their scope |
| `verify_h587.py`, `h587_certificate.json` | witness certificate, integer-only, regenerates the hash |
| `check_endpoint.py` | **my** check: witness from the definition, `a(28)` from a fresh b-file fetch, and the lemma's conclusion decided exhaustively for `n = 2..8` |
| `results/` | the frontier and growth runs (`UNKNOWN`, plus the small-solver benchmarks), kept because the report cites them |

```sh
cd results/erdos30 && bash fetch_data.sh        # if not already done
cd C_endpoint && python3 check_endpoint.py      # 13 checks, 0 failures
python3 verify_h587.py                          # the member's certificate, prints its sha256
```
