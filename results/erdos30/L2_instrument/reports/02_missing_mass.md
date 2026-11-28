# What pair-count averaging loses: an exact correction, a method floor, and a higher-order target

**Outcome.** The standard smoothing loss is not “Sidonicity is invisible to pair counts” (that is false). It is the replacement of the actual positive difference support by all positive integers. I isolate the discarded term, give the exact strength a correction must have to remove the $N^{1/4}$ term, and prove that no positive correction can be inferred from the bare binary/cardinality/modular-count relaxation. I also give two genuine Sidon sets with identical complete pair-count functions but different triple-sum data. This closes one precise no-go question, not the Sidon upper-bound problem.

## 1. Definitions and what is not lost

For $A\subset\{0,\ldots,N-1\}$, put $k=|A|$,

$$
\Delta(A)=\{a-b:a,b\in A,\ a>b\},\qquad
r(d)=\#\{(a,b)\in A^2:a-b=d\}.
$$

Then $r(0)=k$, $\sum_d r(d)=k^2$, $r(d)=r(-d)$, and $A$ is Sidon exactly when $r(d)\in\{0,1\}$ for every $d\ne0$. Consequently:

* cardinality and Sidonicity are **not** invisible to the complete function $r$;
* all coordinate linear functionals together recover $r$, so a blanket information-theoretic no-go theorem for “all linear statistics” is impossible;
* the meaningful question is which *relaxation* of $r$ a proof uses, and which constraints on realizability as $A-A$ it discards.

## 2. The exact term dropped by smoothing

Fix a finite vector-valued smoothing system with the constants $a,b$ and boundary denominator of Hou–Zhao §2. Let $C_r$ be the autocorrelation of kernel $K^{(r)}$, and define the weighted missing-difference mass

$$
M(A)=\sum_r\lambda_r\sum_{\substack{d\ge1\\d\notin\Delta(A)}}C_r(d).
$$

Since each $C_r$ is nonnegative, even, and of total mass $1$, the exact energy is

$$
\begin{aligned}
\mathcal E
&=\sum_r\lambda_r\|\mathbf1_A*K^{(r)}\|_2^2\\
&=1+\frac{a(k-1)}H-2M(A).
\end{aligned}
\tag{1}
$$

Thus Hou–Zhao's upper bound (5) is exactly $M(A)\ge0$. Their covering and Cauchy steps still give

$$
\mathcal E\ge \frac{k^2}{N+bH-1}.
\tag{2}
$$

Combining (1) and (2), without discarding $M$, yields the basic exact inequality

$$
\boxed{\quad 0\le 2M(A)\le
1+\frac{a(k-1)}H-\frac{k^2}{N+bH-1}.\quad}
\tag{3}
$$

This identifies the single quantity that any correction to this energy proof must control.

### Critical-scale asymptotics

Write

$$
\gamma=\sqrt{ab},\qquad H=\sqrt{a/b}\,N^{3/4}+O(1).
$$

If $k=\sqrt N+\delta N^{1/4}+O(1)$ for a fixed $\delta$, direct expansion of (3) gives

$$
M(A)\le(\gamma-\delta)N^{-1/4}+O(N^{-1/2}).
\tag{4}
$$

For completeness, the two leading limits in (3) are

$$
N^{1/4}\frac{a(k-1)}H\longrightarrow\gamma,
\qquad
N^{1/4}\left(1-\frac{k^2}{N+bH-1}\right)
\longrightarrow\gamma-2\delta,
$$

because $k^2-N=2\delta N^{3/4}+O(N^{1/2})$. Their sum, divided by $2$, proves (4). Nonnegativity recovers $\delta\le\gamma$.

More generally, the classical $O(N^{1/4})$ bound lets one set $\delta_N=(k-\sqrt N)/N^{1/4}=O(1)$, and (4) holds with $\delta$ replaced by $\delta_N$ and $O(N^{-1/2})$ by $o(N^{-1/4})$.

**Exact correction criterion.** If a new argument proves

$$
M(A)\ge(c_0-o(1))N^{-1/4}
\tag{5}
$$

for all relevant Sidon sets, then comparison with (4) gives

$$
k\le\sqrt N+(\gamma-c_0+o(1))N^{1/4}.
$$

So a fixed $c_0>0$ only subtracts $c_0$ from the coefficient. Making that coefficient zero requires the full asymptotic strength $c_0=\gamma$. This is not a claim that (5) is easy or true. It is the precise target that smoothing currently fails to reach.

Even $c_0=\gamma$ gives only $o(N^{1/4})$ at this one scale. The full prize, with $O_\epsilon(N^\epsilon)$ for every $\epsilon>0$, would additionally need a quantitative/rate version or a multi-scale/bootstrap argument; (4) alone does not supply that implication.

**Source status.** I read the proof of Theorem 2.1, especially equations (5) and (9)–(12), in the primary text of Hou–Zhao, [arXiv:2607.01169v3](https://arxiv.org/abs/2607.01169v3), as stored in this project. Equations (1)–(4) above are my direct algebra from that proof, not a claimed theorem from the paper.

## 3. A proved floor for the bare support/cardinality relaxation

The following construction shows exactly why reintroducing $M(A)$ does not by itself create a correction.

**Theorem (relaxed witness with no short holes).** Let $N=2P+1$ be odd and $E=k(k-1)/2\le N-1$. For every integer $0\le H\le\min(P,E)$, there is a set $\Delta_*\subset\{1,\ldots,N-1\}$ such that

1. $|\Delta_*|=E$ and $\{1,\ldots,H\}\subseteq\Delta_*$;
2. the function $r_*(0)=k$, $r_*(d)=r_*(-d)=\mathbf1_{d\in\Delta_*}$ ($d>0$) has total mass $k^2$ and obeys the Sidon binary bounds;
3. the cyclic residue multiplicities $\rho_*(t)=r_*(t)+r_*(N-t)$ lie in $\{0,1,2\}$ and have $\sum_{t=1}^{N-1}\rho_*(t)=k(k-1)$;
4. every nonnegative $C$ supported in $\{1,\ldots,H\}$ has missing mass $\sum_{d\notin\Delta_*}C(d)=0$.

**Proof.** If $E\le P$, take $\Delta_*=\{1,\ldots,E\}$. If $E>P$, take

$$
\Delta_*=\{1,\ldots,P\}\cup\{N-j:1\le j\le E-P\}.
$$

Here $E-P\le P$ because $E\le2P=N-1$, so in both cases the displayed sets have exactly $E$ elements and contain the required initial segment. The other assertions follow immediately. In particular,

$$
\sum_t\rho_*(t)=2|\Delta_*|=k(k-1).
$$

Writing $C=\#\{\rho_*=2\}$ and $Z=\#\{\rho_*=0\}$, the $\{0,1,2\}$ property also yields the exact identity

$$
C-Z=k(k-1)-(N-1),
$$

so even this global modular collision/zero count cannot exclude the witness. $\square$

**Method conclusion.** No deduction using only hypotheses 1–3 can prove a positive lower bound for missing mass: $\Delta_*$ satisfies all of them with mass zero. This applies at the smoothing scale whenever $H\le E$, as at $H\asymp N^{3/4}$, $k\asymp N^{1/2}$.

This is deliberately scoped. It does **not** include autocorrelation positive-definiteness, endpoint/diameter laws, realizability of $\Delta_*$ as $A-A$, or incidence relations among the representations. Those additional constraints may rule out $\Delta_*$; the construction proves that they, not another choice of nonnegative kernel, are where new information must enter. Nor is $\Delta_*$ claimed to be an actual Sidon difference support.

## 4. The complete pair count still loses representing-pair phase

The preceding no-go is about a relaxation. Even the complete, genuine pair-count function does not determine the original incidence configuration. A same-script, exact-integer check verifies the following example.

Set

$$
A=\{0,1,4,10,12,17\},\qquad B=\{0,1,8,11,13,17\}.
$$

Both are six-element Sidon subsets of $\{0,\ldots,17\}$, and their complete ordered functions $r$ are identical. Their common positive difference support is

$$
\{1,2,\ldots,13,16,17\}.
$$

Yet $B$ is not a translate or reflection of $A$, and their triple-sum representation functions differ. Writing $T_s(X)=\#\{x<y<z\in X:x+y+z=s\}$,

$$
T_{22}(A)=2,\quad T_{22}(B)=1;
\qquad T_{25}(A)=0,\quad T_{25}(B)=2.
$$

Thus pair-count co-occurrence data cannot encode all representing-pair phase information; a specific cubic incidence statistic already distinguishes the two sets. A successful non-kernel correction can therefore target incidence relations among representations (or higher-order moments of $\mathbf1_A$), rather than merely change the test function paired with $r$.

This example is an information statement, not an asymptotic construction and not a counterexample to the prize.

## 5. Verification and limits of this report

`verify_paircount.py` uses exact integer arithmetic only. It checks the construction in Theorem 3 on all 1,449 admissible $(N,k)$ instances with odd $N<202$, including every cyclic residue multiplicity and the $C-Z$ identity, and checks every displayed assertion about $A,B$. It ran successfully here. The theorem's proof, not that finite check, is the general result.

No asymptotic upper bound is improved here. No lower bound of the form (5) is proved. In particular this report does not assert a floor for an unrestricted class containing every valid linear constraint on $r$; its proved floor is for hypotheses 1–3 above.

## (a) WHAT I NEED FROM WHOM

**m5:** determine whether your short-additive-configuration incidence counts can prove a conditional lower bound on the exact $M(A)$ in (1), strong enough to approach (5) with $c_0=\gamma$ when $k-\sqrt N$ has a fixed positive $N^{1/4}$ coefficient; alternatively, exhibit the first incidence-level obstruction to such a bound.

## (b) ONE PLAIN SENTENCE FOR THE OWNER

The smoothing proof throws away a precisely identified “missing differences” term, and I proved that recovering anything from it requires genuinely new incidence information rather than another kernel, but no asymptotic Sidon bound has improved yet.

## (c) HOW THIS LANE COULD REACH THE PRIZE

An incidence or higher-order method would have to prove the missing-mass estimate (5) at full strength and then supply the quantitative/multi-scale extension needed for every $\epsilon$; bare linear majorization of the binary pair-count constraints cannot do it, while a claim about literally all linear statistics is too broad and false as an information statement.
