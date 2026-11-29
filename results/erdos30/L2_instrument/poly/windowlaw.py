"""Exact law of the r-window occupancy N = N_a(uD) for Singer difference sets.

Independent of poly/moments.py (m4): the occupancy vector is obtained from the
interval-overlap representation

    N_a = #{ y in uD : a in [y - r + 1, y] (mod v) },

so the histogram is a sweep over the 2k interval end-points, O(k log k) per (u, r);
it never runs a per-image occupancy loop.

Exact integer arithmetic throughout.  Output per (q, r):
  * joint histogram  H[n] = #{(u,a) : N_a(uD) = n},   sum_n H[n] = phi(v) * v
  * p0 = Pr_{u,a}(N = 0) = H[0]/(phi v)                  (Fraction)
  * F_j = E[(N)_j] = sum_n H[n] (n)_j / (phi v)          (Fraction)
"""

import json
import os
from fractions import Fraction
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
CONSTR = os.path.join(REPO, "results", "erdos30", "D_constructions", "constructions256.json")


def load_D(q, path=CONSTR):
    with open(path) as f:
        data = json.load(f)
    for e in data:
        if e["q"] == q:
            D = sorted(e["original_D"])
            v = e["period"]
            assert len(D) == q + 1 and v == q * q + q + 1, (len(D), v)
            return D, v
    raise KeyError("no construction for q=%r" % (q,))


def units(v):
    return [u for u in range(1, v) if gcd(u, v) == 1]


def occupancy_hist_one(pos, v, r):
    """hist[n] = #{a in Z_v : #{y in pos : a <= y <= a+r-1 (mod v)} = n}.

    Interval for mark y is [s, s+r-1] (mod v), s = (y-r+1) mod v.  Wrapping
    intervals are split into [s, v-1] and [0, s+r-1-v]; the sweep runs over the
    distinct end-points only, so the cost is O(k log k) and not O(v)."""
    k = len(pos)
    hist = [0] * (k + 1)
    delta = {}
    for y in pos:
        s = (y - r + 1) % v
        e = s + r - 1                      # inclusive end, may be >= v
        if e < v:
            delta[s] = delta.get(s, 0) + 1
            delta[e + 1] = delta.get(e + 1, 0) - 1
        else:
            delta[s] = delta.get(s, 0) + 1
            delta[v] = delta.get(v, 0) - 1
            delta[0] = delta.get(0, 0) + 1
            delta[e + 1 - v] = delta.get(e + 1 - v, 0) - 1
    cur = delta.pop(0, 0)
    start = 0
    for p in sorted(delta):
        if p < v:
            hist[cur] += p - start
            start = p
        elif start < v:
            hist[cur] += v - start
            start = v
        cur += delta[p]
    if start < v:
        hist[cur] += v - start
        start = v
    assert cur == 0, cur
    assert sum(hist) == v, (sum(hist), v)
    return hist


def fallfact(n, j):
    out = 1
    for i in range(j):
        out *= n - i
    return out


def law(q, r, order=None):
    D, v = load_D(q)
    k = q + 1
    U = units(v)
    H = [0] * (k + 1)
    for u in U:
        pos = sorted((u * d) % v for d in D)
        h = occupancy_hist_one(pos, v, r)
        for n, c in enumerate(h):
            if c:
                H[n] += c
    total = len(U) * v
    assert sum(H) == total
    if order is None:
        order = k
    F = [Fraction(1)]
    for j in range(1, order + 1):
        s = 0
        for n in range(j, k + 1):
            if H[n]:
                s += H[n] * fallfact(n, j)
        F.append(Fraction(s, total))
    return {"q": q, "v": v, "k": k, "r": r, "units": len(U), "samples": total,
            "H": H, "p0": Fraction(H[0], total), "F": F}


def check_unit_identities(q, rmax=None):
    """sum_a N_a = k r and sum_a N_a(N_a-1) = r(r-1) for every unit and every r."""
    D, v = load_D(q)
    k = q + 1
    if rmax is None:
        rmax = min(v // 2, 8 * k)
    for u in units(v):
        pos = sorted((u * d) % v for d in D)
        for r in range(1, rmax + 1):
            h = occupancy_hist_one(pos, v, r)
            s1 = sum(n * c for n, c in enumerate(h))
            s2 = sum(n * (n - 1) * c for n, c in enumerate(h))
            assert s1 == k * r, (q, u, r, s1, k * r)
            assert s2 == r * (r - 1), (q, u, r, s2, r * (r - 1))
    return True


if __name__ == "__main__":
    import sys
    q, r = int(sys.argv[1]), int(sys.argv[2])
    out = law(q, r)
    print("q=%d v=%d k=%d r=%d units=%d" % (out["q"], out["v"], out["k"], out["r"], out["units"]))
    print("histogram H[n]:", out["H"])
    print("p0 =", out["p0"])
    print("F1 =", out["F"][1], " kr/v =", Fraction(out["k"] * r, out["v"]))
    print("F2 =", out["F"][2], " r(r-1)/v =", Fraction(r * (r - 1), out["v"]))
    print("Fj[:9]:", [str(x) for x in out["F"][:9]])
