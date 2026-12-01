# Housekeeping, 1 December 2026

Corrections applied to this branch from the three full reads (light-ledger-lean, Drive workbench, Open Math ledger).
House style kept: wrong text struck in place with a dated note beside it; git history keeps every original.
Script: `housekeeping_patch_2026-12-01.py` (21 exact replacements, each asserted unique before applying).

| # | File | Fix |
|---|---|---|
| 1 | STATE_OF_WORK.md | "closed-form" optimum marked asymptotic (Δ ≈ 1.9948×10⁻²³); "boundary vectors exactly optimal" struck as unproved |
| 2 | STATE_OF_WORK.md | `m = 5, L = 1` certified `ab ≥ 0.8921` and the spectral-factor class struck: no file backs them |
| 3 | STATE_OF_WORK.md | "3/2 proved twice": second proof covers prime q only |
| 4 | erdos30/BOARD.md | swarm smx3gqycu marked finished; smx3lznub results pointed to; a+b = 2 qualified; boundary-vector claim struck |
| 5 | erdos30/BOARD.md, CORRECTION_3HALVES.md | stabiliser correction scoped: 3m is right for D in Z/v; the order-3/6 examples are projected supports in Z/d |
| 6 | FLOOR_NEXT_STEP.md | "exactly optimal" struck three times; family is beaten by the even-m family inside its own class |
| 7 | UPPER_BOUND_LITERATURE.md | Nutz 2026 and Mad26 rows added; "best c is 0.9435" updated; stale cert_400.json action marked done; a+b qualified |
| 8 | PROJECTION_TABLE.md | 25 weak cases = 21 with p_min ≥ 13 plus 4 with p_min = 7 |
| 9 | CORRECTION_3HALVES.md | added what 3/2 + ε does not give: no new bound on Γ or h(N) |
| 10 | swarm_smx3lznub/NOTES.md | "gamma near 1.47" pointer repaired, with the construction-side ratio beside it; 1.885868 qualified; n = 512 certificate added to the ordering |
| 11 | effective/README.md | reproduce line now uses the failing side 0.4480 |

## Not fixable by editing — open checks

- **The 2√2/3 smoothing floor.** Open Math grades ab ≥ 8/9 proved for every number of symmetric kernels; this branch proves it for m ≤ 4 only; the Drive calls it unproved. Needs a direct read of the Open Math proof (smwzjx2ve, E-BARRIER) before anyone cites it.
- **COT numbering.** GAP_CEILING.md and SINGER_GAP_LITERATURE.md cite "COT Corollary 1.4" for diam ≥ k² − 1.89k^{3/2}; UPPER_BOUND_LITERATURE.md §7 says Theorem 2.3. One read of the PDF settles it.

## Done elsewhere the same day

- Open Math branch (dicipler-pixel, handoff/erdos30, open_math_2): Part 32 bridge marked one-way; BOARD lane 11 closed; Part 85 superseded by 86; Parts 82/83 ruler count flagged.
- Drive workbench: live board v24 records that the nine skipped 15-mark draws were run by Open Math (4 of 9 above six; stop rule not fired).
