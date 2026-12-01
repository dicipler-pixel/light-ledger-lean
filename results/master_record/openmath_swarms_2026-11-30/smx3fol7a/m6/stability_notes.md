# Blocking-set stability route: exact scope and limitation

Source checked: A. Blokhuis, A. E. Brouwer, T. Szonyi, Zs. Weiner,
*On q-analogues and stability theorems*, Theorem 3.5 (survey preprint:
https://aeb.win.tue.nl/preprints/comb2010i.pdf). The verbatim statement is:

Let B be a point set in PG(2,q), q prime, with |B| <= 3(q+1)/2 - beta,
beta>0. If its number delta of 0-secants satisfies
    delta < ((2/3)(beta+1))^2/2 = 2(beta+1)^2/9,
then some line contains at least q - 2 delta/(q+1) points of B.

For S_u(r), the exact incidence identity (independently checked by d4) gives
N=nr and delta=n E_u(r), E_u(r)=sum_i (g_i-r)_+.  Thus, whenever
    nr <= 3(q+1)/2-beta and n E_u(r) < 2(beta+1)^2/9,
there is a line with at least q - 2n E_u(r)/(q+1) points of S_u(r).

Limitation: this theorem, Szonyi's size theorem, and the Sziklai interval
results discussed in the same literature all require size strictly below
3(q+1)/2. They do not apply immediately above that scale. Moreover, a
projective triangle attains the prime-plane blocking bound, and adding any
extra points to any blocking set preserves blocking. Hence size-only
blocking/stability theorems cannot distinguish S_u(r) above the 3/2 scale.
A further argument would have to rule out a projective-triangle-like minimal
blocking subset using the coset/progression structure. This route did not
produce such a structural exclusion, an epsilon, or a large-r gap-excess bound.

Replay: curl -L https://aeb.win.tue.nl/preprints/comb2010i.pdf -o scratch/stability_survey.pdf
then `pdftotext -raw scratch/stability_survey.pdf -`; Theorem 3.5 is on p.13.
