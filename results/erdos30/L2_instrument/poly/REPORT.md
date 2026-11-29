# Exact Singer gap means and degree crossings for every Singer `q` in `(128,256]`

## Outcome

This is a finite computational result, **not** a uniform-in-$q$ proof of $\lambda_r\ge\lambda_0$. The 26 Singer parameters and all ten thresholds per parameter are complete: **260/260 rows** have exact $\lambda_{tq}$, exact $\Pr(N=0;tq)$, and an exact two-sided determination of $m^*(q,t)$. There are no undetermined cells.

The full five-column table is [exact_table.md](exact_table.md), the machine-readable table with both adjacent LP values is [results_table.csv](results_table.csv), and the $m^*$ matrix alone is [mstar_matrix.csv](mstar_matrix.csv).

## 1. Exact gap and occupancy computation

For every input row I rechecked that $D$ is a perfect difference set and that $pD=D$. The orbit $\langle p\rangle$ has exactly $3m$ elements on the unit group, where $q=p^m$. I enumerated one representative of every orbit. Since multiplication by an orbit element preserves the image and its gap/occupancy histogram, weighting each representative by $3m$ gives the full unit sum.

For a representative $u$, sort $uD$ and form its $k$ circular gaps $g_i$. For $r=tq$ and $r-1$, integer accumulation gives
$$\sum_u W_r(u),\qquad \sum_u H_r(u),\qquad W_r=\sum_i1_{\{g_i\ge r\}},\qquad H_r=\sum_i(g_i-r)_+.$$
The reported entries are
$$\lambda_r=\frac{\sum_uW_r(u)}{\varphi(v)},\qquad P_0(r)=\frac{\sum_uH_r(u)}{v\,\varphi(v)}.$$
The alternative occupancy pass records the complete integer histogram of $N_a=|uD\cap[a,a+r-1]|$. Its zero bin independently equals $P_0(r)$, and it yields exact falling moments through order 24. Every row passed
$$F_1=kr/v,\qquad F_2=r(r-1)/v,\qquad \lambda_r=v(P_0(r-1)-P_0(r)),$$
with all three identities checked in integer or rational arithmetic. No floating-point quantity is used in a table entry or certificate.

Implementation: [compute_rows.py](compute_rows.py). Exact data, occupancy histograms, and moments: [rows_all_128_256.json](rows_all_128_256.json).

## 2. Exact two-sided $m^*$ certificates

At degree $m$, let $A_{n,j}=(n)_j$ and use the primal
$$\mathrm{val}_m=1+\max\left\{F\cdot c:Ac\le-1,\ n=1,\ldots,k\right\},\qquad m^*=\min\{m:\mathrm{val}_m>0\}.$$
Degree one is direct: $c_1=-1$ gives $P(n)=1-n\le0$ and value $1-F_1=1/v>0$ at $t=1$.

For every nontrivial row the final witness at both $m^*$ and $m^*-1$ consists of $c$, an $m$-element support $B$, and a nonnegative dual vector $y$. It satisfies, exactly,
$$A_Bc=-1,\qquad A_B^Ty=F,\qquad Ac\le-1\ \text{on all }n\le k,$$
$$\mathrm{val}=1+F\cdot c=1-\sum_{n\in B}y_n.$$
These are primal feasibility plus exact LP duality, hence a proof of **global optimality**, independent of how the support was proposed. The positive value at $m^*$ and nonpositive value at $m^*-1$ prove minimality because the degree-feasible sets are nested. In particular, no odd-only sweep or omitted parity is involved.

Supports came either from exact rational primal simplex ([rational_crossings.py](rational_crossings.py)) or were re-solved and certified on the new row ([support_certify.py](support_certify.py)). An archived support was never a source of a value or sign. Final witnesses: [crossings_reused.json](crossings_reused.json).

### Independent structural audit

[audit_results.py](audit_results.py) does not import the support solver. It rebuilds every moment from the occupancy histogram, rechecks all 260 bridge/model identities, and independently checks all primal constraints, active equations, dual moment equations, signs, and objective identities. Its run printed:

```text
AUDIT PASS: 260 rows; all moments/bridges; 468 exact primal-dual optima; 26 degree-one certificates
m3 independent q=131 replay: 10/10 exact rows over all 17292 units
deviation histogram {'-2': 9, '-1': 3, '0': 245, '1': 2, '2': 1}
```

Full counts and file hashes are recorded in [audit_summary.json](audit_summary.json).

## 3. Computed $m^*$ surface

At $r=tq$:

| q | t=1 | t=2 | t=3 | t=4 | t=5 | t=6 | t=7 | t=8 | t=9 | t=10 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 131 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 20 |
| 137 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 139 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 149 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 151 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 17 |
| 157 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 163 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 15 | 17 |
| 167 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 169 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 21 |
| 173 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 17 |
| 179 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 17 |
| 181 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 191 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 18 |
| 193 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 18 |
| 197 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 199 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 18 |
| 211 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 223 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 17 |
| 227 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 229 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 233 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 239 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 241 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 243 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 251 | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 |
| 256 | 1 | 4 | 5 | 7 | 9 | 11 | 13 | 13 | 15 | 17 |

Thus $m^*=2t-1$ on 245 of 260 rows. The fifteen exact exceptions, shown as $(q,t,m^*)$, are

```text
(256,2,4)
(256,8,13)
(163,9,15), (256,9,15)
(131,10,20),
(151,10,17), (163,10,17), (169,10,21), (173,10,17),
(179,10,17), (191,10,18), (193,10,18), (199,10,18),
(223,10,17), (256,10,17)
```

The deviation histogram from $2t-1$ is exactly
$$\{-2:9,\;-1:3,\;0:245,\;+1:2,\;+2:1\}.$$
The $t=10$ column is not monotone in $q$. For example, $m^*$ is 17 at $q=151$, 21 at $q=169$, and 19 at $q=137$. These finite observations falsify simple interpolation rules; they do not supply an asymptotic law.

Three crossing examples, copied from [results_table.csv](results_table.csv):

| $(q,t)$ | exact value at $m^*-1$ | exact value at $m^*$ | $m^*$ |
|---|---|---|---:|
| $(256,2)$ | $-30227/23685480$ at degree 3 | $8044027/6087168360$ at degree 4 | 4 |
| $(163,9)$ | $-140373608357/789631339232736$ at degree 14 | $25625295821/1818371283830640$ at degree 15 | 15 |
| $(169,10)$ | $-2660832407/532752727104000$ at degree 20 | $123848369/76916174975640$ at degree 21 | 21 |

## 4. Reproduction and cross-review

Fast consistency replay from this directory:

```bash
python3 audit_results.py
python3 build_deliverables.py
```

A full Singer-data regeneration is `compute_rows.py --q Q` for each listed parameter (multiple `--q` flags are accepted), followed by the exact primal/reused-support programs above. Merely running the fast audit does not regenerate the construction data and is not represented as an independent member review.

**Other-member review completed.** m3/d6 independently enumerated **all 17,292 units** at $q=131$ with fresh standard-library gap code and no m8/project functions. Its `../m3/replay_q131_m3.py` and `replay_q131_m3.json` report 10/10 exact matches for $\lambda_r$, $P_0(r)$, and $P_0(r-1)$, with every bridge check passing. In reciprocal review, my independently written `review_m3.py` reproduced m3's corrected affine-representation/third-intersection witness; output ends `M8 RECIPROCAL REPLAY PASS`. That witness is representation-specific, not a representation-free independence theorem.

**Review still required from the owner.** The completed m3 replay covers the $q=131$ gap/probability data, not the new high-degree LP crossings or the other 25 parameters' moment computation. Before treating the whole table as cross-reviewed, the owner should freshly replay representative exact primal cells, specifically $(169,10)\mapsto21$, $(256,2)\mapsto4$, and $(163,9)\mapsto15$, plus a sample of gap rows. No other-member high-degree replay is claimed here.

## 5. Required endings

**(a) What I need from whom.** From the owner: the fresh-code replay just named, especially the high-degree $m^*$ cells, so that the strict cross-review requirement is discharged. No further calculation is needed to fill the table.

**(b) One plain sentence for the owner.** The complete finite table is now exact, but it still does not prove a lower bound that works for every $q$.

**(c) How this lane could reach the prize.** It cannot reach a uniform theorem by adding more finite rows. It supplies exact counterexamples to proposed degree laws and finite targets for any claimed bound; the uniform mean estimate still requires an analytic or structural proof.
