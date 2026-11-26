#!/usr/bin/env python3
"""Resolve strict positivity of negative-lambda singular stationary families.

Only exact rational Fourier--Motzkin elimination is used. An inequality is
(const, coefficients), meaning const + sum(coefficients[i]*x[i]) > 0.
"""
from fractions import Fraction as F
from collections import Counter
from verify_singular122 import unpack, rref_solve, q_direct


def choose_between(lower, upper):
    """A rational strictly between optional rational bounds."""
    if lower is not None and upper is not None:
        assert lower < upper
        return (lower + upper)/2
    if lower is not None:
        return lower + 1
    if upper is not None:
        return upper - 1
    return F(0)


def fm_solve(inequalities, variables):
    """Return a rational vector satisfying every strict inequality, or None."""
    if not variables:
        if all(c > 0 and not any(a for a in co) for c,co in inequalities):
            return []
        return None
    j = variables[0]
    rest_vars = variables[1:]
    lower = []  # affine expressions (const, coeffs on rest), x_j > expr
    upper = []  # x_j < expr
    carried = []
    for const, co in inequalities:
        assert len(co) == len(variables)
        a = co[0]
        tail = tuple(co[1:])
        if a == 0:
            carried.append((const,tail))
        else:
            # - (const + tail*x)/a is the lower or upper expression.
            expr = (-const/a, tuple(-v/a for v in tail))
            (lower if a > 0 else upper).append(expr)
    reduced = list(carried)
    for lc,lv in lower:
        for uc,uv in upper:
            # lower < upper, i.e. upper-lower > 0.
            reduced.append((uc-lc,tuple(u-l for u,l in zip(uv,lv))))
    rest = fm_solve(reduced,rest_vars)
    if rest is None:
        return None
    lo = None
    for c,co in lower:
        v = c + sum(a*x for a,x in zip(co,rest))
        lo = v if lo is None or v > lo else lo
    hi = None
    for c,co in upper:
        v = c + sum(a*x for a,x in zip(co,rest))
        hi = v if hi is None or v < hi else hi
    x0 = choose_between(lo,hi)
    return [x0]+rest


def positive_stationary(w,basis):
    ineq = []
    k = len(basis)
    for i in range(5):
        ineq.append((w[i],tuple(basis[t][i] for t in range(k))))
    ts = fm_solve(ineq,list(range(k)))
    if ts is None:
        return None
    out = [w[i]+sum(ts[t]*basis[t][i] for t in range(k)) for i in range(6)]
    assert all(x > 0 for x in out[:5])
    return out


def main(path='singular_grams_unique.txt'):
    counts = Counter()
    witness = None
    with open(path) as f:
        for line_no,line in enumerate(f,1):
            labels,g = unpack(line)
            a = [[g[i][j] for j in range(5)] + [-1] for i in range(5)]
            a.append([1]*5+[0])
            sol = rref_solve(a,[0]*5+[1])
            if sol is None:
                continue
            w,basis = sol
            if w[5] >= 0:
                continue
            counts['negative_lambda'] += 1
            z = positive_stationary(w,basis)
            if z is None:
                counts['no_positive_member'] += 1
                continue
            counts['POSITIVE_NEGATIVE_STATIONARY'] += 1
            for i in range(5):
                assert sum(g[i][j]*z[j] for j in range(5)) == z[5]
            assert sum(z[:5]) == 1
            q = q_direct(labels,z[:5])
            assert q == z[5] < 0
            if witness is None:
                witness = (labels,z,q,g,line_no)
                with open('counterexample122.txt','w') as out:
                    out.write('shape: center O; leaf A; arms O-B-C and O-D-E\n')
                    out.write('labels O,A,B,C,D,E for matrices 0,...,15:\n')
                    out.write(','.join(map(str,labels))+'\n')
                    out.write('lengths OA,OB,BC,OD,DE (sum normalized to 1):\n')
                    out.write(','.join(str(x) for x in z[:5])+'\n')
                    out.write('Q = '+str(q)+'\n')
                    out.write('lambda = '+str(z[5])+'\n')
                    out.write('Gram = '+repr(g)+'\n')
                    out.write('input line = '+str(line_no)+'\n')
                print('EXACT COUNTEREXAMPLE',witness[:3],flush=True)
    print('FINAL',dict(counts))
    if witness:
        print('counterexample122.txt written and direct Q independently checked:',witness[2])
        return 2
    print('PASS: no singular negative stationary family meets the positive orthant')
    return 0

if __name__ == '__main__':
    import sys
    raise SystemExit(main(sys.argv[1] if len(sys.argv) > 1 else 'singular_grams_unique.txt'))
