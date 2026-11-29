# Vacancy telescoping for $\lambda_r$: an explicit reduction and exact certificate checks

**Result type: (c).** This is not an unconditional proof of the missing polynomial vacancy bound. It proves that a single lower certificate for $P_0(r)$, after amplification over a threshold interval, is enough to bound $\lambda_r$. The Fejér cutoff in §2 was found independently by m4/d3; I checked its proof and use it to state the strongest constants. The new computational contribution here is the exact replay on the project's actual degree-17 and degree-14 certificates, including an equality case.

Let $p_r=P_0(r)$, the joint unit/window vacancy probability. Thus $p_r=Z_r/(Mv)$, where $M=\varphi(v)$ and $Z_r=\sum_uH_r(u)$. All logarithms are natural.

## 1. Sum a tail, not an adjacent difference

The bridge and monotonicity give
$$\lambda_s=v(p_{s-1}-p_s),\qquad \lambda_1\ge\lambda_2\ge\cdots\ge0.$$
For integers $L\ge1$,
$$\sum_{s=r+1}^{r+L}\lambda_s=v(p_r-p_{r+L}),$$
and every one of the $L$ summands is at most $\lambda_r$. Hence
$$\boxed{\quad \lambda_r\ge\frac{v}{L}\bigl(p_r-p_{r+L}\bigr).\quad}\tag{1}$$
If $R\ge\Gamma_{\max}=\max_u\Gamma(uD)$, then $p_R=0$: an empty $R$-window forces a gap of length at least $R+1$. Therefore, for every $r<R$ and every proved lower bound $V\le p_r$ (including an exact primal-ladder certificate),
$$\boxed{\quad \lambda_r\ge\frac{v(p_r-p_R)}{R-r}
 \ge \frac{vV}{R-r}\qquad(p_R=0).\quad}\tag{2}$$
An upper certificate $U\ge p_{r+L}$ can also be inserted on the right side of (1), giving $\lambda_r\ge v(V-U)/L$ whenever $V>U$.

This removes the alleged need to estimate the difference of two nearly equal adjacent vacancy probabilities. It also disproves the categorical assertion in `fraction/bridge.md` §2.4 that no refinement of the ladder can improve the mean bound. The one-step estimate $H_r\le(v-r)W_r$ does not imply that assertion.

## 2. An explicit all-unit cutoff of order $q^{3/2}$

Define
$$T_q=\frac{\sqrt q\,v}{k+\sqrt q},\qquad
 R_q=2\lfloor T_q\rfloor+1.$$
Then every gap of every unit image is at most $R_q$.

**Proof.** Put $h=\lfloor T_q\rfloor+1$, so $R_q=2h-1$. For $E=uD$, every nonzero Fourier coefficient has squared magnitude $q$, exactly as for $D$. Let $B=[0,h-1]$ and
$$\psi=(1_B*1_{-B})/h.$$
It is nonnegative, supported in an interval of $2h-1$ residues, and satisfies $\psi(0)=1$, $\widehat\psi(n)=|\widehat{1_B}(n)|^2/h\ge0$, $\widehat\psi(0)=h$, and $\sum_n\widehat\psi(n)=v$. Fourier inversion and the triangle inequality give, at every $a$,
$$\sum_x\psi(x-a)1_E(x)
 \ge\frac{kh}{v}-\frac{\sqrt q}{v}\sum_{n\ne0}\widehat\psi(n)
 =\frac{kh-\sqrt q(v-h)}v>0,$$
since $h>T_q$. Thus every interval of $2h-1$ consecutive residues meets $E$. A gap of size at least $2h$ would contain an empty interval of $2h-1$ positions immediately after its initial mark, a contradiction. The support is unambiguous because $2h-1<v$ for every $q\ge2$ (this follows from the estimate below, and directly at $q=2$). $\square$

Moreover,
$$R_q<2\frac{\sqrt q\,v}{k}+1
 =2q^{3/2}+\frac{2\sqrt q}{q+1}+1<2q^{3/2}+2.\tag{3}$$
Consequently $p_{R_q}=0$ and (2) applies with $R=R_q$. This is stronger than the usual Erdős–Turán cutoff of order $q^{3/2}\log q$.

## 3. Explicit sufficient condition and the exact missing input

**Theorem.** Let $r_q<R_q$ and suppose that, for all $q\ge2$, a proved lower certificate satisfies
$$p_{r_q}\ge V_q\ge Aq^{-\beta},\qquad A>0.$$
Then
$$\boxed{\quad
 \lambda_{r_q}>\frac{vV_q}{2q^{3/2}+2}
 >\frac A3 q^{1/2-\beta}.\quad}\tag{4}$$
Indeed, $v>q^2$ and $q^2/(2q^{3/2}+2)>q^{1/2}/3$ for $q\ge2$. Therefore:

* if $\beta<1/2$, then $\lambda_{r_q}\to\infty$;
* if $\beta=1/2$, then $\lambda_{r_q}>A/3$ uniformly.

The cutoff hypothesis is also fully explicit at the target rounding. First, $R_q>q^{3/2}$ for every $q\ge2$. Indeed, $R_q>2T_q-1$, and the required inequality $2T_q-1>q^{3/2}$ is equivalent to
$$q^2+q+1>q^{3/2}+q^{1/2}+q^{-1/2},$$
which is direct at $q=2,3$ and follows for $q\ge4$ from $q^2\ge2q^{3/2}$. Next, for $q\ge3$,
$$q^{3/2}-\tfrac12q\log q\ge1,$$
because the left side is increasing and is already greater than $3.5$ at $q=3$. Thus, for every fixed $c\le1/2$ and every $q\ge3$,
$$r_q=\left\lceil cq\log q\right\rceil\le q^{3/2}<R_q.$$

Consequently, at these explicit rounded thresholds, a uniform model-order vacancy estimate $p_{r_q}\ge A_cq^{-c}$ gives (4) for **every $q\ge3$**: a diverging mean when $c<1/2$, and $\lambda_{r_q}>A_c/3$ when $c=1/2$. No random-subset approximation is assumed in these implications.

**What remains for $c>1/2$.** The explicit $O(q^{3/2})$ cutoff does not amplify a $q^{-c}$ vacancy enough. By (1), it would suffice to prove, for some fixed $A,\theta,B>0$,
$$p_{r_q}\ge Aq^{-c},\qquad p_{r_q+L_q}\le(1-\theta)p_{r_q},
 \qquad L_q\le Bq,$$
which yields $\lambda_{r_q}\ge(A\theta/B+o(1))q^{1-c}$. Alternatively, a cutoff $\Gamma_{\max}=O(q\log q)$ would make (2) sufficient at every fixed $c<1$. Neither this local-decay/cutoff input nor the polynomial vacancy estimate itself is proved here.

## 4. Exact amplification of the project's existing certificates

Run from this directory:
```bash
python3 replay_telescoping.py --out replay_output.json
```
The script uses only integers and `Fraction`, independently enumerates every unit image from `constructions256.json`, recomputes all gaps and $\Gamma_{\max}$, reads the archived rational certificate values, verifies $Z_{r-1}-Z_r=\sum_uW_r(u)$, and checks every displayed inequality. Exact output:

| $(q,r)$ | $v$ | recomputed $R=\Gamma_{\max}$ | archived $V\le p_r$ | amplified bound $vV/(R-r)$ | true $\lambda_r$ |
|---|---:|---:|---:|---:|---:|
| $(64,559)$ | 4161 | 568 | $179365/6554773368$ | $179365/14177592\approx0.0126513021393$ | $1/72$ |
| $(128,1152)$ | 16513 | 1438 | $3860935891/324582124636224$ | $3860935891/5621660972928\approx0.0006867962884$ | $1/21$ |

The amplifications over quoting the certificate alone are $1387/3=462.333\ldots$ and $16513/286=57.737762\ldots$. The old certificate-only values are respectively about $2.7364\times10^{-5}$ and $1.1895\times10^{-5}$.

At $q=64$, independent enumeration also gives
$$p_{559}=1/33288,\qquad p_{568}=0.$$
Since $33288=8\cdot4161$, using the true $p_{559}$ in (2) gives
$$\frac{4161}{568-559}\cdot\frac1{33288}=\frac1{72}=\lambda_{559}.$$
So the tail-secant inequality is **exact** in this example; the small remaining gap in the table comes only from the archived polynomial lower certificate. At $q=128$ the script recomputes
$$p_{1151}=1499/5548368,\qquad p_{1152}=1483/5548368,\qquad p_{1438}=0,$$
with the integer bridge check $Z_{1151}-Z_{1152}=672=\sum_uW_{1152}(u)$. These finite checks are not used in the asymptotic theorem.

## 5. Cross-review and closeout

I independently reviewed m5/d5's secant identity and its patternwise negative-dependence counterexample. `review_m5.py` directly enumerates the six listed $q=4$ witnesses, obtains the hypergeometric total $36/19$ and ratio $19/6$, and checks the secant identity at $q=64$; it ends `ALL INDEPENDENT M5 CHECKS PASSED`. I also checked the Fejér proof in m4/d3 `SOLUTION.md` §§2–4.

**Independent replay by m5/d5.** Using new code with no imports from this directory, m5 ran
```bash
cd .ultramath/smx1ia8oo/m5 && python3 review_m7.py
```
which ended `ALL RECIPROCAL M7 REPLAYS PASSED`. It independently recomputed all gaps, vacancy fractions, and true means in §4, checked both integer bridges, and obtained exactly the sharper bounds $179365/14177592$ and $3860935891/5621660972928$; at $q=64$ it also confirmed that the bound using true $p_{559}$ equals $1/72$. Its reviewer file is `.ultramath/smx1ia8oo/m5/review_m7.py`.

**(a) Needed from whom.** The independent replay is complete. To reach an unconditional result, the occupancy/field lane must prove the polynomial vacancy lower bound (or local decay) stated in §3.

**(b) Plain sentence for the owner.** A lower bound on empty-window probability can be amplified by summing over later thresholds, so it can yield a much stronger lower bound on the mean number of long gaps than the old one-step comparison suggested.

**(c) Route to the prize.** A uniform vacancy estimate with exponent at most $1/2$ now suffices for the mean; proving the $O(q)$ local-decay condition would extend the same argument to every $c<1$. Together with the variance hypothesis (II), either would give the Paley–Zygmund probability bound. Without that missing input, this remains a rigorous conditional reduction, not a uniform Singer theorem.
