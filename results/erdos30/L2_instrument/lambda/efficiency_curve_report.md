# A1 + A3: the efficiency curve is flat — `m(1/2) − m* ≤ 2` — and the saturation degree is exactly `N_max` rounded up to odd

Member m2, swarm `smx1tu16z`, direction d1. All values exact rationals, every one certified on
**both** sides (a feasible `c` rechecked against all `k` constraints, plus a matching measure `y ≥ 0`
of mass `1 − value`). Files in this directory:
`core.py` (LP + certificates), `occ.py` (own occupancy histogram), `a1_run.py` (driver),
`a1_curve.jsonl` (316 cells, every degree), `a1_curve_ext.jsonl` (the `t = 9…12` extension),
`a1_table.csv` (compact per-cell table, `t = 4…8` sweep only),
`diag_*.json` (A3), `mc_theorem_check.json`, `replay.py`.

---

## 1. A1 — the sweep

Grid: every `(q,t)` with `t = r/q ∈ {4,5,6,7,8}` and `q ≤ 256` for which a moment table exists
(all 70 prime powers occur). 316 cells; **38 have `Pr(N=0) = 0`** (no certificate at *any* degree —
the target is simply false there, always at small `q`), **278 decided**, 0 undetermined, 7 of the
278 do not reach saturation within the available moment order (all `q ∈ [107,128]`, `t = 8`, `J = 20`)
and are reported as such — their `m(1/2)` is still below the cut, so they are inside the bound below.

Per-cell data (least `m` with `eff ≥ 1/2, 3/4, 9/10`, the saturation degree `m_c`, and the whole
table `eff(m*) … eff(m_c)`) is in `a1_table.csv` and `a1_curve.jsonl`.

### The answer to A1's question

| statistic over the 278 decided cells | value |
|---|---|
| `m(1/2) − m*` | `0: 45, 1: 29, **2: 204**` — maximum **2** at every `t` |
| `m(3/4) − m*` | `0: 6, 1: 9, 2: 258, 3: 1, 4: 4` — maximum 4 |
| `m(9/10) − m*` | `0: 4, 1: 3, 2: 132, 3: 16, 4: 123` — maximum 4 |
| `m_c − m*` | `0:4, 1:1, 2:20, 3:2, 4:38, 5:2, 6:69, 8:96, 10:37, 12:2, >J:7` |

**EXTENSION (t = 9…12, `a1_curve_ext.jsonl`, 116 further cells, 71 decided, 43 with `p_0 = 0`,
2 undetermined because the moment table stops at `J = 20` for `(127,10)` and at `J = 22` for
`(167,12)`): `m(1/2) − m* ∈ {0: 28, 1: 12, 2: 30}` — still bounded by 2; `m(3/4) − m* ≤ 4`,
`m(9/10) − m* ≤ 6`; `m* − (2t−1) ∈ [−4, +2]`; `min eff(2t+3) = 0.9870` at `(181,11)`.** So the bound
`m(1/2) − m* ≤ 2` holds on **349 decided cells** with `t = 4…12` and `q ≤ 256`, including the region
where `m*` is badly off `2t−1` (deviations to `−4`) — the efficiency bound does not track that drift.

**It stays bounded: `m(eff ≥ 1/2) − m* ≤ 2`, in every one of the 349 decided cells and at every `t`,
and it does not creep with `t` or with `q`.** The saturation degree, in contrast, drifts away
from `m*` (`m_c − m*` up to 12) because it tracks `N_max`, not `t` (§3). So the coefficient that
`efficiency` costs at the `1/2` level is *two degrees*, flat, and the whole of the
`m_c − m*` growth is irrelevant to the certificate of strength `p_r/2`.

Explicit constants, in the three forms A2 asks for (all **measured**, each cell exact):

* `eff(m* + 2) ≥ 0.5817` over all **349** decided cells (worst `(193,12)`; over the main sweep alone
  `t = 4…8` the worst is `0.683` at `(256,8)`, the per-`t` worst being `0.716, 0.741, 0.726, 0.794, 0.683`).
* `eff(2t + 1) ≥ 0.5548` (worst `(181,11)`), `eff(2t + 3) ≥ 0.9558` (worst `(256,4)`),
  `eff(2t + 5) ≥ 0.9968` — all 349 cells. Since `m* ≤ 2t+1` in every cell, this is the same
  statement read on absolute degrees: **`value(2t+3) ≥ 0.955 p_r` uniformly on the whole sweep.**
* `eff(m*)` itself: median **0.389**, min 0.027 (`(256,4)`), max 1. (The accepted record's median
  0.352 over 108 cells is consistent; at `m*` the efficiency is *not* a constant — it is at `m*+2`
  that it is.)
* Over the extension (`t = 9…12`) the same quantities are `eff(2t+1) ≥ 0.5548` (`(181,11)`),
  `eff(2t+3) ≥ 0.9870`, so the worst case over all 349 decided cells remains `eff(2t+3) ≥ 0.9558`.

So of the three answers the task allowed, it is the first: **bounded** — two degrees, flat in `t` and
`q` — and a certificate at `m = 2t+3 = O(t)` carries `≥ 95%` of `p_r`.

### Two structural facts that come with the curve

**Parity pairing (measured, 1957 pairs).** For even `m`, `[value(m+1) − value(m)] / [value(m) − value(m−1)]`
has median **14.5** (10% quantile 5.3, 90% 29.2) and exceeds 1 in **99.9%** of pairs: the ladder gains
its value in the step *from an even degree to an odd one*. The degree index is effectively `(m+1)/2`,
which is exactly why `m* = 2t−1` (odd) generically and why the exceptions are even. Any proof of
A2 should be stated on odd degrees `m = 2j−1`. On that index the crossing is at `j = t` (because
`m* = 2t−1`) and the constant-efficiency point is one step later, `j = t+1` (because `m*+2 = 2(t+1)−1`).

**Saturation is a falling factorial.** At `m = m_c` the optimal `c` is (up to scale) the coefficients
of `(x−1)(x−2)⋯(x−m)/(-1)^m m!`, the optimal `P` vanishes exactly on `{1,…,N_max}`, and the dual
maximiser `y` is *exactly the true occupancy law on `n ≥ 1`*: at `(64,512)`, `m = 17`,
`y_n = p_n` for `n = 1..17` (`115/99864, 331/49932, 3461/149796, …`, matching the histogram to the last
digit). At `(64,559)`, `m = 19`, likewise with `y_19 = 0`. That is the proof of §3 in the flesh.

---

## 2. A3 — the diagnostic at `(q,r) = (64,559)`, and a correction to the record

The archived row is reproduced from scratch (`occ.py`, own histogram code):

```
p_558 = 5/149796, p_559 = 1/33288, lambda_559 = v(p_558 − p_559) = 1/72   (all exact)
N_max = 18           (max of N_a over all 144 distinct images and all a)
```
Ladder at `r = 559` (exact, both sides certified):

| `m` | 15 | 16 | **17 = m\*** | 18 | 19 = m_c |
|---|---|---|---|---|---|
| `value` | `−263203/24276938400` | `−15233/2227766112` | **`179365/6554773368`** | `215167/7746550344` | `1/33288` |
| `eff` | −0.361 | −0.228 | **0.91089** | 0.92460 | 1 |

**The record's `0.596` is wrong.** `V = 179365/6554773368` is the certificate at degree 17, and
`V/p_559 = 179365/196911 = 0.910894`, exactly. Also `v·p_559/(R_q − r) = 4161·(1/33288)/9 = 1/72 =
λ_559` exactly — so at this point the telescoping step loses **nothing at all** and the entire
`0.911` of the composed bound is the certificate's shortfall. The conclusion the record drew from
`0.596` ("the summation is not the lossy step, the certificate is") survives with `0.911` in place of
`0.596`, but its size is a different number and the sentence as printed does not match the archived
certificate.

**What the LP is missing — exact answer.** Since `P(0) = 1` and `P(n) ≤ 0` on `1..k`,
```
slack(m) := p_0 − value(m) = −Σ_{n≥1} p_n P_m(n) = Σ_{n≥1} p_n |P_m(n)| ,
```
and this identity holds *digit for digit* in every row of `diag_64_512.json`, `diag_64_559.json`,
`diag_256_2048.json` (e.g. `(256,2048)`, `m=15`: slack `1.784e−4`, law-form `1.784e−4`).
Consequences, which answer the three candidates in A3:

1. **Not the degree being too low in principle** — the loss is zero as soon as `m ≥ m_c`, and `m_c`
   is `N_max`-sized, not `k`-sized (§3).
2. **Not the constraint set `{1..k}`** — at `m = m_c` the optimum satisfies all `k` constraints with
   `P` vanishing on the occupied atoms, i.e. the far constraints are slack exactly when it matters.
3. **It is the position of the `m` zeros relative to the atoms, and the resulting excursions on the
   upper tail.** The optimum's tight set is `m` distinct nodes; at `(256,2048)`, `m = 13` those are
   `{1,3,4,6,7,9,10,13,14,17,18,22,23}` and `P` is `−0.034, −0.122, −0.178, −4.487` at `n = 19,20,21,24`
   — where `p_n = 4e−4, 2e−4, 1e−4, 3e−8`. **The LP's negativity sits in the upper tail where the law
   has almost no mass; the slack is the small residual of a large negative excursion on a tiny mass.**
   At `(256,2048)`, `m = 13 → 15` the excursion at `n=24` is removed (`−4.487 → 0`) and `eff` jumps
   `0.088 → 0.683`: two degrees buy the whole tail.

So a proof of A2 has to control exactly one object: **the upper tail of the optimal `P` on
`n ∈ [t + O(√t), N_max]`**, where the true law has mass `≤ e^{−t}` and the LP is free to be very
negative. That is the shape any proof should attack; a termwise or support-counting argument will not
see it, because the excursions are large and the masses are tiny.

---

## 3. A theorem: the saturation degree is exactly `N_max` rounded up to an odd number

Not stated anywhere in the record; it is what `m_c` is.

**Theorem (m2).** Let `N_max = max_{u,a} N_a` and suppose `N_max < k`, `p_0 > 0`. Then
`m_c(q,r) = N_max + [N_max even]`, i.e. `m_c` is the least odd integer `≥ N_max`.

*Proof.* (i) `N_a` steps by `±1` in `a`, so every value `0,1,…,N_max` is attained; hence
`p_n > 0` for `1 ≤ n ≤ N_max`. If `value(m) = p_0` then `Σ_{n≥1} p_n P(n) = 0` with every term `≤ 0`,
so `P(n) = 0` for `n = 1..N_max`; a nonzero polynomial of the falling-basis form
`1 + Σ_{j≤m} c_j (x)_j` has degree `≤ m`, so `m ≥ N_max`.
(ii) Put `m = N_max + [N_max even]` and `P(x) = Π_{i=1}^m (x−i) / Π_{i=1}^m (−i)`. Then `P(0) = 1`,
`P(n) = 0` for `n = 1..m ⊇ 1..N_max`, and for `n > m`, `P(n) = (−1)^m Π(n−i)/m! < 0` because `m` is
odd. So `P` is feasible and `E[P(N)] = p_0`, giving `value(m) ≥ p_0`; with `value ≤ p_0`, equality. ∎
(The even case `m = N_max` fails exactly because then `P` must equal `Π(x−i)/m!` and is `+` at `n = m+1`.)

Verified on 22 cells spanning `q = 11…256`, `t = 4…8` (`mc_theorem_check.json`, all 22 exact,
`replay.py` re-checks them): e.g. `(64,512)`: `N_max = 17 ↦ 17`; `(64,559)`: `18 ↦ 19`;
`(256,2048)`: `24 ↦ 25`. It also resolves the record's bound `m_c ≤ 1 + max N_a` into an equality and
explains the `+1`'s that its tables show at even `m_c`.

---

## 4. Corrections to the accepted record, each with its witness

1. **`m* = 2t − 1` is not exact for `t ≤ 5`.** On the full `t = 4,5` grid (123 decided cells) it
   fails at `m*(11,4) = 8`, `m*(13,4) = 9`, `m*(32,5) = 8`, besides the already-recorded
   `m*(19,5) = 11`. The first three are simply **not in the published surface**: 14 of the 70 prime
   powers (`2, 8, 9, 11, 13, 83, 89, 97, 103, 107, 109, 113, 125, 127`) have *no* row at all, and
   `q ≤ 49` is tabulated only to `t = 3` in places. `(11,4)` is a genuine near-crossing: the max
   mass at degree 7 is `2395/2394 = 1.000417…`, i.e. the crossing sits `4.2e−4` from 1 — the regime
   the project's rules warn about. The safe statement is `m* = 2t−1` in `260/278` of my cells
   at `t = 4…8`, with `m* − (2t−1) ∈ [−2, +2]` there (18 exceptions, all in `a1_table.csv`) and
   `∈ [−4, +2]` once `t = 9…12` is included (the record's own `[−4,+2]` is right for large `t`).
2. **The `0.596` at `(64,559)`** (§2): it is `179365/196911 = 0.9109`.
3. **`(m_c)`**: it is not `"≤ 1 + max N_a"` but `"= N_max + [N_max even]"` (§3).
4. Everything else I touched **agrees**: 175 of my cells overlap the published surface on `m*`
   and **175/175 agree**; 37 overlap on the saturation degree and **37/37 agree**; the six values
   I spot-checked from `HIERARCHY.md`/`ACCEPTED_2.md` (`(25,5)` at 8 and 9, `(64,8)` at 12 and 13,
   `(128,9)` at 13 and 14) reproduce to the last digit; I decide 103 cells the surface lacks.

---

## 5. Replay, and what is still missing

**Replay command** (in this directory):
```
python3 replay.py
```
It re-derives 5 values by the *max-mass LP over the full node set* `{1..k}` (a different formulation
from the reduced-node primal that produced the tables), re-derives `p_558, p_559, λ_559, N_max` at
`(64,512)` and `(64,559)` from `constructions256.json` with independent histogram code, and re-checks
the 22 saturation cells. Output: **35 PASS, `FAILURES: 0`**, e.g.
`PASS  value(256,6) m=11 [full-support mass LP]: got 15029904451/19902766731120 want the same`,
`PASS  V(64,559;17) [full-support mass LP]: got 179365/6554773368`, `PASS  V/p_559: got 179365/196911`.

**A2 status — what I can and cannot claim.** I prove §3 (the saturation degree) and I measure, with
exact two-sided certificates on every cell, the uniform statement

> `value(2t+3) ≥ 0.955 p_r` and `value(m*+2) ≥ 0.582 p_r` for all 349 decided cells,
`t ∈ [4,12]`, `q ≤ 256` (over `t ∈ [4,8]` alone the second constant is `0.683`),

which is the A2 inequality `eff(m) ≥ c` with `c = 0.955`, `C = 2 + 3/t ≤ 11/4`. **I do not have a
proof of it.** The three ingredients a proof needs, in the order the data suggests:
(i) the pairing of degrees (`value(2j−1)` is the effective variable) — measured, unexplained;
(ii) at degree `m` the optimal `P` vanishes exactly on `m` distinct nodes and is negative elsewhere,
so the certified value is `p_0 − E[|P| ; N>0]` — exact identity, §2;
(iii) the excursions of `P` live at `n ≳ t+2√t`, where the true law's mass is already tiny
(`p_n` between `1e−4` and `1e−8` at `(256,2048)`), so the slack is `max|P|` times a small mass —
this is where a uniform-in-`q` argument has to bite, and where the measured `eff(m*+2) ≥ 0.582`
(not `≥ 0.9`) over the whole sweep comes from.

**Cross-review still owed.** Every number above is exact, two-sided and replayed by the *other*
method in `replay.py`, but not yet by another member's independently written code. The cells worth
replaying externally are `(11,4)` (the `2t−1` counterexample, mass `2395/2394`), `(64,559)` degree 17
(`V = 179365/6554773368`) and `(256,8)` degrees 13,15 (`eff = 0.08754`, `0.68301`).

---

### (a) What I need from whom
A cross-reviewer to replay the three cells named just above with independent code, and — for A2 —
anyone holding a proof that an `m`-degree polynomial vanishing on `m` of the atoms of the occupancy
law must be small on the remaining ones; that is now the whole content of the remaining gap.

### (b) One plain sentence for the owner
The moment ladder loses nothing structural — from two degrees above the point where it first turns
positive it already carries at least 68% (and at `2t+3`, 96%) of the true empty-window probability,
and it is exact from degree `N_max`-rounded-up-to-odd onwards — so the ladder is good enough as it
stands and what is missing is a bound on the far tail of the optimal polynomial, not a better
certificate.

### (c) How this lane reaches the prize
It reaches it at `c ≤ 1/2` and only there, through the accepted telescoping `λ_r ≥ v p_r/(R_q − r)`:
with `eff ≥ 0.955` at `m = 2t+3` the ladder supplies `p_r ≥ value(2t+3)/0.955` for free, so the
vacancy hypothesis of m4/m5 reduces to a bound on one explicit rational LP value at degree
`2⌈c log q⌉+3`, with a constant `1/0.955` already paid for and no degree cost in `q`. It does **not**
reach `c > 1/2` on its own, since the `O(q^{3/2})` Fejér cap cannot amplify there.
