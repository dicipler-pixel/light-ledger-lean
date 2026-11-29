#!/usr/bin/env python3
"""Brute-force verification of the Target-B numbers.  Deliberately dumb code:
unit by unit, position by position, integer counts, Fractions only at the end.
No autocorrelation, no interval algebra, no gap-excess formula in the sums.

  python3 verify.py          (~60 s)

  1. (q=64,r=559): p_558 = 5/149796, p_559 = 1/33288, lambda_559 = 1/72
     (the anchor the archive published and replayed).
  2. exact lag decomposition  Var(Y) = diagonal + overlapping + disjoint
     by direct double loops over units x (a,b), at q=7,9.
  3. C = Var(Y)/A^2 against the archive's published 0.6173, 0.09397, 3.3434.
"""
import json, math
from fractions import Fraction as Fr
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
DATA = REPO / 'results' / 'erdos30' / 'D_constructions' / 'constructions256.json'


def singer(q):
    v = q * q + q + 1
    for row in json.loads(DATA.read_text()):
        if row['q'] == q and row['period'] == v and row['size'] == q + 1:
            return sorted(row['original_D']), v
    raise SystemExit('no singer row for q=%d' % q)


def units(v):
    return [u for u in range(1, v) if math.gcd(u, v) == 1]


def dist_to_next_mark(marks, v):
    """dist[a] = 0 if a is a mark else distance to the next mark (>=1)."""
    d = [0] * (2 * v)
    m = set(marks)
    last = 2 * v
    for a in range(2 * v - 1, -1, -1):
        if (a % v) in m:
            last = a
        d[a] = last - a
    return d[:v]


def check_anchor():
    q, r = 64, 559
    D, v = singer(q)
    U = units(v)
    out = {}
    for L in (r - 1, r):
        c = 0
        for u in U:
            marks = [(u * x) % v for x in D]
            dist = dist_to_next_mark(marks, v)
            c += sum(1 for a in range(v) if dist[a] >= L)
        out[L] = Fr(c, len(U) * v)
    lam = v * (out[r - 1] - out[r])
    print('1. anchor q=64 r=559: p_558=%s (%.6f)  p_559=%s (%.6f)  lambda_559=%s'
          % (out[r - 1], float(out[r - 1]), out[r], float(out[r]), lam))
    assert out[r - 1] == Fr(5, 149796), out[r - 1]
    assert out[r] == Fr(1, 33288), out[r]
    assert lam == Fr(1, 72), lam
    print('   OK exactly 5/149796, 1/33288, 1/72.')


def check_split(q, r):
    D, v = singer(q)
    U = units(v)
    L = r - 1
    N = len(U)
    void = []
    for u in U:
        marks = [(u * x) % v for x in D]
        dist = dist_to_next_mark(marks, v)
        void.append([1 if dist[a] >= L else 0 for a in range(v)])
    PA = [sum(im[a] for im in void) for a in range(v)]        # integers / N
    Y = [sum(im) for im in void]
    Ysum = sum(Y)
    Y2 = sum(y * y for y in Y)
    A = Fr(Ysum, N)
    Var = Fr(Y2, N) - A * A
    # diagonal: sum_a P(a)(1-P(a)) = sum_a [PA(a)(N-PA(a))]/N^2
    diag = Fr(sum(PA[a] * (N - PA[a]) for a in range(v)), N * N)
    # off diagonal by direct pair enumeration
    ov_num = ov_den = dj_num = 0
    for d in range(1, v):
        num = 0
        pp = 0
        for a in range(v):
            b = (a + d) % v
            num += sum(im[a] * im[b] for im in void)          # integer count
            pp += PA[a] * PA[b]
        val = Fr(num, N) - Fr(pp, N * N)
        if d < L or d > v - L:
            ov_num += val
        else:
            dj_num += val
    ov, dj = ov_num, dj_num
    print('2. q=%d r=%d L=%d N=%d A=%s' % (q, r, L, N, A))
    print('   Var=%s  diag=%s  overlap=%s  disjoint=%s' % (Var, diag, ov, dj))
    print('   sum - Var =', diag + ov + dj - Var, '  C = %.6f' % float(Var / A ** 2))
    assert diag + ov + dj == Var, diag + ov + dj - Var
    print('   OK exact split.')


def check_C(q, r, want, tol):
    D, v = singer(q)
    L = r - 1
    Y = []
    for u in units(v):
        marks = [(u * x) % v for x in D]
        dist = dist_to_next_mark(marks, v)
        Y.append(sum(1 for a in range(v) if dist[a] >= L))
    N = len(Y)
    A = Fr(sum(Y), N)
    Var = Fr(sum(y * y for y in Y), N) - A * A
    C = Var / A ** 2
    print('3. q=%d r=%d: A=%s=%.4f  C=%.6f  (archive %s)' % (q, r, A, float(A), float(C), want))
    assert abs(float(C) - want) < tol, (float(C), want)


if __name__ == '__main__':
    check_anchor()
    print()
    check_split(7, 14)
    print()
    check_split(9, 18)
    print()
    check_C(25, 75, 0.6173, 1e-3)
    check_C(256, 768, 0.09397, 1e-4)
    check_C(256, 1536, 3.34340, 1e-4)
    print('\nALL CHECKS PASSED')
