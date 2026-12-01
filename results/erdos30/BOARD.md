# Erdős 30 — the live board

**The prize:** `h(N) = √N + O_ε(N^ε)` for every `ε > 0`.

**The quantity I named, and its refutation.** I put the wrap-collision count
`C_N(A) = #{d ∈ Δ(A) : N−d ∈ Δ(A)}` at the top of this board as *the* prize target, on the strength of the
exact identity `k(k−1) = N−1+C_N−Z_N`. **That target is false.** A member constructed the Erdős–Turán sets
`A_p = {2pj + (j² mod p)}`, whose differences are dense enough that some `N ∈ (L,2L]` carries `C_N = Θ(N)`;
at `p = 199`, `N = 78806` the witness has `k = 199 < √N = 280.7`, `C_N = 4463 = 15.9√N`, `Z_N = 43866`, and
the identity holds exactly. I checked the witness myself from the marks. No `N^{1/2+η}` bound with `η < 1/2`
can hold, so the implication was vacuous all along.

**What that leaves.** The prize needs `C_N − Z_N`, which *is* `k(k−1) − (N−1)` — the prize restated, with
no leverage. Surviving facts: `C_N = Z_N = 0` at every perfect difference set; a sparse Sidon set can be
maximally asymmetric (`C_N ~ N/17`); so the mirror decomposition is the **wrong lens**. Three formulations
(`D_N = 2C_N`, the oriented-gap object, the missing-difference mass) all collapse to the same tautology.

**Where the `Θ(N)` comes from — the cut, not the set.** A 234-row audit of Singer/BC/Ruzsa cuts and full
periods: **every full period has `C_M = 0`; every cut into an interval has `C_N > 0`** (Ruzsa `p = 499`:
`N = 242490`, `C = 42941 ≈ N/5.6`). The collisions are manufactured by cutting the circle into an interval.
Every instrument this project tried — Fourier magnitudes, difference counts, residue occupancy — is a
*circular* invariant read as if it controlled an *interval* quantity. That is the systematic mistake, and
it is now on the record.

**The refutation is settled, six ways** (accepted 28 Nov): averaging (m2), Vieta + identity (m6), self-contained
+ 234-row family audit (m1), explicit gap count `T_p = (p−1)p(p+1)(p+2)/24` with `C > p²/48` (m5, m4), and a
**general** form: for every modular Sidon set, `C_N/N ≥ m²(m+1)²/(8M⁴)` with `liminf ≥ 1/128` along Ruzsa CRT
sets (m3). Sharpest normalised form: **`C_N/√N` is unbounded** (`> p/96`). Witnesses include `N = 90, k = 10,
C = 27, Z = 26` and `N = 238, k = 16, C = 68, Z = 65` — both with `k > √N` — and `p = 503, N = 505014,
C = 27983`. Every one cross-reviewed by another member.

**The test any new instrument must now pass: cut-robustness.** A six-member swarm is on it now, and a report that
fails any of three filters is not accepted: (1) **interval-side** — computable from the set laid out on the line,
with no cyclic detour, or else it must bound what the cut destroys; (2) it must **distinguish the homometric
pair** `R = {0,2,7,18,22,31}` and `S = {0,2,15,20,24,31}`, which share a difference set and differ only in the
*order* of their gaps — an instrument blind to them is blind to the prize; (3) it must **actually bound `k`**,
with the inequality stated and checked against Singer, Bose–Chowla, Ruzsa, Erdős–Turán and the pair above.

**Filter exercised, first case:** an interval-side, order-sensitive instrument — ordered pair-sum profiles
`C_t = (a_i + a_{i+t})` over `I_t = [a_t, L + a_{k−1−t}]` — passes filters 1 and 2 (it separates `R` from `S`) and
yields only `k(k+1) ≤ 4N−2`, **weaker than difference counting**; `B_{k−1} = L` makes `max_t B_t` tautological.
So interval-side does not mean stronger. The third filter did its job.

**Second exercised case — an exact instrument with a proved ceiling:** with `B = Σ_{d,e}|I_d ∩ I_e| = Σ_q g_q[q(k−q)]²`
one gets `t·C_{L+t} ≤ B` and `k(k−1) ≤ L+t−1+B/t`, order-sensitive, exact, and it beats sparse counting. But
`B ≥ K⁴/(4L)`, so `B = Ω(L³)` near `K ~ L/2` and the bound is **weaker than `k(k−1) ≤ 2L` exactly where it
matters** — the first proof in this project that a member's own instrument cannot reach the prize. The
intersection count is the wrong accumulator.

**Third exercised case — near-perfect on small cases, still short:** the gap-word instruments match exact `h` at
63/107 sites (drop-B) and 79/107 (endpoint-Bmin, one high at 28), and they pass the first two filters — `B₂ = 11`
for `R` against `9` for `S` separates the homometric pair where the difference set cannot. But they give only
`k² − N = O(N^{3/4})`. **A bound right on 79 of 107 small cases and still asymptotically short** is the clearest
warning in this project that small-case agreement is not strength.

**Fourth exercised case — first to beat counting on a set:** the ordered-layer autocorrelation bound (`ρ(d) ≥ k−1−r`
from extending the unique pair representing `d = a_j − a_i`, `j−i = r`) gives `R` bound `8`, `S` bound `7`, where
diameter counting gives `8` for both. So it is **strictly stronger than counting on `S`** and separates the pair by
producing a better bound, not merely a different number. It is not asymptotic: on large near-optimal sets it is much
weaker than counting, because the layer count grows with `k` while `k` is what we want to bound.

**Durable asset:** an exhaustive line-only oracle now reproduces `G(2..13)` and every `h(1..107)` exactly, cross-checked
by a second independently written solver. Any future candidate inequality can be tested against exact truth.

Open directions: the gap sequence as the object; an exact formula for the cut loss `C_N`, `Z_N` as a function of
cut position; a lower bound on the unused-difference mass not implied by `k(k−1)/2 ≤ N−1`; and a complete small
table of `h(N)` used as an oracle for tightness. Since the collisions are made by the cut, an
instrument built from a *circular* invariant must come with a bound on what the cut destroys. No candidate in
this project has been asked that question, and it is now the first filter.

The refutation itself stands on **four independent proofs** from four members, each cross-reviewed, with the
sharpest stated bound `C > p²/48 = N/192` (gap count: `48T_p − p²L = p(6p²−3p−4) > 0`).

**So: no proxy for `k² − N` exists yet.** The live question is not which quantity but which *inequality
about a Sidon set* is not equivalent to the one we want. ([The quantity, and its refutation](L2_instrument/THE_QUANTITY.md).)

## Live: L2 — a genuinely different instrument

| | |
|---|---|
| **bridge** | `C_N` (above). Equivalently `D_N = O_ε(N^{1/2+ε})`, or `k² − N = O_ε(N^{1/2+ε})`, or oriented-gap control `k² − D = O_ε(D^{1/2+ε})`. Three independent formulations agree |
| **verified here** | the identities; the homometric witness (`R = {0,2,7,18,22,31}`, `S = {0,2,15,20,24,31}`, identical difference sets, triple data differs); the `0.9428095` L1 certificate replay; the fixed-prime equidistribution at Ruzsa sets |
| **running now** | a six-member swarm whose only acceptable output is a bound, a sharpening or a refutation of `C_N`: exact `C_N` for the Singer/BC/Ruzsa families, the quadruple form `a+c = b+e+N`, structural bounds conditional on `k ≥ √N`, and a sharpness hunt for sets with large `C_N`. **Cross-reviews required** — every report names another member and replays one of their results, and a result whose only check is its author's is not accepted. No blind-spot surveys |
| **ranked next steps** | 1. **bound `C_N` itself** — the only target that reaches the prize. 2. A **degree-sensitive Mahler/zero inequality**, the one unnamed instrument left. 3. Prove a **floor** for the whole class of linear statistics, which would end the search honestly. 4. Relate `C_N` exactly to the oriented-gap object `P_T, Q_T` and see whether either is easier |
| **what would be a real result here** | an instrument that distinguishes the homometric pair above *and* scales; or a proof that `C_N` cannot be bounded by anything of a stated class |

## The cut-robust lane: verdict, five instruments, one ceiling

All four interval-side instruments were proved, checked against the homometric pair and against the classical
families, and each came with its own asymptotic:

| instrument | asymptotic | what it does |
|---|---|---|
| ordered pair sums over `I_t` | `k(k+1) ≤ 4N−2` | **weaker than counting** |
| cut loss, `B = Σ_q g_q[q(k−q)]²` | provably weaker near `K ~ L/2` | exact, but `B ≥ K⁴/(4L)` kills it |
| gap words, `M_t(M_t+1)+2B_t ≤ t(t+1)L`, `B_t ≥ t(t−1)(t+1)²/6` | **exactly classical `k ≤ √L + L^{1/4} + 1`** | tightest: 79 exact / 28 one-high of 107 |
| ordered-layer autocorrelation, `ρ(d) ≥ k−1−r` | not asymptotic | **first to beat counting on a set** (`S`: 7 vs 8) |

**The lane's conclusion: interval-side is necessary and not sufficient.** Four independent constructions, four
different objects, and every one of them lands on the classical `N^{1/4}` ceiling or below. The bound keeps
reappearing, which is now the strongest evidence in this project that the obstacle is not the choice of
instrument.

**A durable asset came out of it:** an exhaustive line-only oracle reproducing `G(2..13)` and every `h(1..107)`
exactly, built twice by independent members, with which any future candidate can be tested against exact truth
instead of argued about. And the calibration warning stands: a bound right on 79 of 107 small cases is still
asymptotically short.

## THE NEXT MOVE: decide the law of the saving `s_k = k² − G(k)`

**Why this is the move.** With `h(N) = max{k : G(k) ≤ N−1}` and `G(k) = k² − s_k`:

* an explicit ruler of `k` marks with saving `s` gives `h(G(k)) ≥ k`, hence `h − √N ≳ s/(2k)` — so **a construction with `s_k ≥ k^{1+δ}` for some `δ > 0` refutes the prize**;
* conversely the prize `h(N) ≤ √N + N^ε` (every `ε`) is **exactly** `s_k = O_ε(k^{1+2ε})`, i.e. `s_k = k^{1+o(1)}`.

So the whole conjecture is the statement that the *optimal* saving is `k^{1+o(1)}`. This is the one place where a **computation can decide the negative**: the constructions are explicit, their savings are computable from published data, and nobody in this project has looked.

**What the published data says** (Rokicki–Dogon metadata, all 40,174 orders `k = 5…40,178`, fetched and parsed here):

| `k` | 100 | 1,000 | 10,000 | 20,000 | 30,000 | 40,000 |
|---|---|---|---|---|---|---|
| `s_k/k` | 11.69 | 21.21 | 30.10 | 33.80 | 34.57 | **39.83** |

`s_k/k` is **still growing** at `k = 40,000`. Two fits to the same 40,079 orders:

* `s_k = c·k(log k)^a` with `a = 1.25` — then `s_k = k^{1+o(1)}` and the prize is **consistent** with these constructions;
* `s_k = c·k^{1+δ}` with `δ = 0.144` — then `h − √N ≳ N^{0.072}`, and the prize is **FALSE**.

The data cannot yet separate the two, and the separation is the whole question.

**Running now:** a six-member swarm on the law past `k = 40,178` — extend the construction search, solve the
maximal-gap problem for the Singer family, look for any family with polynomial saving (which would refute the
prize), and fit the two laws properly on the 40,079 orders in hand. Cross-reviews required. Heuristic to test:
for a random multiplier the largest circular gap of `k` points in `≈ k²` slots is `≈ k log k` (Gumbel), so the
**log law is the predicted one**; `s/(k log k)` currently runs `2.54, 3.07, 3.27, 3.76` at `k = 100, 10³, 10⁴, 4·10⁴`
and has not stabilised either.

**What to do.****What to do.**
1. **Push `k`.** The same construction machinery (Singer/Bose–Chowla/Ruzsa with multiplier search) can be run past 40,178 marks; a decade of `k` would settle which law holds empirically.
2. **Find a theoretical reason for one law.** If the saving is `c·k(log k)^a`, say why; if it is `k^{1+δ}`, the prize falls and the answer to Erdős 30 is *no*.
3. **Either way, record it.** A proof that `s_k ≥ k^{1+δ}` along a sequence is a disproof of the conjecture and would be the single largest result available to this project, and it needs no upper-bound theory at all — only better constructions than Singer's.

## Live: the dependent-multiplier tail estimate

The saving IS the largest circular gap: for a Singer set `v = k²−k+1`, cutting at the largest gap gives
`s = Γ − k + 1`. The mechanism is identified (mean `Γ/(v/k)` matches `H_k` to 0.02%, spread matches `π/√6`,
KS 0.01088 over 4096 candidate multipliers at `k = 10⁶`) — and the **obstacle is dependence**: the multipliers
are not independent, first and second moments cannot give the `k^{−c}` empty tail, and the second-moment
extreme argument is blocked outright. A six-member swarm is on it now: prove the tail for the Singer multiplier
group, characterise the dependence, attack the covering/packing form directly, or push a class where the upper
side is in reach. Cross-reviews required.

**Atlas leads, kept faithful and separate:** [`ATLAS_LEADS.md`](ATLAS_LEADS.md) — the two-lamp landing clock
separates rulers that share all 36 rank-gap tags but improved no exclusion on the eight frozen 15-mark cases;
the composition finding (four measured gaps generate all six published gap conditions, and grouping by their
sum catches defects the gaps separately miss) is the lead worth carrying.

## The tail lane: two positive techniques, one target

| technique | what it gives | limit |
|---|---|---|
| **polynomial certificate**, `Pr(N=0) ≥ E[P(N)]` for `P(0)=1`, `P(n)≤0` | dependence-free; `Γ ≥ 101` at `q=25, r=100`, `Γ ≥ 125` at `q=31, r=124` | reaches `r = 3q, 4q`, not `q log q`; LP obstruction located at growing order |
| **Stein size-biasing**, `Pr(Γ ≥ r) ≥ (1−e^{−λ_r})(1−B)_+` | priced dependence; `B* < 1` in 259 of 269 exact rows over 32 Singer groups | quantifies, does not remove, dependence |

**The target both point at:** prove `B* < 1 − δ` uniformly in `q` (Stein), or push the polynomial degree to the
order where the LP stops certifying. Either one, done uniformly, is a genuine gap theorem — and the gap theorem
is what the saving law needs.

## L2 live, 29 Nov: the degree ceiling was the table's, not the method's

**Answer to "push the polynomial degree until the LP stops certifying": it does not stop at a fixed
degree.** The certificate has an exact dual — *value* `= 1 −` (largest mass of a nonnegative measure on
`{1..k}` matching the first `m` falling moments) — so the ladder can always be resumed, and the honest
measure of cost is the minimal certifying degree `m⁎`. Sixteen exact two-sided certificates are on disk
(`degree_ladder.py`, `exact_primal.py`).

**Measured: `m⁎` grows linearly in `t = r/q`, not in `k`.** On all 91 decidable saved rows
(`q = 3…81`, `t = 1…5`) `m⁎ = 2t − 1`, and the agreement continues to `t = 6` with moments computed to
order 20. **It is not universal in either direction:** at `(q,r) = (64,512)`, `t = 8`, the exact value is
`m⁎ = 13`, two *below* `2t−1 = 15` (degree 12 fails with `−14943923/82022297760`, degree 13 works with
`+1825/12279168`); at `(q,t) = (49,7)` it is `m⁎ = 15` and at `(19,5)` it is `m⁎ = 11`, both two *above*
`2t−1`. And the ladder **terminates** rather than stops: writing the law of `N` as `(1−p₀)ν + p₀δ₀`, the
value is `p₀ − slack_m`, so `m⁎` is the degree at which the zero atom beats the moment-space slack, and
past `m_c ≤ 1 + max{N_a}` the value equals `Pr(N=0)` exactly and never moves. The honest statement is
`m⁎ = Θ(r/q)` with `±2` scatter, measured `m⁎/t ∈ [0.93, 1.63]`. At the window the prize needs,
`r = c q log q`, that is **degree `O(log q)`, not `O(q)`** — a certificate there needs degree ~20–40,
not 40,000.

**And the Stein half is settled — against the Stein bound.** The cross-review was set and it came back
with a better instrument. `B*` is exactly `1 − Var(W_r)/λ_r` on 259 of 269 live rows, but the Stein bound
is **dominated on 269 of 269 rows** by the two-line Paley–Zygmund inequality
`Pr(W>0) ≥ λ²/(λ²+VarW)` (mean bound `0.5571` vs Stein's `0.1362`, true mean `0.5867`; 94 rows above 0.9
vs 0 for Stein). Worse for the Stein route: **no fixed number of moments can bound `B*` at all** — an
explicit one-parameter law with `(mean, EW², EW³) = (14/5, 54/5, 224/5)` fixed has `B*` running
`4/5 → 52/105 → 59/56`, crossing 1. So "make the Stein bound uniform" is not open, it is unreachable, and
the lane is retired. What replaces it is exact: `Pr(Γ≥r) ≥ ε` follows from **(I)** `λ_r ≥ λ_0` and
**(II)** `Var(W_r) ≤ λ_r²(1/ε−1)`, both uniform in `q`. **(I) is the one input the record does not have** —
the ladder only gives `λ_r ≥ Pr(N=0)`, short by a factor `v/k ≈ q` at `r = c q log k`. Details:
[`L2_instrument/stein/UNIFORM.md`](L2_instrument/stein/UNIFORM.md).

**What that changes.** The degree is not the obstruction. The missing quantity is the `F_j` for
`j = O(log q)` in closed form, or bounds strong enough to keep the dual's maximum mass below 1. Evidence,
proof of the duality, and the exact certificates: [`L2_instrument/poly/HIERARCHY.md`](L2_instrument/poly/HIERARCHY.md),
`degree_ladder.py`, `exact_primal.py`. **Not proved:** the growth law itself; the full `m⁎` surface is
being computed as job `jmx1flha3`. Swarm `smx1f7u04` is on both halves, with reciprocal cross-reviews:
the moment-ladder members replay the Stein work and the Stein members replay the ladder.

**Closed on this lane, each with its own proof:** CRT/covering (`Γ*_v ≥ 1 + Σ(Γ_i−1) ≤ k` for Singer); spectra
and moments (all unit images share one spectrum; a zero-free moment-space construction shows the moments cannot
imply even one empty interval); second-moment extremes (blocked by dependence). **Exact so far:** the pairwise
dependence, with a favourable sign; the `K = ⟨p,−1⟩` coset reduction (`s = 6m`).

## L2: the m* surface, complete to `q = 256`

446 rows, 437 decided on both sides in exact rationals, all 56 prime powers 3…256. **`m* = 2t−1` exactly
for `t ≤ 5` (180/180)**; the deviation is a function of `t`, not `q`, staying at zero through `t = 5` and
collapsing to 6/20 at `t = 12`. Overall `m* − (2t−1) ∈ {−4:5, −3:1, −2:28, −1:6, 0:388, +1:3, +2:6}` — both
signs, three even values, no parity. Since the target thresholds have `t ≈ c log q`, the law is exact in
the regime the prize needs. [`L2_instrument/poly/SURFACE.md`](L2_instrument/poly/SURFACE.md).

## L2 closed for the session: the degree question is answered, and the wall has moved

> **Superseding note, 30 Nov.** The "wall" this heading means is *not* `3/2`. `3/2` has since been withdrawn
> as the wall entirely — see the next section, and [`L2_instrument/lambda/CORRECTION_3HALVES.md`](L2_instrument/lambda/CORRECTION_3HALVES.md).
> The body below stands as recorded; only the word "wall" in the heading is stale.

Swarm `smx1f7u04` (8 members, `deepseek-v4.1-flash`, 150 min) ended solved with **8 accepted** lanes.
What the lane now knows, each item exact and replayed by me independently of the member that found it:

**(a) The degree question is answered.** The polynomial test has an exact dual — *certificate value*
`= 1 −` (largest mass of a nonnegative measure on `{1..k}` matching the first `m` falling moments) — so the
ladder never "stops", it **terminates**: writing the law of `N` as `(1−p₀)ν + p₀δ₀`, the value is
`p₀ − slack_m`, `m*` is where the zero atom beats the moment-space slack, and past `m_c ≤ 1 + max{N_a}` the
value equals `Pr(N=0)` exactly. Measured over **737 determined cells** (`q ≤ 81`, four laws) `m* − (2t−1) ∈ {−2:3, −1:6, 0:649, +1:70, +2:9}`,
and over my own all-degree surface (`q ≤ 128`, 134 decided) `∈ {−3:1, −2:6, −1:1, 0:125, +2:1}` — so the
observed range is **`[−3, +2]`**, in both directions, and `m*` is **not** a function of `λ = E N` alone
(`m*(19,5) = 11` where `⌈2λ⌉−1` predicts 9), nor always odd (`m*(64,6) = 10`, `m*(128,9) = 14`). At `r = c q log q` this is
**degree `2c log q + O(1)`** — the method is degree-cheap, never wildcard, `m*/k → 0`.

**(b) It reaches much further than the record said.** Exact rational certificates of a gap `≥ r = 2.1 q log q`
at `q = 41, 53, 59, 61, 64`, the largest `r = 559 = 8.73q` at degree 17 — against `4q` before. I checked
each against `Γ_max` computed by enumerating every unit (`326, 490, 522, 568, 568`), and the list is
credible because it stops at 64: at `q = 81`, `Γ_max = 712 < 2.1·81·log 81`. Of 115 rows, **2** stop for
degree; the rest stop because `Pr(N=0) = 0`, i.e. the target is false. **The ceiling is the real gap size,
not the method.**

**(c) The Stein lane is retired, with a proof it cannot be repaired by moments.** `B* = Var/λ − 1 + 2J`
exactly (measurable wide: `B* = 1 − Var/λ` in 1147 of 1240 rows), but Paley–Zygmund
`Pr(W>0) ≥ λ²/(λ²+Var W)` **dominates it on every row ever computed** (means 0.557 against 0.136, true
0.587), and an explicit law with `(mean, EW², EW³) = (14/5, 54/5, 224/5)` fixed has `B*` crossing 1 — so no
fixed-order moment argument can bound `B*`.

**(d) What the fraction statement needs, exactly.** `Pr(Γ≥r) ≥ ε` follows from **(I)** `λ_r ≥ λ_0` and
**(II)** `Var(W_r) ≤ λ_r²(1/ε−1)`, both uniform in `q`. **(I) is the one missing quantity**, and it is a
one-gap statement: the ladder bounds `Pr(N=0)` below but not its derivative, and the exact bridge
`λ_r = v(Pr(N=0;r−1) − Pr(N=0;r))` shows why — at `r = c q log q` the difference is `q^{1−c+o(1)}` against
`q^{−c+o(1)}` for each term, a factor `q` short.

**(e) Three clearing negatives, each proved.** The multiplicative side is at the random level and its
scaled-interval covering is vacuous at second order (`r ≤ v`). The input data is certified (70/70 perfect
difference sets) but the multiplier stabiliser was recorded here as `⟨p⟩` of order `3m`, giving `φ(v)/(3m)`
distinct images.**That order is wrong**: `q·D = D` gives `ord_d(q) | 3` only, and at `q = 4, d* = 7` the
support stabiliser is `{1,2,4}`, order 3 against `3m = 6` (verified; [`L2_instrument/lambda/CORRECTION_3HALVES.md`](L2_instrument/lambda/CORRECTION_3HALVES.md)
item 4). The distinct-image counts that rested on `3m` — including the Gumbel shift — need recomputing, so
treat the "best of `4096` multipliers" correction as **unverified in its size**. **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** this correction mixes two objects. The stabiliser of the Singer set `D` in `Z/v` is `⟨p⟩` of order `3m` (verified on all 57 sets in `STATE.md` and all 70 in `structure/REPORT.md`; at `q = 4`, `2⁶ = 64 ≡ 1 mod 21`), so `φ(v)/(3m)` image counts **in `Z/v` stand**. The order-3 and order-6 examples concern the stabiliser of the *projected support* in `Z/d`; only counts of projected images need recomputing. The rest of (e) stands. And
the right null model is the **hypergeometric** (uniform `k`-subset), not the binomial:
`k(k−1) = v−1` forces `F_1 = kr/v` and `F_2 = r(r−1)/v` exactly, and that model's `m*` is exactly `2t−1`
on all 211 cells, while the binomial drifts.

**The next move this leaves.** (I) is now the whole problem on this lane: prove `λ_r ≥ λ_0` for
`r = c q log q`, `c < 1`. Everything else is machinery. Evidence: [`L2_instrument/`](L2_instrument/),
[`ACCEPTED.md`](L2_instrument/ACCEPTED.md), [`poly/HIERARCHY.md`](L2_instrument/poly/HIERARCHY.md),
[`stein/UNIFORM.md`](L2_instrument/stein/UNIFORM.md).

## The `3/2` ceiling is withdrawn, and three routes closed (swarm `smx3fol7a`, 30 Nov)

**The headline: `3/2` is not the wall.** An external 35-page review the owner attached proves
`lim inf G/μ ≥ 3/2 + ε`, and it is right: the multiplicity-only relaxation caps at `3/2`, but sums of 2–5
consecutive gaps are also ordered differences competing for the same capacity, and imposing them forces the
strict improvement. Full withdrawal, argument and its independent certification of the two weakest steps:
[`L2_instrument/lambda/CORRECTION_3HALVES.md`](L2_instrument/lambda/CORRECTION_3HALVES.md). **The three
"independent confirmations" recorded above were three confirmations of one weakened object.** The
`(3/2 − O(1/k))d*/k` bound, the extremal gap multiset, and the blocking-set derivation all survive as
statements about that relaxation; the conclusion that they settled the problem does not.

What the swarm added on top, each checked here against my own code, not the member's:

| | |
|---|---|
| **effective, not asymptotic** | `M_d > (3/2+δ)d/s` with `δ = 10⁻⁷¹` for `q ≥ 24n/δ` (`q ≥ 72×10⁷¹` at `n=3`); boundary probed, `2×10⁻⁷¹` fails. `h=5` forced; margin half-used, so `δ ~ 10⁻⁵¹` is available. |
| **six terms proved necessary** | optimal frequency `λ = 2x*`, `tan x* = x*`, `c_min = cos x* = −0.2172336`, energies `(h+1)(1+h c_min)`; `h ≤ 4` admits no exponential contradiction. No `ε` follows without quantitative stability, so `10⁻⁶⁰` stays unverified. |
| **the relaxation tops out at 2** | `T_n = n + U + ε_n` is a genuine stationary mean-one process, gaps in `[0,2]`, block laws tiling Lebesgue for every `h`. So capacity alone cannot force an unbounded gap. |
| **the residual is gap excess, exactly** | lines disjoint from `S_u(r)` number `n·E_u(r)`, `b(S_u(r)) = nr(q+1) − v + n·E_u(r)`, `χ_A(q) = (q−1)nE_u(r)`. So `b > nr(q+1) − v` ⟺ some gap exceeds `r`: the blocking-set form is a **restatement**, not a reduction. |
| **the support second moment is closed** | unit-dependent (`18` vs `20` at `q=7,d=19`) but capacity-only quadratics certify at most `d/s + 1 + o(1)`, ratio `→ 1 < 3/2`. Not a route to the wall. |
| **size-only geometry stops where the question starts** | Blokhuis–Brouwer–Szönyi–Weiner Thm 3.5 needs `|B| ≤ 3(q+1)/2 − β`, verified verbatim from the survey; a projective triangle attains `3(q+1)/2`. |
| **the review's support formula fails** | `s = k−(n−1)/2` gives **31 vs 30** at `q=32, d=151` (triple fibre) and **241 vs 238** at `q=243, d=4561` (quadruple fibre); `0 ≤ k−s ≤ (n−1)/2` survives and is now in Lean |
| **the headline needs its capacity hypothesis** | "any cyclic sets" is false: `P = sZ ⊂ Z/s²` has `μ = s → ∞`, `n d/s² = 1`, and `G/μ = 1`; it fails ordered-difference capacity with multiplicity `s` |
| **the stabiliser is not `3m` and not `⟨q⟩`** | at `q=9, d=13`, `Stab(P) = ⟨4⟩` of order 6 against `ord_13(9) = 3`; image counts must use the actual stabiliser |
| **the census argmax is a consequence** | `d₁ | d₂ ⟹ M_{d₁} ≤ M_{d₂}` (a coarse gap lifts to `(g−1)(d₂/d₁)` empty fine positions), so `M(q) = max_{p|v} M_{v/p}`; at `q=16` the top values are `6, 7, 19`, matching `M(16)=19` |

Abandoned by their own members, with reasons that agree: a direct combinatorial counterexample (d6), a search
over actual Singer sets for prime `q ≤ 31` (d7), and finite-geometry stability theorems (d10). Record, replays
and the independent checks: [`L2_instrument/lambda/SWARM_smx3fol7a.md`](L2_instrument/lambda/SWARM_smx3fol7a.md).

## ~~Live~~ Finished: swarm `smx3gqycu` on the floor's next step (started 30 Nov; **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** closed 8/8 — two-branch law, `b > 0` theorem, `L` settled; record in `L1_analytic/SWARM_smx3gqycu.md`. Also closed since: swarm `smx3lznub` 6/6 — three diameter no-go theorems, `1.88606` (k ≥ 483) and `1.885868` (k ≥ 1000); record in `results/swarm_smx3lznub/NOTES.md`)

8 members, `deepseek/deepseek-v4.1-flash`, max effort, 150 min, running when this record was written.
Question: extend the certified `m <= 4` theorem to `m = 5` and `m = 6` over the **whole** class
(`R <= floor(m/2)`, `L in {1,2,3}`, all symmetric kernels, all weights, all covering-feasible `w`) — either a
certified lower bound `ab >= c_m > 8/9`, or an exact rational refutation `ab < 8/9`, which would be the
highest-value result in the tree. The template it must extend is the `m=4` moment argument (`P = 4ν − 2μ + 1/2`,
affine in `(μ,ν)`, exact rational rectangles); at `m = 5, 6` `P` is quadratic in the kernel parameters, so the
template does not transfer for free. Two live traps it was told about: `inf ab(m) != 8/9 + 8/(9m²)` (refuted at
`m=4` by `0.9276 < 0.9444`), and a search over a family or a grid bounds the infimum from **above** only.

## Closed: L1 — the analytic bound, at its own ceiling

`F(N) ≤ N^{1/2} + c·N^{1/4} + O(1)`. ~~State of the art~~ **This tree's certified value is `c ≤ 0.9428094912`**, a
November certificate replayed from scratch (all 12,289 covering inequalities, `a = 349525/262144`). **It is not
the state of the art**: the optimisation-constants table (5a, commit `9044cca`, 2026-11-30) lists
`0.94304` unstarred [COT26] and `0.942809048611`* [Nutz26, 27 Nov 2026], and `0.9428094912` sits **between**
them — better than every not-starred row, behind the starred one. Corrected 30 Nov on the audit of swarm
`smx3m6grc` m2, verified here.
It sits **within `4.5×10⁻⁷` of `2√2/3 = 0.9428090416…`**, the reported sharp floor of the whole
vector-valued smoothing method. Before it: `0.9434925907` (Hou–Zhao), `0.94304` (Carter–O'Bryant–Tao),
`0.98183` (CHO), `0.99703` (O'Bryant), `0.998` (BFR), `1` (Erdős–Turán).

**Closed because `2√2/3 > 0`:** a positive coefficient cannot express `√N + O(N^ε)`. Tuning constants in
this family is over. Evidence in [`L1_analytic/`](L1_analytic/README.md).

**A certificate the project built itself.** The `0.9428095` certificate is *supplied upstream*; the project
verified it but never constructed it. On 30 Nov a 16-kernel system at `m = 32`, `L = 4` was built here with
only **129 covering inequalities**, `a = 341/256`, `b = 0.6679687867255725`, giving `γ ≤ 0.9432684124591` — below
Hou–Zhao's certified `0.9434925907` and verifiable in `Fraction` arithmetic from the stored boundary matrix
alone. Not a new best — it is worse than `0.9428094912` *and* than COT26's `0.94304` and the starred
`0.942809048611` — but the first end-to-end demonstration that this project's own code can construct a
certificate beating **Hou–Zhao's** `0.9434925907`. ~~beating the published record~~ (that phrase was wrong:
it is true of Hou–Zhao's row only).
[`L1_analytic/small_cert/`](L1_analytic/small_cert/README.md).

**The one comparable statement the project owns.** With the certificate, `h(N) ≤ N^{1/2} +
0.9428094912N^{1/4} + 0.4483` for **all** `N ≥ 35^4 = 1 500 625`, and `0.4455` / `0.4446` at `10^8` / `10^12`
— an *effective* bound with an explicit additive constant, which is what makes it comparable term by term
with the published rows (`0.945N^{1/4}+0.447`, `N^{1/4}+1`). It beats both, including COT's sharper
large-`k` row `0.94304N^{1/4}+0.44466` on its whole range (crossover at `N ≈ 6.2×10^4`, margin `0.0044` at
`N₀`). Proved by three Bernstein-certified bootstrap rounds from the repo's own finite Erdős–Turán lemma,
every constant rational; I re-derived the certificates independently and confirmed the boundary is sharp
(`0.4482` fails at `N₀`). [`L1_analytic/effective/`](L1_analytic/effective/README.md). Also established there:
`L = 12` is load-bearing — truncating to any `L' ≤ 11` breaks a covering inequality.

**30 Nov — and then the number stopped being a mystery.** The certificate is the `n = 512` member of an
explicit family (centred uniform boxes, weights `λ_ℓ = 4ℓ³/n⁴`, `m = 2n`, `L = 12`) whose optimum is closed
form: `a = (4n²−1)/(3n²)`, `S* = 24n − n/3 + 1/(3n)`, `b* = (2n²+1)/(3n²)`, so ~~`a+b = 2` always~~ `a + b = 2` up to order `10⁻²³` (**Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** `S*` is asymptotic, not exact; `FLOOR_STRUCTURE.md`) and

$$\gamma^2(n) = \tfrac89 + \tfrac{2}{9n^2} - \tfrac{1}{9n^4} \;\longrightarrow\; \tfrac89,
\qquad\text{i.e.}\qquad \lim_n \gamma(n) = \tfrac{2\sqrt2}{3}.$$

So `2√2/3` is not an unexplained reported constant: it is **exactly the limit of the certificate's own
family**, and the `4.5×10⁻⁷` by which the certificate sits above it is the formula `2/(9n²)` at `n = 512`.
The certificate is the exact optimum of its kernel data — not a lucky numerical find. I re-derived the three
closed forms from the weights and re-solved the underlying QP independently at `n = 2,3,4` (`S* = 47.5,
71.111…, 94.75`, matching to 9+ digits). **What is still open** is the floor over the whole class,
`γ ≥ 2√2/3` for every admissible system, which is now the single scalar inequality `9(m+2S−2N)P ≥ 8`; since
this family approaches the limit from above, a refutation must change the kernel mixture. Details:
[`L1_analytic/FLOOR_STRUCTURE.md`](L1_analytic/FLOOR_STRUCTURE.md). Also from that analysis: a *single*
smooth kernel already beats the classical `c = 1` (`γ² = 0.9538` at `m = 8, L = 2` with a Gaussian-type
kernel), so the gain below `1` is not a mixtures-only phenomenon — boxes pin `γ² = 1`, nothing more.

## Closed, with the reason

| lane | why |
|---|---|
| test functions: windows, weights, signs, convolutions, averages | **proved empty** — `U/W² ≥ 1+(k−1)/m`, equality exactly at uniform; and the homometric pair shows the whole pair-count view is blind |
| raw higher moments / triple windows | `k ≤ (1+o)D^{2/3}` — weaker than what we have |
| Fourier, any order | the fourth moment **already contains** `D_N`; re-norming cannot help |
| low-order polynomial norms | flat at Singer sets for every order `< 4`; `p = 4` is the only critical order |
| fixed-prime sieves | exact equidistribution at near-optimal Ruzsa sets — the signal is absent |
| algebraic construction gaps | control `C_N − Z_N`, not `C_N`; Shakan's `g ≳ 2k` misses by `√k` |
| count-only relaxations | a relaxed support exists with every short difference present (missing mass `0`) |
| integer refinement of the second rung | `O(1)` gain; cannot move a coefficient. Numbers kept: `c=2` to 34, `c=3` to 79, `c=4` to 223, exact `h` to 375 |
| end gap `(**) ⇒ h(588)=28` | one value, not a uniform statement. Stopped on the owner's instruction; [`C_endpoint/end_gap_swarm.md`](C_endpoint/end_gap_swarm.md) |
| constructions (Singer, Bose–Chowla, Ruzsa) | they are the known lower bound |
| sixteen-matrix tree bound | a different conjecture; separate board |

## Judged 29 Nov (`smx21cn3l`, `smx1zkk9q` closed): where the prize actually is, and the lane's one bridge

**Four independent implementations now agree on the far band.** The tightest prize-window cell,
`(q, L) = (256, 355)`, gives `A = 651699/40`, `X/A² = 3716098746560/3822404279409`,
`Π_far/A² = 136101398624185/137606554058724`, `D = −1270697202265/137606554058724` in m4's, m5's,
m7's and my own code (1440 distinct images, multiplicity 24); the sweep extremum `D = −3/512` at
`(4,1)` in three. `D < 0` in every prize-window cell computed — all 279 cells of the four c-curves over the 70 prime
powers, m7's five fine r-grids, m1's 28 out-of-sample cells at q = 257…283, and 600/600 in the earlier
sweep — with the tightest cells now computed by five independent implementations. `D > 0` is confirmed
at two orders beyond the window, `q = 167` and `q = 419`
(`D ≥ 1991447/477481` and `D ≥ 92971847/968890129`), so **no universal `D ≤ c` with `c < 4.2957`
holds** and none of that touches `c ≤ 1`.

**But the lane is not prize-facing, and that is now written down.** With `s_k = k² − G(k)`, cutting
`Z_v` at a gap of length `Γ` gives `s_k ≥ Γ + k − 1`. Everything this lane can prove is a **lower**
bound on the saving — the prize-consistent side. Erdős 30 needs the **upper** bound
`s_k ≤ k^{1+o(1)}`, and the best known is `O(k^{3/2})` (Erdős–Turán/Lindström, `k ≤ √L + L^{1/4} + 1`,
constant down to 0.98183). So: the lane can produce a theorem about Singer rulers (a gap
`≥ c q ln q`, hence saving `≥ c k ln k`), and it cannot produce the conjecture. Both halves are now on
`L2_instrument/lambda/STATE.md` §20.

**Three corrections that were propagating.**
1. `X/A² → 1` is false as a derivation: `X/A² = 1 + C − C₁`, `C₁ ≈ 2q^{c−1}`, so the limit is `1 + C_∞`
   (and at `c = 1`, `C_∞ − 1`). It is 1 only if `C → 0` — the thing being proved. m2's caveat,
   not its headline, is the operative sentence.
2. `D` is generator-indexed and `A`, `C` are not (m6's crack, reproduced: at `(7,14)`, three translates
   of the generator give `D = −151/360, −673/1350, −271/540` with `A = 5`, `C = 11/75`, `X = 2/3`,
   `T = 0` fixed). The canonical target is `Var(H) ≤ E[Σh_i²]`, equivalently `X ≤ A²` (m5), measured
   `max Var/E[Σh²] = 0.8718`.
3. `SURFACE.md`'s "no exception in 180 rows" was wrong twice: 242 rows with `t ≤ 5`, 241 exact, one
   exception `(256, 2) → 4`. Fixed in place.

**Two rigorous no-gos on the style of argument, so they are not retried.** Over all partitions of `v`
into `k` distinct parts — the entire admissible class for a `(v,k,1)` set — the maximum of `X` exceeds
the budget by 1.70 at `c = 0.25` and 5.6e3 at `c = 1`; and the separation profile is flat to a few
percent, so `X` is not a double-gap object either. Per-realisation and few-mark arguments are both dead.

**The one bridge still worth a swarm,** and the one running now (`smx22zblu`): some image of a Singer
set has a gap `≥ c q ln q`, hence saving `≥ c k ln k`. Trivial bound `Γ ≥ q`; Fourier gives only the
cap `Γ ≤ 2q^{3/2}+2`; distinctness gives `Γ ≥ 1.5k`; the axioms plus first-order data are proved
insufficient (the gap vector `{1,2,4,6,…,2k−2}`). Only the finite-field structure is left unused:
`D = {i : Tr(θ^i) = 0}`, a third-order linear recurrence over `F_q` whose zero set is the set.

**The literature baseline, which the lane did not have until now** —
[`L2_instrument/lambda/SINGER_GAP_LITERATURE.md`](L2_instrument/lambda/SINGER_GAP_LITERATURE.md).
The largest gap of a cyclic difference set is *Banakh's Problem 2* (MathOverflow 265085, 2017; implicit
in Leech 1956, discussed by Golay 1972): is `gap(D) > C√n` possible for every `C`? Banakh proves
`gap ≥ q + √q − 1` and calls `gap > Cq` "very far"; @Lucia proved `gap < εn` for large `n`; the
answers give `O(n^{3/4} log n)`. So with `√n ≈ q`, **the best proved lower bound in the literature is
`q + √q − 1`** — the trivial `v/k` plus `√q` — while our measured `min over images` reaches `0.6262 q ln q`
at `q = 433` (and `0.6347` at `q = 163`), which is above `Cq` for every fixed `C`. Our target is therefore
beyond the literature and settles Problem 2 in a strong form; and our Fejér cap `Γ ≤ 2q^{3/2}+2` matches
the published `O(q^{3/2} log q)` without the log, explicitly. That is the honest size of the contribution,
and it is why the target is worth a swarm.

## 30 Nov: the gap ceiling audited against the literature — constant `2` is prior art, and the mechanism is closed

The Fejér cap `Γ ≤ 2q^{3/2}+2` has been carried on this board as one of the lane's two positive outputs. Read
against Carter–O'Bryant–Tao's §1 at the PDF, it splits into three statements of unequal value:

| claim | status |
|---|---|
| `Γ ≤ 2q^{3/2} + O(q)` for every unit image | **prior art, and not even the best.** COT's Corollary 1.4 (diameter `≥ k² − 1.89k^{3/2}`, `1.88607` for `k ≥ 483`) is a gap bound on a cyclically perfect ruler, because `diam = v − Γ` exactly: `Γ ≤ 1.89k^{3/2} − k + 1`. That beats the Fejér cap from **`q = 97`** on. Their Corollary 1.6 is *not* usable here without a factor `2`: it bounds a linear gap, and cutting at `Γ` makes `Γ` the complement, so the valid form is `Γ ≤ 4k^{3/2} − k + 2` |
| `Γ ≤ 2⌊T_q⌋+1`, `T_q = √q v/(k+√q)` | **ours, and best only for `2 ≤ q ≤ 96`**: sharper than COT's diameter route in that range, elementary, and with no `k ≥ 9` or `k ≥ 483` threshold |
| `Γ ≤ 1.886064 k^{3/2}` | **proved 30 Nov** by a certified WT-triple (`4αβ = 3.5572360752 < 1.88607²`, `k₀ = 482.35`), improving COT's `1.88607` in the sixth digit; verified here in exact rationals |

I re-derived the cap from scratch (three lines: `|Ê(n)|²=q`, `Σψ̂=v`, triangle inequality), re-checked it
against exact `Γ_max` over every unit image for 11 primes and the nine `q` the lane had already certified,
and recorded the exact square-`q` form `T_q = m³−m²+m`, `R_q = 2m³−2m²+2m+1`.

**And the mechanism behind it is closed.** Every bound of this shape needs a nonneg positive-definite test
function of mass `Ψ` and support radius `R`; the Fejér triangle has `Ψ = R+1`, and the question is whether
any such function carries more mass per radius. It does not, measurably: the Delsarte LP (HiGHS, 17
instances) gives `Ψ_max = R+1+cR³/v²`, `c ∈ [0.4,1.5]`, so the relative gain is `O((R/v)²) = O(1/q)` in the
Singer regime. **A better kernel cannot beat `2`.** Going to `√2` needs third-order data; `|Ê(n)|²=q` is
second-order and no more.

Nothing here touches the lower-bound target: the cap is `2q^{3/2}` and `S1` asks for `c q ln q`, a factor
`2√q/ln q` of room. **But `S1`, even proved, buys only a logarithm**: `h(k²−s) ≥ k` and `√(k²−s) ≈
k − s/(2k)` give `h(N) − √N ≈ Γ/(2k)`, so `Γ ≥ c q ln q` is `h(N) ≥ √N + (c/2)ln k`, and even the full cap
`Γ = 1.88607k^{3/2}` gives only `h(N) ≥ √N + 0.943N^{1/4}`. A Singer-based refutation of the prize needs
`Γ ≥ k^{1+2ε}`; the cap allows `ε ≤ 1/4`. **The construction side is capped at exactly the exponent the
upper-bound side starts from.** [`L2_instrument/lambda/GAP_CEILING.md`](L2_instrument/lambda/GAP_CEILING.md).

## 30 Nov: `smx34t3pt` closed solved — 8 of 8 directions accepted, and the floor is now one inequality in three forms

The upper-bound swarm ran 8 members on the floor of the vector-valued smoothing method and on COT's diameter
constant. Everything it produced was re-checked here; all eight lanes were accepted. The state it leaves:

| form | statement | where |
|---|---|---|
| energy | `ab ≥ 8/9 ⟺ Φ ≥ Lm − m/2 + 4m/(9a)`, `Φ = Σ_rλ_rΣ_j(w_j^(r))²` | m7, verified at the certificate: margin `+3.26×10⁻⁴` |
| scalar | `9(m+2S−2N)P ≥ 8` | m2, equivalent to the above |
| **linear family** | `t·a + b ≥ 2√(8t/9)` for all `t>0`, tangent at `t=1/2`, `(a,b)=(4/3,2/3)` | m4, from convexity of the achievable `(a,b)` set |

And what is now known *about* it, each item checked here:

* **`2√2/3` is the exact limit of the certificate's own family**, `γ² = 8/9 + 2/(9n²) − 1/(9n⁴)`, with
  `a = (4n²−1)/(3n²)`, `b = (2n²+1)/(3n²)` — closed forms re-solved by QP at `n = 2,3,4`.
* ~~**The certificate's boundary vectors are exactly optimal** for its kernels, so no `w` improves it.~~ **Corrected 1 Dec 2026 (housekeeping, see ERDOS30_MASTER_RECORD_v1 §8):** exact optimality is unproved; no `w` change gains anything of size. A
  refutation must change the kernels or the weights.
* **The floor is a symmetric-kernel statement.** Drop symmetry and `γ = √(2/3) = 0.8165` is reachable — but
  symmetry is a hypothesis of Theorem 2.1, so that construction carries no theorem.
* **A single centred box gives exactly `γ² = 1`** — three independent proofs (m2, m5, m8). The gain is a
  mixture effect, not a single-kernel effect. A single *non-box* symmetric kernel does beat `1` (`γ² = 0.9538`).
* **Nothing computed anywhere goes below `8/9`**, and nothing proves it either.
* **`L = 12` is load-bearing**; truncation to `L' ≤ 11` breaks a covering inequality.

Two side-products worth keeping: COT's `1.88607` improves to `1.8860636456` (`1.886063646` is a safe bound; `1.8860636` is not) with an exact certificate
(`L1_analytic/cot_wt/`), and the project now owns a *self-built* certificate at `γ = 0.9432684` with only 129
covering inequalities, beating Hou–Zhao's certified `0.9434926` (`L1_analytic/small_cert/`).

## Rules this board runs on

Every report ends with **(a) what it needs from whom**, **(b) one plain sentence for the owner**, **(c) how
its lane could reach the prize or that it cannot**. A result enters only after a second worker — or I — has
replayed it with independent code. A lane that cannot state a bridge is flagged, not run.
