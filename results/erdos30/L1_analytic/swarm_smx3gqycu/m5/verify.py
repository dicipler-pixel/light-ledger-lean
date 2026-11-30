"""Independent verification of a certificate, recomputed from scratch.

Reads a dict with  m, L, R, kernels (strings), lam (strings), w (strings), z (strings),
and checks, with Fraction arithmetic only:
  (a) kernels symmetric, nonnegative, sum 1 ; lam > 0, sum 1
  (b) every covering row q in [0,N], in the ORIGINAL form
        sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1 ,   w^r_j := 1 for j >= N
  (c) z >= 0 and the dual value  z.d - (1/4) sum_r lam_r ||z*p^r||^2
      equals  sum_r lam_r ||w^r||^2 , which proves S = that value
  (d) recomputes P, a = m P, b = 1 + 2(S-N)/m, ab = P (m + 2S - 2N)
"""
from fractions import Fraction as F


def verify(cert, quiet=False):
    m = int(cert['m'])
    L = int(cert['L'])
    N = L * m
    R = int(cert['R'])
    ks = [[F(x) for x in k] for k in cert['kernels']]
    lam = [F(x) for x in cert['lam']]
    w = [F(x) for x in cert['w']]
    z = [F(x) for x in cert['z']]
    ok = True
    msgs = []
    # (a)
    for r, p in enumerate(ks):
        if len(p) != m:
            ok = False; msgs.append(f"kernel {r} length")
        if sum(p) != 1:
            ok = False; msgs.append(f"kernel {r} not summing to 1")
        if any(x < 0 for x in p):
            ok = False; msgs.append(f"kernel {r} negative entry")
        if any(p[i] != p[m - 1 - i] for i in range(m)):
            ok = False; msgs.append(f"kernel {r} not symmetric")
    if sum(lam) != 1 or any(l <= 0 for l in lam):
        ok = False; msgs.append("weights")
    # (b) covering in the original form
    worst = None
    for q in range(N + 1):
        tot = F(0)
        for r in range(R):
            for i in range(m):
                j = q + i
                val = w[r * N + j] if j < N else F(1)
                tot += lam[r] * ks[r][i] * val
        e = tot - 1
        if worst is None or e < worst[0]:
            worst = (e, q)
    if worst[0] < 0:
        ok = False; msgs.append(f"covering violated at q={worst[1]} by {float(worst[0])}")
    # (c) primal and dual values
    pv = sum(lam[r] * sum(w[r * N + j] ** 2 for j in range(N)) for r in range(R))
    if any(v < 0 for v in z):
        ok = False; msgs.append("z negative")
    zd = F(0)
    quad = F(0)
    for r in range(R):
        p = ks[r]
        for j in range(N):
            t = F(0)
            for i in range(m):
                q = j - i
                if 0 <= q <= N:
                    t += z[q] * p[i]
            quad += lam[r] * t * t
            # zd term accumulated separately below
    for q in range(N + 1):
        c = F(0)
        for r in range(R):
            for i in range(m):
                if q + i >= N:
                    c += lam[r] * ks[r][i]
        zd += z[q] * (1 - c)
    dv = zd - quad / 4
    if dv != pv:
        ok = False; msgs.append(f"dual {float(dv)} != primal {float(pv)}")
    # (d)
    S = pv
    P = sum(lam[r] * sum(x * x for x in ks[r]) for r in range(R))
    a = m * P
    b = 1 + 2 * (S - N) / m
    ab = a * b
    if ab != P * (m + 2 * S - 2 * N):
        ok = False; msgs.append("ab inconsistency")
    if not quiet:
        print(f"m={m} L={L} R={R}: S={float(S):.8f} P={float(P):.8f} a={float(a):.6f} "
              f"b={float(b):.6f} ab={float(ab):.10f} (8/9={float(F(8,9)):.10f}) "
              f"ab>=8/9:{ab >= F(8,9)}")
        print(f"   covering min slack = {float(worst[0]):.3e} at q={worst[1]}; "
              f"dual==primal: {dv == pv}; z>=0: {all(v >= 0 for v in z)}")
        if msgs:
            print("   PROBLEMS:", msgs)
    return ok, dict(S=S, P=P, a=a, b=b, ab=ab, slack=worst[0])
