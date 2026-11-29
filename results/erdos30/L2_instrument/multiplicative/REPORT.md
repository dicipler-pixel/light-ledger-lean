# The multiplicative side of the max-gap problem: exact return counts, and why the
# scaled-interval covering route stops at r = v/k

swarm smx1f7u04, member m2, direction d9.  Files: `ratios.py`, `ratios_rows.json`,
`identity_check.py`, `identity_check.json`, this file.  All arithmetic is integer;
no floating point is used anywhere in a claim (the `random_value` and
`mean_over_units` fields of `ratios_rows.json` are decimal readings only).

## 1. The reformulation (this is the whole point of the lane)

Let `D` be a Singer set in `Z_v`, `v=q^2+q+1`, `k=q+1`, `U=(Z/v)^*`, and let
`W_a={a,...,a+r-1}`.  Then

    Gamma(uD) >= r  <=>  uD cap W_a = empty for some a  <=>  D cap (W_a/u) = empty for some a.

So the max-gap statement is a **covering statement for the family of multiplicatively
scaled intervals** `S=(W_a/u)`.  This is the one place where the problem is genuinely
multiplicative, and every instrument in the project so far (differences, spectra,
moments) is additive.  The local quantity of that family is the **return count**

    R(rho;r) = #{ x in W_0 : rho*x mod v in W_0 },      rho in U,

and pair intersections of scaled intervals are governed by it:

    |(W_a/u) cap (W_b/u')| = #{ y in W_a : rho*y in W_b },      rho = u'/u in U.      (1)

So all second-order information about the scaled-interval family is a function of the
`R(rho; a,b)`.  (1) is an identity, not an estimate.

## 2. PROOF + exact verification: the U-average of the return count

**Theorem.** For every `v`, every `r`, with `U=(Z/v)^*`, `phi=phi(v)`, `W_0={0,...,r-1}`,
`U_y={rho in U : rho y = y}` the stabiliser of `y` and `yU` the orbit of `y`:

    sum_{rho in U} R(rho;r) = phi + sum_{y in W_0, y != 0} |U_y| * |W_0 cap yU|.

*Proof.* `sum_rho R(rho;r) = #{(rho,y) : rho in U, y in W_0, rho y in W_0}`.  `y=0`
contributes all `phi` units.  For `y != 0`, `rho |-> rho y` maps `U` onto the orbit `yU`
with every fibre of size `|U_y|`, so the number of `rho` with `rho y in W_0` is
`|U_y| * |W_0 cap yU|`.  Sum over `y`.   QED

The orbit `yU` is exactly the gcd class `{z : gcd(z,v)=gcd(y,v)}`, so everything on the
right is elementary.  **The naive form without the stabiliser factor is false**, and this
is not a technicality: `identity_check.py` checks both forms on all
`q <= 32`, `r in {q,2q,4q,q log q}` with `r<v` (69 rows) against direct enumeration of every unit:

* corrected form: **69/69 rows exact** (every `(q,r)` tested with `r < v`);
* naive form `phi + #{(x,y) in W_0^2 : x!=0, gcd(x,v)=gcd(y,v)}`: **47 of those 69 rows false**,
  e.g. `q=25, v=651, r=50`: naive `1315`, true `sum_rho R = 1709`; `q=32,v=1057,r=128`:
  naive `13105`, true `14725`.  So the failure is not an off-by-one: it is a 12% effect,
  and any argument that treats "multiplication by a unit" as free will be wrong by that
  much on non-prime `v`.  (For `v` prime, `|U_y|=1` and `|W_0 cap yU| = r-1`, giving
  exactly `sum_rho R(rho;r) = phi + (r-1)^2`.)

**Reading.** The average return count is `1 + (r-1)^2/phi = 1 + r^2/v (1+o(1))` — exactly
the value of a random map.  There is **no multiplicative concentration of an interval**:
multiplying a window by a random unit scatters it as randomly as possible.

`ratios.py` records the full picture for every Singer `q <= 128` (42 sets, 249 (q,r) rows,
`ratios_rows.json`).  The distribution of `R` over units is: `min = 1` (attained), `mean =
1 + r^2/v` up to the stabiliser correction, `max = r` attained at `rho = 1` (trivial), and
the tail is **arithmetically trivial**: the largest non-trivial values are `R(2) = ceil(r/2)`,
`R(3) = ceil(r/3)`, ... — the top values are `r` (at `rho=1`),
then about `r/2, r/2, r/3, r/4` (e.g. `q=128, r=1242`: `[1242, 621, 621, 414, 414]`;
`q=109, r=511`: `[511, 256, 256, 171, 128]`).  Concentration happens only at small
rationals, and it happens there for every `D` and every `r`; it carries no information
about the difference set.

## 3. The covering bound this family does give, computed exactly

Write `S` for the scaled intervals of length `r`; there are `phi*v` of them.

*First moment.*  `sum_S |S cap D| = sum_{a,u} sum_{d in D} 1{ud in W_a} = k r phi`.
If every `S` meets `D`, each term is `>= 1`, so `phi v <= phi k r`, i.e.

    r >= v/k = q + q/(q^2+q+1)     (2)

exactly the trivial `v/k` bound: the covering family with its first moment certifies
`Gamma_max >= q+1` and nothing more.

*Second moment.*  `sum_S |S cap D|^2 = sum_u sum_a N_a(u)^2 = phi*(r(r-1) + k r)`, using
the two exact identities `sum_a N_a = kr` and `sum_a (N_a)_2 = r(r-1)` of `poly/REPORT.md`
(1), which hold for **every** unit.  Cauchy–Schwarz across the `phi v` sets gives
`(phi k r)^2 <= phi v * phi r (r+k-1)`, i.e. `k^2 r <= v (r+k-1)`, i.e.

    (k-1) r <= (k^2-k+1)(k-1)   <=>   r <= v.                                    (3)

**So the second-moment covering argument is vacuous for every `r < v`.**  This is a
no-go of the same kind as the project's spectral and second-moment no-gos, located on the
multiplicative side: the entire second-order structure of the scaled-interval family
(which is what `R` measures, by (1)) is consistent with every scaled interval being met,
for every `r` up to `v-1`.

Same computation as a first-moment statement about *empty* intervals: the mean number of
empty scaled intervals is `phi * E_u H_r(u) = phi * v * Pr(N=0)`, so the covering route
"some interval is empty" costs a factor `v` and cannot be closed by averaging.

## 4. Verdict for the lane

1. The multiplicative side is **at the random level**: the return-count average is exactly
   `1 + r^2/v` (up to an explicit stabiliser correction, verified on 69 rows), and the
   only excess is the trivial small-rational one.  The Gumbel/log law is therefore not a
   multiplicative-concentration artefact, and it cannot be proved by exhibiting
   multiplicative concentration in intervals — there is none.
2. The covering route this lane can offer stops **provably at `r = v/k` (first moment) and
   `r = v` (second moment)**, i.e. it cannot reach `r = c q log q` for any `c>0` unless one
   goes beyond second order.  That is a clean stopping point, exact, and it costs no
   floating point.
3. A useful by-product for the record: the correction in §2 is a warning about every
   statement in which a product `x/y` with non-unit `x` or `y` is treated as a single
   unit-orbit element.  On `v=651` the error is 12%; on `v=16513` (`q=127`) it will be
   larger.

## 5. What was NOT done

* No claim about `m*`, about `B*`, about `Pr(N=0)`, or about any fraction of good units:
  those are d1, d2, d6, d3-adjacent targets and this lane deliberately does not touch them.
* The third-order structure of the scaled-interval family (triple intersections) is not
  computed.  It is the only remaining place in this lane where a positive bound could live,
  and by §3's second-moment no-go it would have to be genuinely third-order.

## 6. Replay

    python3 identity_check.py     # 69 rows: corrected identity 69/69, naive form false on 47
    python3 ratios.py             # 42 Singer sets, 249 (q,r) rows -> ratios_rows.json

Both are pure integer code, no imports from the repository, no scipy, no sympy.
`ratios.py` regenerates `ratios_rows.json`; the fields `random_value` and
`mean_over_units` are decimal readings of integers and are labelled as such.

## 7. Required endings

**(a) What I need from whom.**  I need one replay from the B lane of §2's identity on a
composite `v` with `r >` the smallest prime factor of `v` (e.g. `q=25,v=651,r=50`: true
`sum_rho R = 1709`), because that is the row where the naive form dies and it is the only
novel exact claim here.  From d2/m1: nothing else; from d1/m4: I did not touch the ladder.

**(b) One plain sentence for the owner.**  The multiplier side of the problem is completely
random-looking (on average a window is scattered by a unit exactly as a random map would
scatter it), and the covering argument that this suggests dies at second order for every
window shorter than `v`.

**(c) How this lane could reach the prize.**  It cannot: the covering route is proved
vacuous beyond `r = v ` at second order, and its first order gives only `r >= v/k`, which
is a factor `log q` short of the log law and a factor `k` short of `k^{1+delta}`.  Its
value is negative and therefore clearing: no multiplicative-concentration argument will
produce the logarithmic gap, so any proof must use third-order structure or a mechanism
outside this family.
