# The multiplier wall as a phase-winding loop: what the frame gives, and what it does not

Written 30 Nov at the owner's suggestion: treat the multiplier dependence as a *loop* in the sense of a
functional calculus — the orbit of the projected set under the unit group — where the magnitudes are pinned
and only phases move, so the loop either winds freely or resonates. Then test the resonance idea.

## The frame, and it is exactly right about one thing

For `P = π_d(D) ⊂ ℤ/d` and a unit `u`, the dilation `P ↦ uP` permutes the Fourier magnitudes:

$$\big|\widehat{uP}(\xi)\big| \;=\; \big|\widehat P(u^{-1}\xi)\big| .$$

So **along the whole multiplier orbit the power spectrum is fixed as a multiset and only the phases wind.**
Two consequences, both real:

* every argument that uses only `|P̂|` — which is every Fejér/Delsarte-type bound this lane has used — is
  **constant on the orbit**, so no such bound can ever prove that `max_u` is large. That is why the spectral
  instruments in this lane stalled, and it is the owner's "the invariant cannot see the phase".
* the difference-set condition `λ = 1` is what *pins* the magnitudes (`|D̂(ξ)|² = q` exactly), so the sweep
  over multipliers moves the set through a fixed-magnitude family. The exclusion fixes the amplitudes and
  forces all the variation into the phases.

The isotypic decomposition is also explicit and needs no computation: the orbits of `ℤ/d` under
`(ℤ/d)^*` are indexed by the divisors `m | d`, with orbit `m` having **`φ(m)` elements** (total
`Σ_{m|d} φ(m) = d`). So "resonance" in the strict sense — a stabiliser, a phase that cannot wind — is
exactly a **proper divisor `m | d`**, and the resonant fraction of `ℤ/d` is `1 − φ(d)/d`.

## The resonance idea, tested, and it fails

If the loop's obstruction were resonance, the ratio `M(q)/(q ln q)` should drop when the orbit structure is
resonant, i.e. when `1 − φ(d)/d` is large or `d` has many divisors. Over all 56 `p_min = 3` cases:

| resonant measure | `r` against `M/(q ln q)` | `r` against `M/pred` |
|---|---|---|
| resonant fraction `1 − φ(d)/d` | **−0.13** | −0.09 |
| number of divisors of `d` | +0.14 | +0.15 |
| `ln(largest proper divisor)/ln d` | +0.27 | +0.28 |
| `ln d / ln k` | +0.63 | +0.58 |

There is **no resonance signal**. The extremes make it plain: the lowest ratio (`q = 16`, `0.428`) has
resonant fraction `0.209`, but so does one of the highest (`q = 277`, `1.035`, `0.192`); and the second
lowest (`q = 19`, `0.500`) has resonant fraction `0.008`, as does the second highest (`q = 409`, `1.002`,
`0.000`). Both ends contain both values. The phases wind freely enough that stabilisers do not matter.

So the specific picture "it hits the wall and, unable to go round, resonates" is **not** what the data
shows. What the data shows is a **free Gumbel maximum**: `M ≈ (d*/k)(ln k + ln φ(d*))` with `r = 0.99` over
all 56, i.e. the multipliers behave as if independent, and the wall is not a resonance but the *absence of a
proof that they do*.

## The cheapest concrete attack that survives the frame

Since magnitudes are pinned and phases wind freely, the only usable information is the *phase distribution
over the orbit*, and the cheapest way to get it is to average over the orbit rather than argue about
dependence. Concretely, for the count of empty `r`-windows `W_r(P) = #{a : [a, a+r) ∩ P = ∅}`:

$$\sum_{u \in U} W_r(uP) \;=\; \sum_a \#\{u : uP \cap [a,a+r) = \varnothing\},$$

and the `u`-sum is a **Ramanujan sum** `c_d(n) = Σ_{u∈U} e(nu/d)` whenever the inner count is written in
Fourier form — an object that is *exactly* computable and *bounded* by `τ(d)` (in fact
`|c_d(n)| ≤ τ(d)` always, with `c_d(n) = μ(d/(d,n))φ(d)/φ(d/(d,n))`). So the dependence between multipliers,
which is blocked for the Singer gap itself, becomes an **exact character-orthogonality computation** the
moment the statistic is written spectrally. That is the cheapest attack: it costs one Ramanujan-sum
identity, not a dependence hypothesis.

**What it would have to deliver:** `Σ_u W_r(uP) ≥ 1` at `r ≈ c(d/k) ln k` for some absolute `c > 0`. The
pigeonhole bound gives only `M ≥ d/k`, hence `M/(q ln q) ≥ 1/(3 ln q) → 0`; the observed truth is
`≥ 0.428` on the whole class and `≥ 0.607` past `q = 100`. The entire gap is the `ln k` factor.

**Not yet done, and not claimed:** the Ramanujan average has not been evaluated here. It is the concrete
next object, and it is a finite computation per `(q,d,r)` plus a uniform bound in `r`.
