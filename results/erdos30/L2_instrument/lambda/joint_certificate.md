# A direct certificate for lambda_r: the joint (A,B) ladder

Member m1, swarm smx1tu16z, direction d3 ("a third route to (I), neither eff nor Var(H)"). All numbers
exact rationals; all files replay from scratch without importing any project module.

## 1. The object (corrected twice, both corrections kept)

For a fixed window length r put, for each `(u,a)`,
`A = 1[a in uD]` and `B = #{uD cap [a-r+1, a-1]}` (the r-1 slots *preceding* a).

**Then `Pr(A=1,B=0) = p_{r-1} - p_r = lambda_r / v` exactly.** Proof: `p_{r-1}-p_r` is the probability
that a void `(r-1)`-window is followed by a point of `uD`, i.e. that the *last* slot of the r-window is
occupied and the rest empty; that is `Pr(A=1,B=0)` with `A` read at the last slot, and translating `a`
turns "last slot" into the above. Verified exactly, two independent codes, four cells
(`lamcheck.py`): `(25,50) 53/15`, `(25,75) 41/30`, `(49,196) 55/63`, `(64,256) 31/36`, gap enumeration
and joint-law enumeration identical.

Two wrong versions were found and are recorded because both look right:
* `lambda_r = v*Pr(N_r=1)` is **false**: `Pr(N=1)` at `(64,559)` is `149/299592`, giving `2.069` against
  `lambda = 1/72`; the single point is not uniform in its slot (the offset weight is `1/149`, not `1/559`).
  This is exactly the warning "the window indicator at `a` is not translation invariant before averaging
  over `u`".
* using the *following* slots (`B = #{uD cap [a+1,a+r)}`) gives `7.3` against `53/15` at `(25,50)`:
  the `a`-average is not reflection invariant either.

## 2. The certificate (rigorous, 2 lines)

For polynomials `P0, R` of degree `<= m` with
`P0(B) <= 0` for `B=0..k`, `P0(B)+R(B) <= 0` for `B=1..k`, `P0(0)+R(0) = 1`:
`Q(A,B) := P0(B) + A*R(B)` satisfies `Q <= 0` everywhere except `Q(1,0) = 1`, hence

    lambda_r / v = Pr(A=1,B=0) >= E[Q] = E[P0(B)] + E[A*R(B)].

Maximising the right side is an LP in `2m+2` variables and `2k+2` constraints over the moments
`E[(B)_j]`, `E[A(B)_j]`, `j<=m` — all exactly computable. Call the optimum `value_lam(m)`; then

    lambda_r >= v * value_lam(m).

No gap cap, no telescoping, no variance. This is a direct certificate for the quantity `(I)` needs.

## 3. Why this matters: the accepted composition has a hard ceiling

The accepted route is `lambda_r >= V(m) v/(R_q - r)` with `V(m) <= p_r` and `R_q` the Fejer cap. Its
ceiling over *all* degrees is therefore `v p_r/(R_q - r)` — reachable only by a perfect ladder. Computed
exactly (`ceiling.py`, all prime powers, `t = round(c log q)`):

| c | ceiling `min ... max` | at the two largest |
|---|---|---|
| 0.5 | 0.51 (q=25) ... 1.01 (q=139) | 0.449 (q=256, t=3) |
| 1.0 | 0.20 (q=25) ... 0.0866 (q=49), 0.0905 (q=64) | 0.0245 (q=251), 0.0276 (q=256) |

So at `c=1` the ceiling **decays** with `q`: no ladder quality (`eff <= 1` of any degree) can close `(I)`
at `c=1` through the Fejer cap. Requiring `lambda_r >= 0.1` needs `eff_0 >= c_0/ceiling = 1.10` at
`(64,4)` and `1.15` at `(49,4)`: impossible. At `c=0.5` the ceiling is `0.5-1.0`, so the composition
survives there only if `eff_0` stays bounded below — precisely target A.

## 4. Measured efficiency of the lambda-ladder at the target scale

`t = round(c log q)`, exact rationals:

| (q,t) | lambda_r | m | value_lam/lambda*v | certified lambda |
|---|---|---|---|---|
| (25,2) | 53/15 = 3.533 | 3 | 0.505 | 1.783 |
|       |        | 5 | 0.981 | 3.467 |
| (25,3) | 41/30 = 1.367 | 5 | 0.579 | 0.791 |
|       |        | 7 | 1.000 | 1.367 |
| (49,4) | 55/63 = 0.873 | 7 | 0.537 | 0.469 |
|       |        | 9 | 0.973 | 0.849 |
| (64,4) | 31/36 = 0.861 | 7 | 0.250 | 0.216 |
|       |        | 8 | 0.290 | 0.249 |

Crossing degree (`value_lam > 0`): `t+1, t+2, t+3, t+3` — `O(t)`, not `O(k)`. Negative values below it
are real (no certificate), not numerical.

**Head-to-head at matched `(q,t)`** (certified lambda, exact): `3.482` vs `0.510` at `(25,2)`;
`0.861` vs `0.202` at `(25,3)`; `0.849` vs `0.0866` at `(49,4)`; `0.249` vs `0.0905` at `(64,4)`. The
lambda-ladder wins by 2.8-9.8x **and** needs a relative efficiency of only `c_0/lambda_r` (7% at
`(25,3)` for `c_0=0.1`) where the p-route needs `>100%`.

## 5. What is proved, what is measured, what is open

Proved: the identity of §1, the certificate of §2, and the ceiling of §3 (a no-go for the p-route at
`c=1`, independent of any ladder computation).
Measured exactly: the table of §4 at four cells.
Open: a uniform lower bound `value_lam(m) >= c_0/v` at `m = O(t)` for all `q` — i.e. `eff_lam >= c_0/lambda_r`,
a few-percent relative requirement. This is the sharper form of target A2.
Undetermined: every joint-ladder cell with `q >= 81`. `q=81` was run under the superseded first-slot
statistic and must be redone; `q >= 121` and `q=256` need an `O(v k log k)` joint-law algorithm (the
present one is `O(v^2)`).

## 6. Replay

```
python3 gaps.py            # Gamma_max=568, lambda_559=1/72 at q=64 (matches STATE.md)
python3 lamcheck.py 25,50 25,75 49,196 64,256   # identity, two independent codes, AGREE x4
python3 joint_run.py 25,50,6 25,75,7 49,196,9 64,256,8   # the table of section 4
python3 ceiling.py         # section 3
```
