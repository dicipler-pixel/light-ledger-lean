# The `3/2` bound at source, and the multiplicative dual with its off-by-one fixed

Both done 30 Nov at the owner's request, before the `3/2` bound is quoted.

## 1. Bruen and Blokhuis, read at zbMATH (the papers themselves were not opened)

| what we use | source | status |
|---|---|---|
| `3(p+1)/2` for a non-trivial blocking set in `PG(2,p)`, `p` **prime**, tight | **Blokhuis, Combinatorica 14 (1994) 111–114**, Zbl 0803.05011, doi:10.1007/BF01305953 | ✓ verified from the zbMATH review (H. Brönnimann), which states the bound, the tightness, and that it settles Di Paola's 25-year-old conjecture |
| `q+√q+1` — **only when `q` is a square**, and tight there | **Bruen, SIAM J. Appl. Math. 21 (1971) 380–392**, Zbl 0252.05014, doi:10.1137/0121041 | ✓ verified from the same review, which is explicit about the square condition |
| `q+√(2q)+1` for any Desarguesian plane | **Blokhuis–Brouwer, Bull. Lond. Math. Soc. 18 (1986) 132–134**, Zbl 0563.05016, doi:10.1112/blms/18.2.132 | ✓ verified from the same review |

**Three corrections to m4's report, none of which breaks the `3/2`.**

1. **Date.** Blokhuis' paper is **1994**, not 1984.
2. **The Bruen bound `q+√q+1` requires `q` to be a square.** m4 applied it to every non-prime `q`. That is
   *safe* (the general bound below is larger, so `≥ q+√q+1` follows) but it is not what Bruen proved.
3. **The best general bound was missed.** Blokhuis–Brouwer give `q+√(2q)+1 > q+√q+1`, so `β` can be raised
   for every non-square `q`. Among the 56 `p_min = 3` cases the only non-square composite is **`q = 343 = 7³`**,
   where the correct `β` is `343+√686+1 ≈ 370.2` rather than `343+√343+1 ≈ 362.5` — a marginal improvement.

**The `3/2` survives.** For prime `q`, `M(q) ≥ (3(q+1)/2)/p_min = (q+1)/2` by Blokhuis, and
`(q+1)/2 ÷ d*/k = 3(q+1)²/(2(q²+q+1)) → 3/2`. So the bound rests on a verified citation, and the version we
quote should read: *Blokhuis (1994), `3(p+1)/2` for prime `p`; Bruen (1971) `q+√q+1` for square `q`;
Blokhuis–Brouwer (1986) `q+√(2q)+1` in general.*

## 2. The multiplicative dual: the identity is right, the window length was not

m7's reformulation is correct as an identity:
`uP ∩ [a,a+r) = ∅ ⟺ u ∉ ∪_{i<r} ∪_{p∈P} S_p(a+i)` with `S_p(t) = {u ∈ U : up ≡ t (mod d)}`. The
"off-by-one" is elsewhere: **a gap of length `r` is `r−1` consecutive empty positions**, so the window that
tests "gap ≥ r" has length **`r−1`**, not `r`. (This is the same convention m2 used correctly:
`T_d(r) = Σ_u W_{r−1}(uP)`.) The cardinality also needs the non-unit case, which is where the numeric check
went wrong:

$$|S_p(t)| \;=\; \begin{cases} \varphi(d)\big/\varphi\big(d/\gcd(p,d)\big), & \gcd(p,d) \mid t,\\[2pt] 0, & \text{otherwise.}\end{cases}$$

**Corrected statement, verified here.** For `q = 7, 13, 16, 19, 25, 31`, computing `min_a |∪_{i<r−1} ∪_p S_p(a+i)|`
from the certified sets:

$$M(q) \ge r \iff \exists a \in \mathbb{Z}/d:\ \Big|\bigcup_{i<r-1}\bigcup_{p \in P} S_p(a+i)\Big| < \varphi(d).$$

| `q` | `d` | `φ(d)` | `M` | `min_a|\cup|` at window `M−3, M−2, M−1, M` |
|---|---|---|---|---|
| 7 | 19 | 18 | 8 | 15, 15, **15**, 18 |
| 13 | 61 | 60 | 20 | 57, 57, **57**, 60 |
| 16 | 91 | 72 | 19 | 60, 60, **60**, 72 |
| 19 | 127 | 126 | 28 | 123, 123, **123**, 126 |
| 25 | 217 | 180 | 48 | 174, 174, **174**, 180 |
| 31 | 331 | 330 | 62 | 327, 327, **327**, 330 |

The union is strictly smaller than `φ(d)` exactly while the window length is `≤ M−1`, and saturates at `M`.
So the threshold sits precisely where it should, and the earlier discrepancy was the window length.

**And the route is still weak, as m7 said.** The union bound gives
`(r−1)·Σ_{p∈P} |S_p(t)| < φ(d)`; when every `p ∈ P` is a unit, `Σ_p |S_p(t)| = k`, so it yields
`r < φ(d)/k + 1`, which is *weaker* than the pigeonhole `d/k` because `φ(d) ≤ d`. So the corrected dual is a
true statement and not yet a useful one: it lives or dies on controlling the **overlaps** of the sets
`S_p(t)`, i.e. on multiplicative correlations at ratios `(a+i)/(a+i′)`. That is still the only multiplicative
attack on the problem, and it is now at least correctly stated.
