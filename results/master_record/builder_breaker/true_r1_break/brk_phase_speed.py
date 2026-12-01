# SCRIPT: BRK_PHASE_SPEED
# (1) Theorem C scope: a quadratic, evenly averaged wall statistic whose phase is anchored to the RULER (absolute position),
#     not to the window. Q_abs(u) = sum_t (sum_{x in A, x in I_t} cos(2 pi x / u))^2. Product cos(x)cos(y) carries
#     cos(2 pi (x+y)/u), a SUM of positions, so Theorem C's proof (which needs phi(x-t)) does not apply.
#     Prediction: Q_abs separates the homometric pair; the window-anchored version Q_rel (cos(2 pi (x-t)/u)) does not.
# (2) Theorem D on fresh sets, r = 2..6, many u (exact integers). Fails if any mismatch.
# (3) Discrete speed limit: which steps reach ratio 1? Prediction: they are degenerate steps (E_B = 0, so the B208
#     first-order term is absent; all movement is in the sin^2 term with a 2-regular-free H, spread exactly 2).
import sys, math
from math import comb
import numpy as np
from fractions import Fraction as Fr
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *

HR = [0, 2, 7, 18, 22, 31]; HS = [0, 2, 15, 20, 24, 31]


def Q(A, u, rel):
    N = A[-1] + 1; tot = 0.0
    for t in range(-(u - 1), N):
        z = sum(math.cos(2 * math.pi * ((x - t) if rel else x) / u) for x in A if t <= x <= t + u - 1)
        tot += z * z
    return tot

sa = [u for u in range(2, 32) if abs(Q(HR, u, False) - Q(HS, u, False)) > 1e-9]
sr = [u for u in range(2, 32) if abs(Q(HR, u, True) - Q(HS, u, True)) > 1e-9]
print("(1) absolute-phase quadratic separates the homometric pair at %d of 30 u: %s" % (len(sa), sa[:12]))
print("    window-anchored quadratic separates it at %d of 30 u" % len(sr))
print("    example u=12: Q_abs(R)=%.6f Q_abs(S)=%.6f" % (Q(HR, 12, False), Q(HS, 12, False)))

# (2) Theorem D
def lhs(A, u, r):
    N = A[-1] + 1; _, a = counts(A, N, u)
    return sum(comb(int(x), r) for x in a)

def rhs(A, u, r):
    k = len(A)
    return sum((u - (A[j] - A[i])) * comb(j - i - 1, r - 2) for i in range(k) for j in range(i + 1, k) if A[j] - A[i] < u)

rng = np.random.default_rng(9); ok = tot = 0
tests = []
for p in (11, 17, 23):
    S, v = singer2(p)
    tests.append(cut_at(S, v, int(rng.integers(0, p + 1))))
rec = load_records()
tests += [rec[k] for k in (15, 22, 27, 40)]
tests += [sorted(set([0] + rng.choice(200, 25, replace=False).tolist()))]  # not Sidon: identity is for any set
for A in tests:
    N = A[-1] + 1
    for u in rng.integers(1, N + 10, 8):
        for r in range(2, 7):
            tot += 1; ok += lhs(A, int(u), r) == rhs(A, int(u), r)
print("(2) Theorem D: %d of %d exact matches (Singer cuts, records, a non-Sidon set; r = 2..6; random u incl. u > N)" % (ok, tot))

# (3) speed limit steps
def steps(A, u, s):
    A = np.asarray(sorted(A)); k = len(A); N = int(A[-1]) + 1
    idx = {int(x): i for i, x in enumerate(A)}
    H = ((np.abs(A[:, None] - A[None, :]) < s) & (A[:, None] != A[None, :])).astype(float)
    ev = np.linalg.eigvalsh(H); spread = ev[-1] - ev[0]
    prev = None; rows = []
    for t in range(-(u - 1), N):
        ins = A[(A >= t) & (A <= t + u - 1)]
        if len(ins) == 0:
            prev = None; continue
        psi = np.zeros(k); psi[[idx[int(x)] for x in ins]] = 1 / math.sqrt(len(ins))
        if prev is not None and not np.allclose(prev, psi):
            ov = min(1.0, abs(prev @ psi)); th = math.acos(ov)
            Hp = H @ prev; t0 = prev @ Hp; t1 = psi @ H @ psi
            EB = max(0.0, Hp @ Hp - t0 * t0)
            b1 = math.sin(2 * th) * math.sqrt(EB); b2 = math.sin(th) ** 2 * spread
            rows.append((abs(t1 - t0) / (b1 + b2) if b1 + b2 > 0 else 0, EB, th, abs(t1 - t0), spread, b1, b2))
        prev = psi
    return rows

allr = []
for k in [x for x in range(6, 29) if x in rec]:
    A = rec[k]; N = A[-1] + 1; u = int(round(math.sqrt(N))); s = max(2, u // 2)
    allr += steps(A, u, s)
for p in (31, 61):
    S, v = singer2(p); A = cut_at(S, v, int(np.argmax(gaps(S, v)))); N = A[-1] + 1; u = int(round(math.sqrt(N)))
    allr += steps(A, u, max(2, u // 2))
R = np.array(allr)
top = R[R[:, 0] > 0.999]
print("(3) %d steps; %d reach ratio > 0.999" % (len(R), len(top)))
if len(top):
    print("    of those: E_B = 0 in %d; theta = pi/4 in %d; spread = 2 in %d; first-order term b1 = 0 in %d"
          % ((top[:, 1] < 1e-12).sum(), (np.abs(top[:, 2] - math.pi / 4) < 1e-9).sum(), (np.abs(top[:, 4] - 2) < 1e-9).sum(), (top[:, 5] < 1e-12).sum()))
nz = R[R[:, 1] > 1e-12]
fo = nz[:, 3] / np.maximum(1e-300, nz[:, 5] + nz[:, 6])
print("    steps with E_B > 0: %d, max ratio %.3f, median %.3f; share of the bound carried by the first-order term (median) %.2f"
      % (len(nz), fo.max(), np.median(fo), float(np.median(nz[:, 5] / (nz[:, 5] + nz[:, 6])))))
print("    median theta over all steps: %.3f rad (small-step regime would be << 1)" % float(np.median(R[:, 2])))
