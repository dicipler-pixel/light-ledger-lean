import json, math
from fractions import Fraction as Fr
from pathlib import Path
import gapcurve as G

SRCP = Path('../../../results/erdos30/L2_instrument/poly')
rows = json.loads((SRCP/'moments_hi_256.json').read_text())['rows']
have = {}
for r in rows:
    have.setdefault(r['q'], {})[r['t']] = Fr(r['zero_fraction'])

bad=0; tot=0; cache={}
for q in sorted(have):
    c = G.curve(q); lam,p = G.profiles(c['T'], c['M'], c['v']); cache[q]=(c,lam,p)
    # internal identity
    for r in (1,2,3,q,2*q):
        assert c['v']*(p[r-1]-p[r]) == lam[r], ('identity', q, r)
    for t, want in sorted(have[q].items()):
        tot += 1
        if p[t*q] != want:
            bad += 1; print('MISMATCH q=%d t=%d got %s want %s' % (q,t,p[t*q],want))
print('p_r at r=tq vs project zero_fraction: %d rows, %d mismatches' % (tot,bad))
bad3=sum(1 for q,(c,lam,p) in cache.items() if lam[3]!=c['k']-2)
print('lam_3 = k-2: %d/%d q' % (len(cache)-bad3, len(cache)))
c,lam,p = cache[64]
print('q=64 p_558=%s [5/149796]  p_559=%s [1/33288]  lam_559=%s [1/72]  Gmax=%d [568]' % (
  p[558],p[559],lam[559],max(c['Ghist'])))
print('  all match:', p[558]==Fr(5,149796) and p[559]==Fr(1,33288) and lam[559]==Fr(1,72) and max(c['Ghist'])==568)
