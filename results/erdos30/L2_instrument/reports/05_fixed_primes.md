# Fixed-prime sieves meet perfectly flat near-optimal Sidon sets

**Status.** A method-obstruction theorem, not an upper bound for `F(N)`.  The
result rules out a guaranteed local saving from any fixed finite collection of
prime moduli.  It does **not** rule out moduli growing with `N`, moduli chosen
from the set, or arguments using joint integer difference information.

## 1. The flatness theorem

For a finite integer Sidon set `A`, write its residue counts as
`n_r(A,m)=#{a in A : a=r (mod m)}`.

**Theorem 1.** Let `P` be any finite set of primes.  There are infinitely many
pairs `(N,A)`, with `N` tending to infinity, such that

1. `A subset {0,...,N-1}` is an integer Sidon set;
2. `k=|A|` satisfies `k < sqrt(N) < k+1/2`;
3. for **every** `p in P` and every residue `r mod p`,
   `n_r(A,p)=k/p` exactly.  The set occupies every residue class and has zero
   residue-class variance.

In particular, no assertion of the following kind is true:

> Every sufficiently large integer Sidon set of size `sqrt(N)+O(1)` has a
> constant-factor residue deficit, or a positive residue-class imbalance, at
> some prime belonging to a fixed finite collection `P`.

The stronger statement allowed to depend on `N` is not addressed by Theorem 1.

### Proof

This is a small additional observation about Ruzsa's CRT construction.  Let
`q` be prime, `k=q-1`, `N=qk`, and let `g` be a primitive root modulo `q`.
For `i=1,...,k`, choose `a_i` modulo `N` by

```
a_i = i       (mod k),
a_i = g^i     (mod q).
```

Ruzsa's Theorem 4.4 says that the unordered sums `a_i+a_j mod N` (including
`i=j`) are distinct.  For completeness, if
`a_i+a_j=a_r+a_s (mod N)`, then reduction modulo `k` gives
`i+j=r+s (mod k)`, while reduction modulo `q` gives
`g^i+g^j=g^r+g^s`.  Primitivity turns the first congruence into
`g^(i+j)=g^(r+s)`.  Hence the two field elements `g^i,g^j` and the two field
elements `g^r,g^s` have the same sum and product.  Unique factorization of the
quadratic polynomial identifies the unordered pairs, and primitivity then
identifies `{i,j}` with `{r,s}` modulo `k`.

As usual, unique unordered sums with repetition are equivalent to uniqueness
of nonzero directed differences.  Taking the representatives
`0 <= a_i < N` therefore gives an integer Sidon set: a collision of positive
integer differences would reduce to a collision of directed differences
modulo `N`.  Adding one to every representative also gives a Sidon subset of
`{1,...,N}` without changing `N`.

For the scale, `N=q(q-1)` and `k=q-1` give

```
k^2 < N = qk,
4N = 4q(q-1) < (2q-1)^2 = (2k+1)^2.
```

Thus `k < sqrt(N) < k+1/2`, exactly as claimed.

Now put `M=product_{p in P} p`.  Dirichlet's theorem supplies infinitely many
primes `q=1 (mod M)`.  For every such `q`, `p | k` for every `p in P`.
Moreover, `a_i=i (mod p)` because `p | k`.  As `i` runs over `1,...,k`, every
residue modulo `p` occurs exactly `k/p` times.  This proves all three parts,
with `N` unbounded.  QED.

A unit rescaling and a translation modulo `N` preserve the Sidon property.
If `p | k`, they also preserve exact equidistribution modulo `p`: the unit is
coprime to `p`, and translation merely relabels residue classes.  Choosing the
least nonnegative representatives after either operation does not change
those residue counts.  Thus the obstruction is not removed by taking an
optimal affine image or cyclic cut of Ruzsa's construction.

## 2. What this does to the recent combinatorial large sieve

I read the primary HTML of Croot--Mao--Pohoata--Sheffer--Yip,
arXiv:2606.17487v2, especially Lemma 2.1, Theorem 2.2, and Section 5.
Its direct Theorem 2.2 assumes one fixed `alpha<1` such that

```
|A_p| <= alpha p       for every prime p.
```

Theorem 1 makes this hypothesis fail on infinitely many Sidon sets of size
`sqrt(N)+O(1)`: for any fixed prime `p`, eventually there are such examples
with `|A_p|=p`.  Indeed, take `P={p}`, or take all primes below any fixed
bound to rule out choosing a different prime from that bound.  Therefore
Theorem 2.2 cannot be invoked as a universal first step toward Erdos 30.

Section 5 of that paper identifies its actual local inputs: squares occupying
half the residue classes, isotropic lines for a quadratic form, and splitting
of rational primes in a number field.  The identity coordinate of the full
interval supplies none of these algebraic restrictions.  Theorem 1 makes the
underlying issue quantitative: the ordinary local occupancy signal can be
exactly flat even at the optimal square-root scale.

This is a non-applicability result for that direct theorem and for fixed-prime
occupancy/entropy deficits.  It is **not** a proof that every weighted sieve in
Section 4 is equivalent to Theorem 2.2, nor that those weights cannot use some
other identity-form input.

## 3. The basic same-class collision estimate is also the wrong scale

For completeness, here is what a single modulus gives without any new input.
Put `Q_m=sum_r n_r(n_r-1)` and `k=|A|`.  Mapping an unordered pair in one
residue class to its positive difference proves

```
Q_m/2 = sum_r binom(n_r,2)
      <= #{positive differences divisible by m}
      <= floor((N-1)/m),                                      (1)
```

because each possible positive difference `mt` has at most one representation.
Cauchy--Schwarz gives `k^2 <= m(Q_m+k)`, hence

```
k^2 <= mk + 2m floor((N-1)/m) <= mk+2N.                       (2)
```

For fixed `m`, this is only `k^2 <= 2N+O(sqrt(N))`.  Perfectly flat class
counts make the Cauchy step an equality and `Q_m=k(k/m-1)`, the smallest
possible value.  At `k ~ sqrt(N)`, the left side of (1) has leading size
`N/m`, while its right side is `2N/m`.  Thus there is no hidden second-order
tightness to exploit.  Weighted combinations of (1) return to the already
closed linear pair-statistic family.

The exact obstruction is therefore not “there are no modular collisions.”
It is that **fixed-scale occupancy deficits need not exist, and the basic
fixed-modulus collision count has factor-two slack at the target scale**.
A useful modular argument must introduce scale-dependent, non-occupancy
information instead.

## 4. Sources and checks

* I. Z. Ruzsa, *Solving a linear equation in a set of integers I*, Acta
  Arithmetica 65 (1993), 259--282, Theorem 4.4 on pp. 267--268,
  [EuDML record](https://eudml.org/doc/206579) and
  [journal PDF](https://matwbn.icm.edu.pl/ksiazki/aa/aa65/aa6537.pdf).
  **Read directly**, including the CRT/primitive-root proof; independently
  replayed above.
* E. Croot, J. Mao, C. Pohoata, A. Sheffer, C. H. Yip, *A combinatorial
  large sieve for Sidon sets, distances, and norm forms*,
  [arXiv:2606.17487v2](https://arxiv.org/html/2606.17487v2) (2026).
  **Read directly** in the sections named above.  Its conclusions for squares
  and normed algebraic sets are not claimed for the full interval.
* Dirichlet's theorem on primes in arithmetic progressions is the only
  external isomorphism-free existence input in Theorem 1; the residue `1 mod M`
  is coprime to `M`.
* `verify_fixed_modulus_obstruction.py` performs integer-only sanity checks
  for every prime `3 <= q < 100` and every divisor `m` of `q-1`: CRT
  coordinates, modular sums, integer positive differences, the square-root
  bracket, all class counts, and the exact Cauchy-minimal `Q_m`.  It passed
  **159 `(q,m)` cases**.  See `verification.log`.  The script uses SymPy only
  for primality/primitive-root predicates and makes no float decisions.

No finite computation is used in the proof of Theorem 1.

## (a) WHAT I NEED FROM WHOM

`m2`: check whether any identity-form weight in Section 4 of arXiv:2606.17487v2
survives exact fixed-prime equidistribution; without that calculation, my
non-applicability statement stops at occupancy/entropy inputs and Theorem 2.2.

## (b) ONE PLAIN SENTENCE FOR THE OWNER

For any fixed list of primes, some almost optimal Sidon sets are perfectly
balanced modulo every prime on that list, so missing-or-uneven-residue sieves
lack their key input for the prize.

## (c) HOW THIS LANE COULD REACH THE PRIZE

Only an adaptive/growing-modulus collision argument could continue: it would
have to force a scale-dependent collision or algebraic deficit strong enough
to imply `k^2-N=O_eps(N^(1/2+eps))`; fixed-prime residue deficits cannot do it.
