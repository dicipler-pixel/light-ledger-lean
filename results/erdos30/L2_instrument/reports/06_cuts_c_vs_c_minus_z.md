# Algebraic Sidon cuts: the exact gap pressure, and why it is not an upper-bound bridge

## Conclusion

Affine cuts of Singer, Bose–Chowla, and Ruzsa modular Sidon sets give a precise
way to **try to refute** the prize. They do not, by themselves, give an upper
bound for $F(N)$. The entire route reduces to a new lower-tail theorem about
empty arcs, at a scale far beyond the gap theorem I found in the literature.
After compression, a universal modular model remains, but it is only a
multiplicity-at-most-two difference system, not a Singer-type perfect
difference set.

I claim no solution and no general impossibility theorem for finite-geometry
methods. The proved obstruction to the proposed transfer is exact: the special
property that makes Singer/Bose–Chowla algebraically tractable is not retained
by arbitrary integer Sidon sets (or even, in general, by their compressed
multiplicity-one cuts), and a statement about these selected constructions has
no implication for an upper bound over all Sidon sets.

Throughout, an integer Sidon set means distinct positive pairwise differences,
and $F(N)$ is the largest Sidon subset of $\{0,\ldots,N-1\}$.

## 1. Empty gaps are exactly second-order excess

Let $D\subset\mathbb Z_v$ be a modular Sidon set, $k=|D|$. Multiplication by a
unit and translation preserve the modular Sidon property. If such an image has
a circular empty arc of length $g$ between consecutive marks, delete that arc
and take the other marks as integer representatives. This gives an integer
Sidon set $A\subset\{0,\ldots,N-1\}$, with

$$N=v-g,\qquad |A|=k.$$

Here $g$ counts the deleted integer positions. If $H$ is the distance between
the two consecutive marks bordering the arc, then $g=H-1$ and $N=v-H+1$.
This convention removes the off-by-one ambiguity in the construction records.

Put $\delta=k-\sqrt N$. Then $N=(k-\delta)^2$, so the exact identity is

$$\boxed{g=v-k^2+2k\delta-\delta^2}\tag{1}$$

or, equivalently,

$$k-\sqrt N=\frac{g+k^2-v}{k+\sqrt N}.\tag{2}$$

For the three standard families the non-gap term in (1) is only linear in $k$:

| family | $v$ | $k$ | $v-k^2$ |
|---|---:|---:|---:|
| Singer | $q^2+q+1$ | $q+1$ | $-q=1-k$ |
| Bose–Chowla | $q^2-1$ | $q$ | $-1$ |
| Ruzsa CRT | $p(p-1)$ | $p-1$ | $k$ |

The parameter identifications and defining modular certificates for the
finite records were rechecked directly; see §4. The three algebraic existence
theorems themselves are background, not an input to the elementary identities
(1)–(2).

### The pressure theorem

Let $(D_j,v_j,k_j)$ range over any sequence of modular Sidon sets with
$v_j-k_j^2=O(k_j)$ and $k_j\to\infty$. Choose an affine image and an empty gap
$g_j$ at every $j$, and set $N_j=v_j-g_j$.

1. **A large-gap sequence refutes the prize.** If
   $\limsup_{j\to\infty}g_j/v_j^{3/4}>0$, then on a subsequence
   $N_j\sim v_j$ and there is $c>0$ such that
   $k_j-\sqrt{N_j}\ge cN_j^{1/4}$. Since $F(N_j)\ge k_j$, this contradicts
   $F(N)=\sqrt N+O_\eta(N^\eta)$ for every $\eta<1/4$.
2. **The prize would force unusually strong gap control.** Conversely, if the
   prize is true, then $g_j=o(v_j^{3/4})$ for every such choice of affine cuts.
   In particular, this necessary condition applies to the largest gap over all
   unit dilates of every Singer, Bose–Chowla, or Ruzsa family.

**Proof.** On a subsequence with $g_j\ge c_0v_j^{3/4}$, the numerator in (2)
is $g_j+O(k_j)\ge(c_0/2)v_j^{3/4}$ eventually, while the denominator is
$O(\sqrt{v_j})$. Also $g_j=o(v_j)$ on that scale, so $N_j\sim v_j$.

For the converse, fix $\eta=1/8$. The prize gives
$k_j\le\sqrt{N_j}+C N_j^\eta$. Squaring and using $N_j\le v_j$ and
$v_j-k_j^2=O(k_j)$ first gives $N_j\sim v_j$. Since $N_j\le v_j$ and
$k_j=\sqrt{v_j}+O(1)$, one also has $\delta_j\ge-O(1)$. Now (1) yields

$$g_j=O(k_j)+O(k_jN_j^\eta)+O(N_j^{2\eta})+O(1)=o(v_j^{3/4}),$$

because $k_jN_j^{1/8}=O(v_j^{5/8})$. $\square$

There is no assertion here that $g=o(v^{3/4})$ would prove the prize: it only
makes these lower witnesses compatible with it.

### What this does to the O(1) question

If $g=o(v)$ but $g/k\to\infty$, equation (2) makes the deviation unbounded,
which would address the stronger-looking $F(N)=\sqrt N+O(1)$ question. The
present prize needs the much larger threshold $g/v^{3/4}\not\to0$. A gap
$g\asymp k\log k$, for example, is completely compatible with it.

## 2. The literature gap, read precisely

George Shakan, **A large gap in a dilate of a set**, arXiv:2004.14828, Theorem
1, proves for $A\subset\mathbb F_p$ that some unit dilate has a gap at least
$2p/|A|-2$. I read the theorem and its polynomial/Rédei-proof section in the
[arXiv primary text](https://arxiv.org/html/2004.14828). For $|A|=k\sim\sqrt p$
this is $g\ge(2+o(1))k$, hence $g/v^{3/4}=O(k^{-1/2})\to0$: it misses the
refutation threshold above by a factor of order $\sqrt k$. Even the open
question stated there of replacing $2$ by an arbitrary fixed $C$ would still
be below the present prize threshold if it produced only $g\asymp k$.

Shakan's [author's exposition](https://blog.georgeshakan.com/a-large-gap-in-a-dilate-of-a-set/)
also connects large gaps to Sidon sets. It says that primality of the modulus
is not available in the usual modular constructions and that the
general-cyclic-group form of his theorem fails for Ruzsa's construction, whose
CRT coordinate projection is surjective. I read this exposition through the
site's public WordPress record; it is not a proof and I do not use any
unstated quantitative bound from it. It does name the first obstruction to a
naïve transfer: **a prime-field line theorem cannot simply be invoked in the
composite cyclic group where the Sidon construction lives.**

What would be needed instead is not better global difference coverage. It is
a lower-tail/empty-arc theorem in a specific finite-geometry orbit, strong
enough to reach $v^{3/4}$. I found no such theorem. This is a documented gap
in my search, not a claim that none exists.

Background bibliographic references, not read in the original by me: J.
Singer, *A theorem in finite projective geometry and some applications to
number theory*, Trans. Amer. Math. Soc. 43 (1938), 377–385,
[DOI 10.1090/S0002-9947-1938-1501951-4](https://doi.org/10.1090/S0002-9947-1938-1501951-4);
R. C. Bose and S. Chowla, *Theorems in the additive theory of numbers*,
Comment. Math. Helv. 37 (1962/63), 141–147; I. Z. Ruzsa, *Solving a linear
equation in a set of integers I*, Acta Arith. 65 (1993), 259–282. The local
construction reports were my source for these citations and formulas; the
computations below independently check the concrete modular certificates.

## 3. What survives compression: an exact multiplicity-two model

The following is true for **every** integer Sidon set, not only algebraic
cuts. Let $A\subset[0,N-1]$, $k=|A|$, and let $r(d)\in\{0,1\}$ count pairs
$a<b$ with $b-a=d$. For $1\le d<N$ define

$$\rho_N(d)=\#\{(a,b)\in A^2:a-b\equiv d\pmod N\}.$$

Then the two possible integer heights are $d$ and $d-N$, hence

$$\boxed{\rho_N(d)=r(d)+r(N-d)\in\{0,1,2\}.}\tag{3}$$

Let

$$C=\#\{d:\rho_N(d)=2\},\qquad Z=\#\{d:\rho_N(d)=0\}.$$

Counting ordered off-diagonal pairs and the two values 0, 2 in (3) gives the
exact identities

$$\boxed{C-Z=k(k-1)-(N-1)},\tag{4}$$

$$\boxed{\sum_{d=1}^{N-1}\rho_N(d)^2=k(k-1)+2C},\tag{5}$$

and also $C+Z\le N-1$ and
$\sum_d(\rho_N(d)-1)^2=C+Z$. If the set is obtained by cutting a modular
Sidon set of period $v=N+g$, put $E=v-1-k(k-1)$, the number of uncovered
nonzero residues before the cut. Then (4) becomes $C-Z=g-E$. In particular
$E=0$ for Singer, $E=q-2$ for Bose–Chowla, and $E=2p-3$ for Ruzsa.

Now define the wrap excess $D_N=\sum_{d\ne0}\rho_N(d)(\rho_N(d)-1)$. Binary
multiplicity makes $D_N=2C$, and (4) gives the exact inequality

$$\boxed{k(k-1)=N-1+C-Z\le N-1+\frac{D_N}{2}.}\tag{6}$$

This is also the central bridge in m2's independently written non-kernel
report; my collision/zero formulation supplies a cross-check. It implies that
$D_N\le C_\eta N^{1/2+\eta}$ would give
$k\le\sqrt N+O_\eta(N^\eta)$. Indeed,
$k^2-N\le k-1+C_\eta N^{1/2+\eta}$, and division by
$k+\sqrt N\ge\sqrt N$ gives
$k-\sqrt N\le1+C_\eta N^\eta$. The nontrivial target is therefore **sublinear
wrap collision**, not the raw or centred second moment discussed below.
Equation (4) also shows why this target is strictly stronger than the net gap
balance: $C$ and $Z$ can both be large while $C-Z$ is small.

Three conclusions matter for proposed new instruments.

* If $k=\sqrt N+o(N^{1/4})$, then $C-Z=o(N)$. This is only a **net balance**;
  nothing in (4) forces $C$ or $Z$ to be $o(N)$. “Near-perfect difference
  set” must not be interpreted as pointwise multiplicity one without an
  additional theorem.
* If the proposed second-moment quantity $R$ is literally the global modular
  raw or centred second moment above, then $R=O(N)$ is automatic for every
  near-extremal Sidon set (and the centred moment is always below $N$). The
  raw moment is $k(k-1)+2C$, so the weaker earlier shorthand $N+O(1)$ would
  be wrong; nevertheless $R\le C_\eta N^{1+\eta}$ for a fixed $\eta>0$ is
  automatic with a fixed large enough $C_\eta$. Such an $R$ cannot, by
  itself, be a new uniformity hypothesis. This does not rule out a different
  banded or weighted $R$; its exact definition is the first thing to check.
* A uniform estimate on $D_N$ cannot be inferred from a small gap: the gap
  controls $C-Z$, whereas $D_N=2C$. Conversely, large $C$ in a supplied
  algebraic cut does not refute the prize; (6) is sufficient for an upper
  bound, not necessary for an individual non-maximal set. To use these
  examples against a proposed universal $D_N$ estimate, one must identify the
  actual extremiser or prove an additional structural consequence of
  maximality.

For an arbitrary integer Sidon $A$, (3) is the universal finite-cyclic model.
It has multiplicity at most two, not the multiplicity-one Singer/Bose–Chowla
property. Moreover $N$ need not be prime, nor have any special finite-field
form. This is the precise transfer obstruction to using their algebra directly.
An upper bound from finite geometry would therefore have to work for this
larger class, or prove a new structural theorem returning to multiplicity one.

## 4. Exact replay of the construction stress tests

`stress_verify.py` uses no floating-point operations and imports none of the
construction or minimisation code. It performed the checks listed below.

* **70 Singer and 70 Bose–Chowla records**, all prime powers $q\le256$:
  original modular differences are unique; Singer differences cover every
  nonzero residue; all unordered modular sums are unique; the displayed
  largest cyclic edge gap agrees with $N$; each integer witness has unique
  positive differences; and (3)–(5) hold at every nonzero compressed residue.
* **94 Ruzsa records**, every odd prime $3\le p\le499$: the CRT set is rebuilt
  from $p$ and the listed primitive root, its modular sum/difference
  certificates are checked, the displayed unit dilate and largest-gap cut
  reproduce the listed witness, and (3)–(5) hold.
* **588 Sidon subsets**, exhausting every subset of every ambient interval
  $\{0,\ldots,N-1\}$ for $1\le N\le10$ and retaining precisely the Sidon ones,
  all satisfy (3)–(5).

In total, 234 published project witnesses and 4,696,710 integer forward
differences passed. The run wrote `stress_summary.json`. It checked selected
witnesses and displayed gaps, **not** the earlier reports' exhaustive global
affine minimisation over every unit (or every Ruzsa primitive root). Nothing
asymptotic is inferred from the finite rows.

Two examples make the distinction in §3 concrete. The Singer $q=256$ witness
has $N=62340$, $C=11545$, $Z=8092$, $g=3453$, so $C-Z=g$, while both $C$ and
$Z$ are substantial. The Ruzsa $p=499$ witness has $N=242490$, $C=42941$,
$Z=37924$, $g=6012$, so $C-Z=g-(2p-3)=5017$. These finite examples do not
prove linear-in-$N$ asymptotics; they do disprove any blanket assertion that
the supplied near-extremal concrete cuts have only a few defective modular
residues.

Reproduce from this directory:

```bash
python3 stress_verify.py --output stress_summary.json
```

## 5. The named obstruction and the possible bridge

The useful new object here is the exact arc/excess identity, not another
construction. It identifies two distinct tasks:

1. **Lower/refutation route:** prove an empty-arc theorem for one explicit
   algebraic family with $g/v^{3/4}\not\to0$ infinitely often. The existing
   prime-field gap theorem reaches only order $v^{1/2}$.
2. **Upper route:** prove a statement valid for every multiplicity-two wrapped
   system (3), including its two-quotient boundary information. A theorem
   about perfect difference sets alone does not apply. Proving only that all
   three named families have $g=o(v^{3/4})$ would leave $F(N)$ untouched.

This is where the lane stops: the missing piece is an actual arc lower-tail
estimate for refutation, or a genuinely universal structural theorem for an
upper bound. Neither follows from the verified identities.

## (a) WHAT I NEED FROM WHOM

**m5 (Direction 2):** the exact relationship of $R$ to $D_N=2C$ in (6), not
merely to the automatic raw/centred moments; specifically, whether the banded
estimate supplies $D_M\ll_\eta N^{1/2+\eta}$ at a modulus
$M=N+O(N^{1/2+\eta})$, or whether a $C/Z$-balanced example obstructs that
conversion.

## (b) ONE PLAIN SENTENCE FOR THE OWNER

The standard algebraic Sidon sets could disprove the prize only through much
larger holes than current methods provide, and they show why colliding and
missing differences must be tracked separately rather than balanced together.

## (c) HOW THIS LANE COULD REACH THE PRIZE

It can reach the prize **only by refutation**, through a new infinite family
of affine algebraic gaps with $g/v^{3/4}\not\to0$; it cannot prove the upper
half from Singer/Bose–Chowla/Ruzsa structure alone because arbitrary integer
Sidon sets leave that class after wrapping. A universal advance would have to
control the multiplicity-two model in §3 without discarding its boundary
information; no such advance was obtained.
