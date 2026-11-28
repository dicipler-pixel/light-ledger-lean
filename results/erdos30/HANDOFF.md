> **Reachability.** The whole tree is now on GitHub: branch `handoff/erdos30` of
> `dicipler-pixel/light-ledger-lean`, at commit `4ec6969`. That branch is a snapshot for transfer into the
> workbench or anywhere else; it changes nothing on `main` upstream and can be deleted at any time.

# Handoff: what to recover and replay from `results/erdos30`

This is the whole of the Erdős 30 work that was done outside the team workbench, with one entry
point per directory. Nothing here needs the workbench; nothing here needs a network except the
published inputs, which each directory fetches itself.

```sh
cd results/erdos30 && bash handoff.sh      # verifies every entry point, then writes handoff/erdos30.tar.gz
```

## The five things worth having

| # | directory | what it establishes | grade | entry point | time |
|---|---|---|---|---|---|
| A | `A_upper_bounds/` | `h(N) ≤ ⌊√N⌋ + c` with sharp `c = 1,2,3` on `N ≤ 6,21,62` and sharp `c = 4` on `196…218`; 54 exact `h(N)` to `h(218)=18` | PROOF (the Erdős–Turán count, all constants) + COMPUTATION | `python3 verify_certificates.py` | 0.1 s |
| B | `B_table_audit/` | the table `1 ≤ N ≤ 586` audited: `max(h−√N) = 26−√493` at `N=493`; `h−⌊√N⌋ ≤ 4`, first at 217 | COMPUTATION, conditional on published `G(k)` | `bash fetch_data.sh && python3 audit.py` | 2 s |
| C | `C_endpoint/` | **`h(587) = 28`**, one value past the table, by the endpoint lemma | PROOF + COMPUTATION, conditional on `G(28) = 585` | `python3 check_endpoint.py` | 1 s |
| F | `F_lean/` | `h N = k−1 ∧ h(N+1) = k ⟹ h(N+2) = k`, kernel-checked; same value at 587; `h(0..18)` by complete powerset | PROOF (Lean 4.35.0) | `./build.sh` | 2 min |
| G | `G_excess/` | certified records of `h(N)−⌊√N⌋` for `0…17`; `h(4,118,064) ≥ 2046`, so `17 ≤ h−⌊√N⌋ ≤ 46` there | COMPUTATION, lower bounds only | `bash fetch_data.sh && python3 check_excess.py` | 20 s |

Supporting, not load-bearing: `D_constructions/` (Singer, Bose–Chowla and Ruzsa families, exactly
affine-minimised; the `q=27` Singer set is a 28-mark ruler of length 585) and `E_modular/` (exact
cyclic maxima `m(v)`, `v ≤ 100`).

Every number quoted above is re-derived by a script in this tree that shares no code with the one
that produced it. `README.md` has the full statement, including what is *not* established.

## The one open question

`a(29)` is unknown, so `h(588) ∈ {28, 29}`. It reduces to a single finite statement:

> **(**)** No 28-mark Golomb ruler of length 585 has an end gap of 1.

If (**) holds then `h(588) = 28`. The reduction: a 29-mark ruler of length 587 has both end gaps
`≤ 2` (delete each end and use `G(28)=585`), the two cannot both be 1, and if both were 2 the pairs
`(0,2)` and `(585,587)` would share a difference — so one end gap is 1, and its 28 marks at that end
are an optimal 28-mark ruler with an end gap of 1. Search code for (**) is being written; as of this
handoff it is not settled, and a timed-out search is not a result.

## Replay, exactly

```sh
cd results/erdos30/A_upper_bounds && python3 verify_certificates.py && sha256sum -c SHA256SUMS
cd ../B_table_audit && bash fetch_data.sh && python3 audit.py
cd .. && bash fetch_data.sh && python3 check_independent.py        # 94 assertions over A and B
cd C_endpoint && python3 check_endpoint.py                         # 13 assertions
cd F_lean && ./build.sh                                            # 4 Lean files, axioms printed
cd ../G_excess && bash fetch_data.sh && python3 check_excess.py    # 10 assertions
cd ../D_constructions && python3 -B verify_certificates.py constructions256.json
cd ../E_modular && python3 verify.py modular_1_100.csv --powerset-max 16 --decision-max 47
```

`OEIS b-files and the Rokicki–Dogon ruler archives are fetched, never vendored (OEIS content is
CC BY-SA 4.0; this repository is MIT / CC BY 4.0). `fetch_data.sh` in each directory does it.

## Provenance of the ideas, so the record is right

- The finite Erdős–Turán count in A is classical (Erdős–Turán 1941); A writes it with its constants
  and turns it into integer certificates. It is not new mathematics.
- The endpoint lemma in C and the plateau theorem in F were found independently by two members of
  the same run; F's is the formal one.
- Everything in G rests on published ruler tables, cited in-place; the scan and the verification of
  every witness are ours.
