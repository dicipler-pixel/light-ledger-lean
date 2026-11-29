#!/usr/bin/env python3
"""Is B* = 1 - Var(W_r)/lambda_r exact?  Check on all Singer rows and all model rows.

Equivalent condition (proved in the report): in the comonotone coupling of W_r and its
size-bias, W^s - W in {0,1} a.s., i.e.  P(W^s > w) <= P(W >= w) for all w >= 0.
"""
import json
from fractions import Fraction as F
R = json.load(open('b1_rows_256.json'))['rows']
nz = [r for r in R if r['lambda'] is not None]
bad, worst, worstrow = [], F(0), None
for r in nz:
    lam = F(r['lambda']); V = F(r['Var_W']); B = F(r['B_star'])
    dev = B - (1 - V/lam)
    if dev != 0:
        bad.append((r['q'], r['r'], float(dev)))
    if abs(dev) > abs(worst):
        worst, worstrow = dev, (r['q'], r['r'], float(lam), float(V/lam), float(B))
print('Singer rows with lambda>0:', len(nz))
print('rows where B* != 1 - Var/lambda exactly:', len(bad))
print('largest |deviation|:', worst, 'at', worstrow)
if bad:
    bad.sort(key=lambda t: -abs(t[2]))
    print('worst 12 deviations (q, r, dev):', bad[:12])
    print('deviation > 1e-6 count:', sum(1 for t in bad if abs(t[2]) > 1e-6))
# same for the model
badm, worstm, wrow = [], F(0), None
for r in R:
    if 'model' not in r: continue
    m = r['model']
    if m.get('lambda_') is None: continue
    lam = F(m['lambda_']); V = F(m['Var_W']); B = F(m['B_star'])
    dev = B - (1 - V/lam)
    if dev != 0: badm.append((r['q'], r['r'], float(dev)))
    if abs(dev) > abs(worstm): worstm, wrow = dev, (r['q'], r['r'])
print()
print('model rows with lambda>0:', sum(1 for r in R if 'model' in r and r['model'].get('lambda_') is not None))
print('model rows where B* != 1 - Var/lambda exactly:', len(badm), ' worst', worstm, wrow)
# and the raw condition  P(W^s > w) <= P(W >= w)
def cond_ok(counts, total):
    sw = sum(int(w)*int(n) for w, n in counts.items())
    out = []
    for w in range(0, max(int(x) for x in counts) + 1):
        lhs = F(sum(int(u)*int(n) for u, n in counts.items() if int(u) > w), sw)
        rhs = F(sum(int(n) for u, n in counts.items() if int(u) >= w), total)
        out.append(lhs <= rhs)
    return all(out)
nf = 0
for r in nz:
    if not cond_ok(r['W_counts'], r['units']): nf += 1
print('Singer rows violating  P(W^s>w) <= P(W>=w):', nf, 'of', len(nz))
