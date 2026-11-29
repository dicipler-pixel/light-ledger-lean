#!/usr/bin/env python3
"""Check m1's identity  B* = rho - 1 + 2 P(W^s = W)  (rho = Var(W)/lambda) exactly,
and measure how far B* is from the Fano deficit 1 - rho over the q<=81 surface.

Algebra behind the equivalence (so the two forms are ONE statement):
with D = W^s - W >= 0 on the comonotone coupling, E D = rho, and
  E[(D-1)_+] = sum_{j>=2} P(D>=j) = rho - P(D>=1) = rho - 1 + P(D=0),
hence  1 - rho + 2 E[(D-1)_+] = rho - 1 + 2 P(D=0).
"""
import json, math
from bisect import bisect_left
from fractions import Fraction
from pathlib import Path

SRC = Path('../../../results/erdos30/D_constructions/constructions256.json')
REF = Path('../../../results/erdos30/L2_instrument/stein/stein_gaps_results.json')


def intervals(pmf):
    out, lo = [], Fraction(0)
    for w in sorted(pmf):
        out.append((lo, lo + pmf[w], w))
        lo += pmf[w]
    return out


def main():
    cons = {r['q']: r for r in json.loads(SRC.read_text()) if r['construction'].startswith('Singer')}
    ref = json.loads(REF.read_text())['rows']
    byq = {}
    for row in ref:
        byq.setdefault(row['q'], []).append(row['r'])
    tot = ident = dev0 = 0
    worst = Fraction(0)
    worstrow = None
    for q in sorted(byq):
        row = cons[q]
        v, k, D0 = row['period'], row['size'], row['original_D']
        per_unit = []
        for u in range(1, v):
            if math.gcd(u, v) != 1:
                continue
            E = sorted((u * d) % v for d in D0)
            per_unit.append(sorted((E[(i + 1) % k] - E[i]) % v for i in range(k)))
        n = len(per_unit)
        for r in sorted(set(byq[q])):
            counts = {}
            for g in per_unit:
                w = k - bisect_left(g, r)
                counts[w] = counts.get(w, 0) + 1
            lam = Fraction(sum(w * c for w, c in counts.items()), n)
            if lam == 0:
                continue
            tot += 1
            var = Fraction(sum(w * w * c for w, c in counts.items()), n) - lam ** 2
            rho = var / lam
            B = Fraction(0)
            for j in range(0, k + 3):
                cdf = Fraction(sum(c for w, c in counts.items() if w <= j - 1), n)
                sb = Fraction(sum(w * c for w, c in counts.items() if w <= j), n) / lam
                B += abs(cdf - sb)
            pW = {w: Fraction(c, n) for w, c in counts.items()}
            ps = {w: Fraction(w * c, n) / lam for w, c in counts.items()}
            J = Fraction(0)                      # P(W^s = W), comonotone coupling
            for a0, a1, av in intervals(pW):
                for b0, b1, bv in intervals(ps):
                    ov = min(a1, b1) - max(a0, b0)
                    if ov > 0 and av == bv:
                        J += ov
            ident += (B == rho - 1 + 2 * J)
            dev = abs(B - (1 - rho))
            dev0 += (dev == 0)
            if dev > worst:
                worst, worstrow = dev, (q, r)
        print('q=%-4d rows %-4d  identity ok %d  exact Fano %d' % (q, tot, ident, dev0), flush=True)
    print('rows(lambda>0) %d ; identity B*=rho-1+2P(W^s=W) holds in %d' % (tot, ident))
    print('B* == 1-rho exactly in %d rows; max |B*-(1-rho)| = %s (%s)' % (
        dev0, worst, float(worst)), worstrow)


if __name__ == '__main__':
    main()
