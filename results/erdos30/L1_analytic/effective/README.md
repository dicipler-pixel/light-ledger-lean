# The effective form of the `0.9428095` bound, with an explicit additive constant

Swarm `smx34t3pt` member m3, 30 Nov, verified here. This is the one place the project's coefficient is
stated with an **explicit additive constant**, so it is comparable term by term with the published rows that
carry one.

## Statement

With the project certificate (`varlamov_certificate.json`: `m = 1024`, `L = 12`, `R = 512`,
`a = 349525/262144`, `b = 0.666667938238…`, `√(ab) = 0.942809491151628931`),

$$h(N)\ \le\ N^{1/2}+0.9428094912\,N^{1/4}+0.4483\qquad\text{for every }N\ge 35^4=1\,500\,625,$$

and the same proof at larger thresholds gives `0.4455` for `N ≥ 10^8` and `0.4446` for `N ≥ 10^12`. The
limit of this route's additive constant is `ab/2 = 0.4444449`; the excess at `N₀` is `0.00386`, which is the
`O(t^{-1})` tail plus the `H`-rounding charge `ε = 2.906817`.

## What it beats, stated correctly

| `N` | this bound | COT Cor 1.1 (`0.945`, all `k`) | COT Cor 1.2 (`0.94304`, `k ≥ 483`) | Erdős–Turán |
|---|---|---|---|---|
| `35^4 = 1.5·10^6` | `1258.4466` | `1258.5220` (−0.075) | `1258.4511` (−0.0044) | `1261` (−2.55) |
| `10^8` | `10094.7264` | `10094.9470` (−0.221) | `10094.7547` (−0.028) | `10101` (−6.27) |
| `10^12` | `1000943.2541` | `1000945.4470` (−2.19) | `1000943.4967` (−0.243) | `1001001` (−57.7) |

Against COT's **large-`k`** row the crossover is at `N^{1/4} = (0.4483−0.44466)/(0.94304−0.9428094912)
= 15.79`, i.e. `N ≈ 6.2·10^4`, below `N₀`; so the bound wins on its whole stated range, but by only
`0.0044` at `N₀`. Against the coefficient-only rows (`0.98183` CHO, `0.94349` Hou–Zhao) only the
coefficient can be compared, since neither states an additive constant.

## How it is proved, and what I verified

Chain: Hou–Zhao's (5),(9),(10),(12) give, for `H ∈ mℤ` with `N ≥ 2LH`,

$$k^2 \le (N-1)+ab(k-1)+bH+\frac{a(k-1)(N-1)}{H},$$

and `bH + A/H = 2√(bA) + b(H−H*)²/H` exactly, so the `H ∈ mℤ` restriction costs only `ε`. Then three
bootstrap rounds from the repo's own finite Erdős–Turán lemma (`m = ⌈t³⌉` gives `k−1 ≤ t²+1.004t` for
`t ≥ 35`), each round reducing to a polynomial inequality in `v = t₁/t` on `[0,1]` and proved by a
**nonnegative Bernstein representation** — exact `Fraction` arithmetic throughout, with every irrational
bounded upward (`√(ab) ≤ 0.9428094912`, `√(a/b) ≤ 1.4143`, `√(1+u) ≤ 1+u/2−u²/8+u³/16`).

I re-derived the polynomial part independently (`check_bernstein_independent.py`, plain dicts of
`Fraction`, no import of the member's code): `D = (t²+γt+C)² − F` has exponents `−15…2`, `v²D(t₁/v)` is a
degree-17 polynomial in `v` whose **18 Bernstein coefficients are all ≥ 0** (minimum
`0.25000413904637` exactly with `β = γ_up`, `0.2611146164` with the cruder `β = 0.9428` used in the
reproduction line below), and the boundary is sharp — `C = 0.4482` at `t₁ = 35` makes exactly one
coefficient negative. Rounds 1, 2, 3 pass at degrees 14, 17, 17. `chain_check.py` and `replay.py` are the
member's, kept here so the whole thing reruns:

```sh
python3 replay.py ../../varlamov_certificate.json        # 12 289 inequalities, a, b, gamma
T1=35 C1=4733 C2=4486 C3=4483 python3 chain_check.py     # C = 0.4483, N0 = 1500625
python3 check_bernstein_independent.py 35 4483 9428 4486 # my independent re-derivation
python3 check_bernstein_independent.py 35 4480 9428 4486 # fails, as it must  (corrected 1 Dec 2026: 4482 passes; the true crossing is C* = 0.4481963)
```

## The two things to remember about it

1. **One external input.** The chain (G) is Hou–Zhao's Theorem 2.1 proof; neither m3 nor I re-derived it.
   What I did check is that (G) is the *right* chain: with `H* = √(a(k−1)(N−1)/b)` the `γN^{3/4}` terms
   cancel against the left side and the leftover forces `2CN^{1/2} ≤ ab√N`, i.e. `C ≤ ab/2` — so the
   constant is not an accident of an over-strong intermediate inequality.
2. **`L = 12` is load-bearing.** Truncating the certificate to any `2 ≤ L' ≤ 11` violates a covering
   inequality — their windows reach past the cut, so the truncated rows are *not* a subset of the 12,289 —
   and `L' = 3` would give `0.9422990` but is infeasible; the cheapest scaling repair worsens `γ` to
   `0.9592`. So there is no free improvement by shrinking `L`, and `L = 12` is not waste.

## FAILURE, 30 Nov: the negative control passes, and the sharpness claim is wrong

Recorded rather than silently repaired. Swarm `smx3m6grc` m4 found it; I reproduced it.

* `python3 check_bernstein_independent.py 35 4482 9428 4486` — the line above marked "fails, as it must" — **exits 0**
  and prints `0 negative coefficients out of 18` and `=> F(t) <= (t^2+g t+C)^2 for all t >= T1 : True`.
  A control that passes certifies nothing while looking like it does.
* Bisected here: `C = 0.4482` gives minimum Bernstein coefficient `+0.00942530` (passes);
  `C = 0.4480` gives `−0.49395327` with 1 negative coefficient (fails); the slope is `≈2517` per unit `C`, so the
  true crossing at `t₁ = 35`, `β = 0.9428` is `C* = 0.4481963`.
* So "the boundary is sharp — `C = 0.4482` at `t₁ = 35` makes exactly one coefficient negative" is **wrong by
  `3.7×10⁻⁶`**: it is `0.4480`, not `0.4482`, that first fails, and the documented control sits on the wrong side
  of the boundary.

**What is unaffected:** the bound. `C = 0.4483` is safe, with `1.04×10⁻⁴` of margin above `C*`, so
`h(N) ≤ N^{1/2} + 0.9428094912 N^{1/4} + 0.4483` for `N ≥ 35⁴` stands. The *sharp* value the record may quote is
`0.4481964`, not `0.4483`, and the sharpness claim must be restated with `0.4480` as the failing side.
