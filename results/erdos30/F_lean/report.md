# Erdős problem 30: exact finite certificates and a deletion lemma

## Outcome

I did **not** work on the open asymptotic conjecture. I built a Lean certificate development (`SidonCert.lean`) and used it for two finite results:

1. An independent, complete powerset computation gives
   \[
   (h(0),\ldots,h(18))=(0,1,2,2,3,3,3,4,4,4,4,4,5,5,5,5,5,5,6).
   \]
   These are independent rederivations of already-known small values, not an extension of the published table. Values through `N = 9` are checked by Lean kernel reduction; values `10 <= N <= 18` use `native_decide`, with the trust distinction documented below. Every value has both the attainment and no-larger-set halves from the same formally specified `h`.
2. `Plateau.lean` proves, without `native_decide` or `sorry`, the general deletion theorem
   \[
   1\le N,\quad 2\le k,\quad h(N)=k-1,\quad h(N+1)=k
   \quad\Longrightarrow\quad h(N+2)=k.
   \]
   Consequently, the conditional theorem `h587_of_tabulated` proves
   \[
   h(585)=27\ \text{and}\ h(586)=28\quad\Longrightarrow\quad h(587)=28.
   \]
   Those two hypotheses are the translation of the **tabulated** order-27/order-28 optimal Golomb-ruler lengths 553 and 585 ([OEIS A003022](https://oeis.org/A003022), whose entry attributes their proofs to OGR-27/OGR-28). I did not independently re-prove those published optima. Thus my standalone new contribution at 587 is the formally checked conditional implication, not a new unconditional search certificate.

All computations use integers and exact finite-set cardinality. No float enters any definition or comparison.

## Formal definition and completeness argument

`SidonCert.lean` uses finite sets of integers and defines `SumSidon A` by: for all `a,b,c,d in A`, `a+b=c+d` implies `(a,b)=(c,d)` or `(a,b)=(d,c)`. The executable predicate is

```lean
DiffSidon A :=
  (A.offDiag.image (fun p => p.1 - p.2)).card = A.offDiag.card
```

By `Finset.card_image_iff`, this says exactly that subtraction is injective on ordered off-diagonal pairs. The compiled theorem `diffSidon_iff_sumSidon` proves equivalence with the equal-sums definition. In one direction, `a+b=c+d` gives `a-c=d-b`, and off-diagonal injectivity identifies the pairs. Conversely, `p.1-p.2=q.1-q.2` gives `p.1+q.2=q.1+p.2`; the equal-sums rule either identifies the pairs or contradicts membership off the diagonal.

For natural `N`, the search space and value are literally

```lean
candidates N   := (Finset.Icc (1 : ℤ) (N : ℤ)).powerset
certificates N := (candidates N).filter (fun A => DiffSidon A)
h N            := (certificates N).sup Finset.card
```

There is **no pruning to justify**. `mem_candidates` is just powerset completeness: every subset of `{1,...,N}` is listed. `card_candidates` proves the list has exactly `2^N` entries. `card_le_h` uses `Finset.le_sup`, so every listed Sidon set has cardinality at most `h N`. Since the empty set is present, `Finset.exists_mem_eq_sup` gives an attaining set. The packaged theorem `h_spec N` states both:

* there is an admitted Sidon set of cardinality `h N`;
* every admitted Sidon set has cardinality at most `h N`.

Therefore each computed equality `h N = k` included in the files has both halves required for an exact finite maximum. `h_monotone` is also proved.

## Exact values and explicit representatives

The machine-readable table is `results/h_0_18.csv`. Its representatives are:

| minimum N | representative Sidon set | size | covers this table's interval |
|---:|---|---:|---|
| 1 | `{1}` | 1 | `N = 1` |
| 2 | `{1,2}` | 2 | `2 <= N <= 3` |
| 4 | `{1,2,4}` | 3 | `4 <= N <= 6` |
| 7 | `{1,2,5,7}` | 4 | `7 <= N <= 11` |
| 12 | `{1,2,5,10,12}` | 5 | `12 <= N <= 17` |
| 18 | `{1,2,5,11,13,18}` | 6 | `N = 18` |

`KernelValues.lean` kernel-checks each representative's bounds, difference uniqueness, and cardinality at its minimum `N`. Retaining the same set proves the lower bound at later `N`. The exhaustive `h` equality supplies the upper bound. In particular, the largest independently recomputed endpoint here is `N = 18`, with witness `{1,2,5,11,13,18}` and exhaustive exclusion of a seven-element set.

### Kernel versus native evaluation

* `h0_kernel` through `h9_kernel`: `by decide`, hence the numerical propositions are reduced by Lean's kernel.
* `h10_native` through `h18_native`: `by native_decide`, hence they use the native-evaluation axiom generated for the theorem. The log explicitly prints, for example, `h18_native._native.native_decide.ax_1_1`.
* The general definitions, equivalence, completeness, attainment, monotonicity, translation, and deletion proofs do not use native evaluation. `#print axioms h9_kernel` and `#print axioms h_eq_after_jump` list only `propext`, `Classical.choice`, and `Quot.sound`.

This distinction is intentional: the native numbers are exact executable computations, but are not mislabeled as kernel-only proofs.

## The deletion argument checked in `Plateau.lean`

Fix `N >= 1`, `k >= 2`, `h(N)=k-1`, and `h(N+1)=k`. Monotonicity gives `h(N+2) >= k`. For the reverse inequality, suppose a `(k+1)`-element Sidon set lies in `[1,N+2]`. Subset selection and the translation lemmas reduce to a normalized set `B` with minimum 1.

1. If `N+2` is absent, then `B` lies in `[1,N+1]`, contradicting `h(N+1)=k`.
2. If 2 is absent, delete 1 and translate the other `k` marks by `-2`. They lie in `[1,N]`, contradicting `h(N)=k-1`. Hence 2 is present.
3. If `N+1` is absent, delete `N+2`. The remaining `k` marks lie in `[1,N]`, giving the same contradiction. Hence `N+1` is present.
4. The ordered pairs `(2,1)` and `(N+2,N+1)` are off-diagonal, distinct because `N >= 1`, and both have difference 1. This contradicts `DiffSidon B`.

The file formally proves translation preserves cardinality and Sidonity, and proves every nonempty bounded set has such a normalized translate. The endpoint arithmetic and erased-set cardinalities are part of the Lean proof, not an informal addendum. No uniqueness of optimal rulers is assumed.

## Reproduction and measurements

From this directory, with the supplied Lean 4.35.0/Mathlib environment:

```bash
chmod +x verify.sh
./verify.sh
# Optional display/timing run:
export LEAN_PATH="$PWD:$LEAN_PATH"
/usr/bin/time -f 'elapsed=%e maxrss=%MKB' lean Bench.lean
# Independent CSV/witness consistency check:
python3 check_results.py
```

The Python check passed all 19 value comparisons and all witness checks; its output is `results/check-results.log`. It does not replace the formal maximality argument. `results/SHA256SUMS` records the submitted files and logs.

`verify.sh` compiles the core, kernel values, native values, and deletion theorem, writing logs under `results/`. The successful recorded runs were:

* kernel values and all explicit witnesses: 27.48 s, peak process RSS about 8.04 GB (`results/kernel-values.log`);
* native equalities for `N = 10..18`: 116.64 s, peak RSS about 6.39 GB (`results/native-values.log`);
* deletion development: 5.69 s, peak RSS about 6.41 GB (`results/plateau.log`);
* separate display computation of the complete sequence through 18: 119.92 s, peak RSS about 6.37 GB (`results/bench-0-18.log`).

The RSS figures are for the whole Lean process, including importing Mathlib, not an isolated algorithm-memory measurement. The unpruned search still materializes `2^N` candidates, so these timings are evidence of exponential cost, not of a scalable table-extension method.

## Not established

* No published value was contradicted; the values through 18 agree with the known small table, but I do not rely on that agreement for correctness.
* I did not establish any `h(N)` by search beyond `N = 18`, and did not run an exhaustive search at 19 or above.
* The order-27 and order-28 optima used in the displayed 587 implication remain external tabulated OEIS A003022/OGR-28 facts. I did not reproduce their distributed exhaustive searches.
* I did not prove `h(588)`, find a 29-mark ruler, prove uniqueness of any ruler, improve Erdős–Turán/Balogh–Füredi–Roy/Carter–Hunter–O'Bryant bounds, or establish any asymptotic error term.
* This development says nothing by itself about the truth of `h(N) = sqrt(N) + O_eps(N^eps)`.
