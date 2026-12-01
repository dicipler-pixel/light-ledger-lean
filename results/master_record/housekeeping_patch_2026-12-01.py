# SCRIPT: HOUSEKEEPING_PATCH_2026_12_01
# Applies the 1 Dec 2026 housekeeping corrections to light-ledger-lean branch handoff/erdos30.
# House style of this tree: wrong text is struck in place (~~...~~) with a dated correction beside it.
import sys, pathlib
R = pathlib.Path('/home/claude/light-ledger-lean/results')
TAG = '**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):**'
edits = []
def E(path, old, new):
    edits.append((R / path, old, new))

# 1. STATE_OF_WORK: closed form not exact; boundary vectors not proved optimal; 0.8921 unbacked; proved twice
E('STATE_OF_WORK.md',
  "* **The number is not a mystery.** The project's certificate is the `n = 512` member of an explicit family\n  whose optimum is closed-form:",
  "* **The number is not a mystery.** The project's certificate is the `n = 512` member of an explicit family\n  whose optimum is ~~closed-form~~ asymptotically closed-form (" + TAG + " `S*(n)` is not exact: at `n = 2` the true optimum is `95/2 + Δ`, `Δ ≈ 1.9948×10⁻²³`, so `a + b = 2` fails at order `10⁻²³`; the limit `2√2/3` and every constant survive — `erdos30/L1_analytic/FLOOR_STRUCTURE.md`):")
E('STATE_OF_WORK.md',
  "* **The certificate's boundary vectors are exactly optimal** for its kernels, so a refutation must change the\n  kernels or the weights, not tune `w`.",
  "* ~~**The certificate's boundary vectors are exactly optimal** for its kernels, so a refutation must change the\n  kernels or the weights, not tune `w`.~~ " + TAG + " exact optimality of `w` is **unproved** (the review reports unused positive entries whose removal lowers the energy by about `1.98×10⁻²⁵`; not verified here). The practical advice — tuning `w` gains nothing of size — stands.")
E('STATE_OF_WORK.md',
  "`m = 5, L = 1` (certified\n  `ab ≥ 0.8921`); `R = 1, m = 4`, all `L`; the fully-tight spectral-factor class.",
  "~~`m = 5, L = 1` (certified\n  `ab ≥ 0.8921`)~~; `R = 1, m = 4`, all `L`; ~~the fully-tight spectral-factor class~~. " + TAG + " no file in this tree backs `ab ≥ 0.8921` at `m = 5, L = 1` or a spectral-factor certificate; the only stored `m = 5, L = 1` numbers are *upper* bounds (`0.9036085`, m3; `0.919923`, m8). Treat both as unbacked until a certificate file is added.")
E('STATE_OF_WORK.md',
  "* **`M(q) ≥ (3/2 − O(1/k))·d*/k`, proved twice** by unrelated mechanisms:",
  "* **`M(q) ≥ (3/2 − O(1/k))·d*/k`, proved ~~twice~~ once for all prime powers and a second time for prime `q` only** (" + TAG + " the blocking-set route gives `3(p+1)/2` only for prime `p`; for non-prime `q`, Bruen and Blokhuis–Brouwer give ratio → 1) by unrelated mechanisms:")

# 2. BOARD: live swarm finished; closed form; boundary vectors; stabiliser scope
E('erdos30/BOARD.md',
  "## Live: swarm `smx3gqycu` on the floor's next step (started 30 Nov, results pending)",
  "## ~~Live~~ Finished: swarm `smx3gqycu` on the floor's next step (started 30 Nov; " + TAG + " closed 8/8 — two-branch law, `b > 0` theorem, `L` settled; record in `L1_analytic/SWARM_smx3gqycu.md`. Also closed since: swarm `smx3lznub` 6/6 — three diameter no-go theorems, `1.88606` (k ≥ 483) and `1.885868` (k ≥ 1000); record in `results/swarm_smx3lznub/NOTES.md`)")
E('erdos30/BOARD.md',
  "form: `a = (4n²−1)/(3n²)`, `S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so `a+b = 2` always and",
  "form: `a = (4n²−1)/(3n²)`, `S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so ~~`a+b = 2` always~~ `a + b = 2` up to order `10⁻²³` (" + TAG + " `S*` is asymptotic, not exact; `FLOOR_STRUCTURE.md`) and")
E('erdos30/BOARD.md',
  "* **The certificate's boundary vectors are exactly optimal** for its kernels, so no `w` improves it. A\n  refutation must change the kernels or the weights.",
  "* ~~**The certificate's boundary vectors are exactly optimal** for its kernels, so no `w` improves it.~~ " + TAG + " exact optimality is unproved; no `w` change gains anything of size. A\n  refutation must change the kernels or the weights.")
E('erdos30/BOARD.md',
  "treat the \"best of `4096` multipliers\" correction as **unverified in its size**.",
  "treat the \"best of `4096` multipliers\" correction as **unverified in its size**. " + TAG + " this correction mixes two objects. The stabiliser of the Singer set `D` in `Z/v` is `⟨p⟩` of order `3m` (verified on all 57 sets in `STATE.md` and all 70 in `structure/REPORT.md`; at `q = 4`, `2⁶ = 64 ≡ 1 mod 21`), so `φ(v)/(3m)` image counts **in `Z/v` stand**. The order-3 and order-6 examples concern the stabiliser of the *projected support* in `Z/d`; only counts of projected images need recomputing.")

# 3. FLOOR_NEXT_STEP
E('erdos30/L1_analytic/FLOOR_NEXT_STEP.md',
  "The certificate's boundary vectors are exactly optimal,\nso `w` is exhausted;",
  "~~The certificate's boundary vectors are exactly optimal,~~ (" + TAG + " exact optimality unproved; `S*` asymptotic, not exact — `FLOOR_STRUCTURE.md`)\nso `w` is exhausted in practice;")
E('erdos30/L1_analytic/FLOOR_NEXT_STEP.md',
  "* Do not search another box mixture. The certificate's family is exactly optimal and its limit is `2√2/3`;",
  "* Do not search another box mixture. The certificate's family is ~~exactly optimal~~ beaten inside its own class by the swarm `smx3gqycu` even-`m` family (" + TAG + " `L1_analytic/SWARM_smx3gqycu.md`), and its limit is `2√2/3`;")
E('erdos30/L1_analytic/FLOOR_NEXT_STEP.md',
  "* Do not re-optimise `w`. It is exactly optimal for the certificate's kernels.",
  "* Do not re-optimise `w`. ~~It is exactly optimal for the certificate's kernels.~~ Any gain is below `10⁻²⁴` (" + TAG + " exact optimality unproved).")

# 4. UPPER_BOUND_LITERATURE
E('erdos30/UPPER_BOUND_LITERATURE.md',
  "| `0.9428095` | **this project**, `L1_analytic/` | unpublished; exact replay | a *supplied* certificate, replayed here; see §4 |",
  "| `0.9428095` | **this project**, `L1_analytic/` | unpublished; exact replay | a *supplied* certificate, replayed here; see §4 |\n| `0.942809048611`* | **Nutz 2026** (27 Nov), optimisation-constants table entry 5a, `n = 4096` member of the same family | starred = minimal verification | " + TAG + " row added; best listed value |\n| `0.943260253` | **[Mad26]**, optimisation-constants table, `m = 32, L = 4` grid | table entry | " + TAG + " row added; beats this project's self-built `0.9432684` on the same grid |")
E('erdos30/UPPER_BOUND_LITERATURE.md',
  "`S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so `a + b = 2` and",
  "`S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so ~~`a + b = 2`~~ `a + b = 2` up to order `10⁻²³` (" + TAG + " asymptotic, not exact) and")
E('erdos30/UPPER_BOUND_LITERATURE.md',
  "The best `c` is `0.9435` where the prize needs `0`;",
  "The best `c` is ~~`0.9435`~~ `0.942809048611` (Nutz 2026, starred; " + TAG + ") where the prize needs `0`;")
E('erdos30/UPPER_BOUND_LITERATURE.md',
  "**Action for the next session: copy `cert_400.json` and `verify_cert.py` into\n`results/erdos30/L1_analytic/` and re-run there.**",
  "~~**Action for the next session: copy `cert_400.json` and `verify_cert.py` into\n`results/erdos30/L1_analytic/` and re-run there.**~~ " + TAG + " done: `L1_analytic/cot_wt/cert_400.json` with `verify_cert.py` and `check_wt_independent.py`.")

# 5. PROJECTION_TABLE line 105
E('erdos30/L2_instrument/lambda/PROJECTION_TABLE.md',
  "* **25 weak** (composite `v` with `p_min >= 13`), i.e. `M/(q ln q) < 0.25`;",
  "* **25 weak** (composite `v` ~~with `p_min >= 13`~~ — " + TAG + " 21 with `p_min >= 13` and 4 with `p_min = 7`, namely `q = 11, 23, 32, 53`), i.e. `M/(q ln q) < 0.25`;")

# 6. CORRECTION_3HALVES item 4 scope + consequence of 3/2 + eps
E('erdos30/L2_instrument/lambda/CORRECTION_3HALVES.md',
  "So the\n   `n_eff = φ(d*)/|Stab|` predictor's *basis* was wrong even where its fit was good.",
  "So the\n   `n_eff = φ(d*)/|Stab|` predictor's *basis* was wrong even where its fit was good. " + TAG + " this applies to the stabiliser of the *projected support* in `Z/d` only. The stabiliser of `D` itself in `Z/v` is `⟨p⟩` of order `3m` (verified, `STATE.md`, `structure/REPORT.md`), so image counts `φ(v)/(3m)` in `Z/v` stand.\n\n   " + TAG + " **what 3/2 + ε does and does not give.** With `d = v/3` it yields a projected gap of about `(1/2 + δ/3)·q`, below the trivial bound `⌈v/k⌉ ≈ q` and below Banakh's `q + √q − 1`. It improves a relaxation (the 3/2 barrier was a barrier of one method); it gives no new bound on the Singer gap `Γ` or on `h(N)`.")

# 7. swarm_smx3lznub NOTES: 1.47 pointer; best-of-session qualifier
E('swarm_smx3lznub/NOTES.md',
  "The exact-data target is `gamma` near `1.47`\n(see `results/erdos30/L1_analytic/SWARM_smx3gqycu.md`, two-branch law).",
  "The exact-data target is `gamma` near `1.47`\n~~(see `results/erdos30/L1_analytic/SWARM_smx3gqycu.md`, two-branch law)~~ (" + TAG + " that file contains no 1.47; its law concerns `inf ab(m) → 8/9`, a diameter constant ≥ `1.8856`. The `1.47` is the empirical value `2 × (h(N) − √N)/N^{1/4}` at the exact optima `k ≤ 28` (ratio `0.64–0.86`). Along the best constructions the same ratio falls: `0.74` at `k = 89`, `0.54` at `293`, `0.37` at `2,046`, `0.23` at `3,999` — constructions are lower bounds, so this neither proves nor refutes).")
E('swarm_smx3lznub/NOTES.md',
  "**m1 — the largest improvement of the session: gamma = 1.885868 for k >= 1000, from a NEW certificate.**",
  "**m1 — the largest improvement of the session ~~:~~ among certificates with an explicit diameter threshold: gamma = 1.885868 for k >= 1000, from a NEW certificate.** (" + TAG + " the replayed `n = 512` certificate is `2 × 0.9428094912 = 1.8856190` in diameter form, better than `1.885868` but with no stated diameter threshold.)")
E('swarm_smx3lznub/NOTES.md',
  "    1.8856180972  starred frontier equivalent\n",
  "    1.8856180972  starred frontier equivalent\n    1.8856190     this tree's replayed n = 512 certificate, doubled (no explicit k threshold) [added 1 Dec]\n")

# 8. effective README: reproduce line
E('erdos30/L1_analytic/effective/README.md',
  "python3 check_bernstein_independent.py 35 4482 9428 4486 # fails, as it must",
  "python3 check_bernstein_independent.py 35 4480 9428 4486 # fails, as it must  (corrected 1 Dec 2026: 4482 passes; the true crossing is C* = 0.4481963)")

bad = 0
for p, old, new in edits:
    t = p.read_text()
    n = t.count(old)
    if n != 1:
        print('MISS', n, p.relative_to(R), repr(old[:70])); bad += 1; continue
    p.write_text(t.replace(old, new))
print('applied', len(edits) - bad, 'of', len(edits))
sys.exit(1 if bad else 0)
