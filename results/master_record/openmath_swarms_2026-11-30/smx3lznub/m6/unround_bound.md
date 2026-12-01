# A strict improvement below 1.88607 for every k >= 483

This note extracts more precision from the explicit Carter–O'Bryant–Tao (COT)
bound; it does not construct a new smoothing certificate.

## New bound

Let

    q = (944814/1000000)(941259/1000000)
      = 444657340413/500000000000,
    Gamma = 2 sqrt(q).

Then, for every k >= 483,

    d(k) >= k^2 - Gamma k^(3/2).

In particular, with the explicit rational constant

    gamma = 37721393/20000000 = 1.88606965,

we have Gamma < gamma < 1.88607, and hence

    d(k) >= k^2 - gamma k^(3/2)   for every k >= 483.

Numerically (only as a display, not used in the proof),
Gamma = 1.886069649642875728... .

## Exact proof

Theorem 2.3(2) of Carter, O'Bryant and Tao, *On the diameter and
distribution of Sidon sets*, arXiv:2610.36207v1, has the following
ordinary-Sidon specialization. If (upsilon,alpha,beta) is a strong
WT-triple, q=alpha beta <= 1, and

    k >= TOBe = 4(1 + upsilon sqrt(beta/alpha))^2,

then every k-element Sidon set A satisfies

    diam(A) >= k^2 - 2 sqrt(q) k^(3/2) + q k
               + sqrt(q)(1-q) sqrt(k) + q(q-2) - 1.       (1)

COT's Lemma 2.2 exhibits the strong WT-triple

    (upsilon,alpha,beta) = (10,944814/1000000,941259/1000000).

The displayed decimal constants are read as the exact rational constants in
the statement of that lemma. Define R(k) to be all the terms after
k^2-2sqrt(q)k^(3/2) in (1).

### The certificate applies at k=483

Since beta/alpha < (4991/5000)^2 (an exact integer comparison checked by
`verify_unrounding.py`), monotonicity of the threshold gives

    TOBe < 4(1 + 10*4991/5000)^2
         = 30151081/62500
         = 482.417296 < 483.

Also q<1. Thus (1) is valid for all k >= 483.

### Its discarded remainder is positive

Because 0<q<1, the term sqrt(q)(1-q)sqrt(k) is positive. For k >= 483,

    R(k) >= q k + q(q-2) - 1
          >= q(q+481) - 1
          = 106887810519709662563010569 /
            250000000000000000000000
          > 0.

Consequently (1) yields diam(A) >= k^2-Gamma k^(3/2) for every such set,
which is the first claimed bound.

### Both constants are strictly below 1.88607

Exact squaring (both sides are positive) gives

    gamma^2 - 4q = 538849/400000000000000 > 0,

so Gamma<gamma. Independently,

    (188607/100000)^2 - 4q = 330399/250000000000 > 0,

and 188607/100000 = 1.88607. Also

    188607/100000 - gamma = 7/20000000.

Therefore Gamma<gamma<1.88607, completing the proof.

## What this does and does not establish

This is a valid strict improvement of the stated large-k constant, obtained
by retaining the exact product in a published explicit certificate. It does
not improve the threshold 483, does not give the new constant for all small
k, and does not approach 1.88.

For this fixed displayed WT-triple, Gamma is also the best uniform leading
constant obtainable merely from (1): R(k)=qk+O(sqrt(k)), so
R(k)/k^(3/2)->0. No smaller fixed coefficient can be inferred from (1)
over an unbounded range of k. This is a limitation of this algebraic
extraction, not a limitation of the whole COT method or a lower bound on the
true optimal gamma.

Primary source: https://arxiv.org/html/2610.36207v1 (Lemma 2.2, Theorem
2.3(2), and the proof of the large-k corollary).
