# The moment hierarchy, solved: what the polynomial degree actually costs

**Status of this note.** The duality in §1 is proved. The law in §3 is measured, exactly, on every
row of the saved moment table — 91 decidable rows, zero mismatches — and is not proved. §5 says what
would make it a theorem. Written 29 Nov, while swarm `smx1f7u04` runs on the consequences.

## 1. The certificate has an exact dual, and it is a mass problem

The test of `REPORT.md`: for any `P` with `P(0) = 1` and `P(n) ≤ 0` on `n = 1,2,…,`
`Pr(N=0) ≥ E[P(N)]`. In the falling-factorial basis `P(x) = 1 + Σ_j c_j (x)_j` (so `P(0) = 1`
automatically) this is the linear program

$$\max\ c\cdot F \quad\text{s.t.}\quad \sum_j c_j (n)_j \le -1 \quad (n = 1,\dots,k), \qquad F_j = E[(N)_j].$$

**PROOF of the dual.** For any measure `y ≥ 0` on `{1,…,k}` with `Σ_n y_n (n)_j = F_j` for `1 ≤ j ≤ m`,
`Σ_n y_n P(n) = Σ_n y_n + Σ_j c_j F_j`. Since `P(n) ≤ 0` on that support, the left side is `≤ 0`, so
`c·F ≤ −Σ_n y_n`. Hence `1 + max c·F = 1 − max{Σ_n y_n}`, and the maximum is attained:

$$\boxed{\ \text{certificate value} \;=\; 1 \;-\; \max\Big\{\textstyle\sum_n y_n \;:\; y\ge0 \text{ on } \{1..k\},\ \sum_n y_n (n)_j = F_j,\ j\le m\Big\}.\ }$$

So the best lower bound on `Pr(N=0)` obtainable from moments of order `≤ m` is **one minus the largest
total mass of a nonnegative measure on `{1,…,k}` that matches those moments**. Equivalently: the
worst case consistent with the moments puts as much mass as possible away from zero, and the bound is
what is left over. `m` is the number of moment constraints on the adversary.

Consequences, all immediate:
* the value is **nondecreasing** in `m` (more constraints, smaller feasible set);
* it equals `Pr(N=0)` exactly once `m` reaches the number of distinct values of `N` minus one, and no
  certificate can exist at any degree if `Pr(N=0) = 0`;
* **m⁎(q,r) = min{ m : the maximum mass is < 1 }** is the right measure of the method's cost. "The LP
  stops certifying" is not a wall that can be hit once and reported — the ladder always resumes.

The dual is not just bookkeeping: it is the computable certificate. At degree `m⁎ − 1` the maximiser `y`
*is* the proof that no degree-`(m⁎−1)` polynomial can work, and at degree `m⁎` the optimum `c` is the
proof that one does. Both are exact rationals.

## 2. Exact two-sided certificates

`degree_ladder.py` reads a saved moment row, solves the float LP only to find the support, then solves
the linear system over that support in `Fraction`s and **rechecks every equation exactly**. Two rows,
values quoted from the run:

| `q` | `r` | `k` | `m` | exact max mass | exact certificate value |
|---:|---:|---:|---:|---|---|
| 25 | 125 | 26 | 8 | `3433201/3427515 = 1.001659` | `−5686/3427515` (no certificate) |
| 25 | 125 | 26 | 9 | `2046629/2050650 = 0.998039` | `+4021/2050650` (certificate) |
| 25 | 50 | 26 | 2 | `5225/2821 = 1.852180` | `−2404/2821` |
| 25 | 50 | 26 | 3 | `7481/7812 = 0.957629` | `+331/7812` |
| 25 | 50 | 26 | 7 | `1219/1395 = 0.873835` | `176/1395 = Pr(N=0)` exactly |

At `(q,r) = (25,50)` the value reaches the true zero fraction exactly at degree 7, which is the number
of distinct values of `N` minus one — the predicted saturation point. So the certificate is *complete*:
it loses nothing but the degree.

## 3. The measured law: the degree costs `2r/q − 1`, and nothing else

Run `python3 degree_ladder.py --out ladder_all.json` (≈3 s over 101 saved rows, `q` from 3 to 81,
`t = 1..5`). Then compare `m⁎` with `2t − 1` where `r = tq`:

* **91 rows decided, all 91 with `m⁎ = 2t − 1`.** No mismatch anywhere.
* 5 rows undecided because the required degree exceeds the saved moment order (all at `t ≥ 5`, where
  the table stops at order 10 or 6).
* 5 rows with `Pr(N=0) = 0` (the window is longer than the largest gap of the set), where the value
  correctly never turns positive — e.g. `q = 16, r = 80`: mass `= 1` exactly at `m = 9`.

Since `E N = kr/v = t − t/v`, `2t − 1 = ⌈2 E N⌉ − 1` for every `t ≥ 1`, so equivalently

$$m^\*(q,r) \;=\; \big\lceil 2\,E N\big\rceil - 1 \;=\; 2\,\frac{r}{q} - 1 ,$$

**independent of `q`** across two orders of magnitude of `v`. At the window the prize actually needs,
`r = c q log q`, this reads `m⁎ = 2c log q − 1`.

**So the previous lane's "the LP stops certifying at degree ten" was the moment table's ceiling, not the
method's.** The degree cost is logarithmic in `k`, not linear: at `k = 40,000` a certificate for a
window `r = c q log q` would need degree `≈ 2c·10.6`, i.e. about 20 to 30, not 40,000.

## 4. The law is not generic to Poisson-like laws

A first guess is that `m⁎ ≈ 2 E N` is just what a Poisson-ish occupancy costs. A crude check says no:
for the model `F_j = λ^j` (the Poisson's own falling moments) on support `{1,…,200}`, the float LP gives
`m⁎ = 1, 2, 3, 3, 5, 5` at `λ = 0.5, 1, 1.5, 2, 2.5, 3`, against the predicted `0, 1, 2, 3, 4, 5` — it
agrees only at integer `λ`, and the mass falls only to about `0.95` at `λ = 2.5` rather than crossing
near `m = 4`. **Caveat: this model check is floating point with a dynamic range of `λ^13`, and the LP
fails numerically at `λ ≥ 3.5`.** It is a warning that the law is a property of the planar-difference-set
occupancy, not of the mean alone — not a result.

## 5. What is open, exactly

1. **Prove the law.** `m⁎ = 2r/q − 1` for every Singer `q` and every `r` with `Pr(N=0) > 0`. The
   statement is now a pure linear-programming statement about one explicit family of moment vectors,
   and the evidence is 91 exact points with no exception. A proof would presumably identify the
   extremal measure: at the critical degree it must place mass exactly on the point where the falling
   moments stop being distinguishable.
2. **A uniform-in-`q` certificate at the target window.** The dual says the only thing needed is
   `max mass < 1` at degree `m = ⌈2c log q⌉ − 1`. That needs the `F_j` for `j ≤ 2c log q` in closed form,
   or at least one-sided bounds good enough to keep the maximum mass below 1. **This, not the degree,
   is now the missing quantity.**
3. The certificate value at `m = m⁎` is *tiny* (`4021/2050650 ≈ 0.00196` at `q = 25, r = 125`). A
   positive value is existence, not strength: a uniform proof at the target window must also survive
   the sharpness, and the value grows with degree above `m⁎` (at `q=25, r=50`: `331/7812` at `m=3`,
   `176/1395` at `m=7`, a factor 3.3).
