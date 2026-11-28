# The Lean side: a plateau theorem, and `h` by complete enumeration

Two formal results, in `SidonCert.lean` and `Plateau.lean`.

**PROOF, kernel-checked.** For `N ≥ 1`, `k ≥ 2`:

```lean
theorem h_eq_after_jump {N k : ℕ} (hN : 1 ≤ N) (hk : 2 ≤ k)
    (hprev : h N = k - 1) (hcur : h (N + 1) = k) : h (N + 2) = k
```

*A value never stands alone.* Suppose a `(k+1)`-element Sidon set sits in `[1,N+2]`; translate it
so its least element is 1. If `N+2` is absent it is a `(k+1)`-set in `[1,N+1]`, contradicting
`h(N+1) = k`. If `2` is absent, dropping `1` leaves `k` marks in `[3,N+2]`, which shift to `[1,N]`
and contradict `h(N) = k−1`. So `2` is present; symmetrically `N+1` is present. Then `(2,1)` and
`(N+2,N+1)` are two different pairs with difference 1, which Sidon forbids.

The case that matters, in the same file: `h587_of_tabulated (h 585 = 27) (h 586 = 28) : h 587 = 28`
— the same conclusion [`../C_endpoint`](../C_endpoint/README.md) reaches from the ruler side, by a
different argument. `#print axioms` on both: `[propext, Classical.choice, Quot.sound]`.

**COMPUTATION, formal.** `h` is defined as the supremum of `|A|` over *all* Sidon subsets of
`{1,…,N}` (`candidates N = (Finset.Icc 1 N).powerset`, no pruning), and `h_spec` proves both halves —
attainment and maximality — for every `N`. `h(0..9)` are `decide` (kernel), `h(10..18)` are
`native_decide`, which carries Lean's native-evaluation axiom; the report states that difference and
the axiom shows up in `#print axioms h18_native` exactly as declared. The values rederive a known
table; nothing here is new mathematics.

## Measured here, from source

| file | time | axioms |
|---|---|---|
| `SidonCert.lean` | 4.4 s | — (definitions and the two-spec theorems) |
| `Plateau.lean` | 4.5 s | `[propext, Classical.choice, Quot.sound]`; the `.olean` rebuilt here is **byte-identical** to the member's |
| `KernelValues.lean` | 22.7 s | `h9_kernel` on the three standard axioms, no `sorryAx` |
| `ExactValues.lean` | 90 s | `h18_native` adds `h18_native._native.native_decide.ax_1_1`, as declared |

```sh
./build.sh          # the four files in dependency order, then check_results.py (2 checks, 0 failures)
./verify.sh         # the member's own sequence, kept because report.md names it
```

`lean -o` rather than `lake`: the project cannot use `lake build` in this VM (Mathlib at
`/opt/mathlib` is root-owned), so `LEAN_PATH` plus one file at a time is the supported route.
`.olean` files are gitignored and rebuilt by `build.sh`.
