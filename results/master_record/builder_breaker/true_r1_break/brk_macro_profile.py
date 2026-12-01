# SCRIPT: BRK_MACRO_PROFILE
# Carter-O'Bryant-Tao section 7.2 is about the MACROSCOPIC density profile (denser near the ends than in the middle),
# while the builder's END MASS probes only the first and last ~N^(1/4) marks. Measure the macroscopic profile:
# share of marks in the outer 10% at each end (expected 0.20 for a flat profile) and in the outer 25% (expected 0.50).
# Compare records, exact optima, Singer cut at the largest gap, and shortest k'-windows of Singer dilates.
# Fails 'records are denser at their ends (macroscopically)' if their outer shares sit at or below the flat values.
import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *
def prof(A):
    A = np.asarray(A); L = A[-1]
    return ((A <= 0.1 * L) | (A >= 0.9 * L)).mean(), ((A <= 0.25 * L) | (A >= 0.75 * L)).mean()
rec = load_records()
for lab, ks in (("optima 6-28", [k for k in range(6, 29) if k in rec]), ("records 29-300", [k for k in rec if 29 <= k <= 300]), ("records 301-3999", [k for k in rec if k > 300])):
    P = np.array([prof(rec[k]) for k in ks])
    print("%-17s n=%3d outer10%% share mean %.3f (min %.3f max %.3f) | outer25%% mean %.3f" % (lab, len(ks), P[:, 0].mean(), P[:, 0].min(), P[:, 0].max(), P[:, 1].mean()))
rng = np.random.default_rng(4)
for p in (61, 101):
    S, v = singer2(p); units = [l for l in range(1, v) if math.gcd(l, v) == 1]; rng.shuffle(units)
    a, b = [], []
    for lam in units[:300]:
        D = sorted(lam * x % v for x in S)
        a.append(prof(cut_at(D, v, int(np.argmax(gaps(D, v))))))
        kp = int(round(0.8 * (p + 1))); D2 = np.array(D + [x + v for x in D])
        sp = D2[kp - 1:kp - 1 + len(D)] - D2[:len(D)]; i0 = int(np.argmin(sp))
        b.append(prof((D2[i0:i0 + kp] - D2[i0]).tolist()))
    a = np.array(a); b = np.array(b)
    print("Singer q=%d largest-gap cut: outer10%% %.3f outer25%% %.3f | shortest 0.8k window: outer10%% %.3f outer25%% %.3f" % (p, a[:, 0].mean(), a[:, 1].mean(), b[:, 0].mean(), b[:, 1].mean()))
# endpoint correction: the two end marks always sit in the outer band; use the k-2 interior marks only
def prof_int(A):
    A = np.asarray(A)[1:-1]; L = A.max() + 0  # placeholder
    return None
for lab, ks in (("optima 6-28", [k for k in range(6, 29) if k in rec]), ("records 29-300", [k for k in rec if 29 <= k <= 300]), ("records 301-3999", [k for k in rec if k > 300])):
    vals = []
    for k in ks:
        A = np.asarray(rec[k]); L = A[-1]; I = A[1:-1]
        vals.append(((I <= 0.1 * L) | (I >= 0.9 * L)).mean())
    print("interior marks only, %-17s outer10%% share mean %.3f (flat 0.200)" % (lab, np.mean(vals)))
# same correction on all near-optimal rulers of k = 9, 10, 11 (population) versus their optimum
import json
for k in (9, 10, 11):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k)); G = min(r[-1] for r in R)
    f = lambda A: (((np.asarray(A[1:-1]) <= 0.1 * A[-1]) | (np.asarray(A[1:-1]) >= 0.9 * A[-1])).mean())
    print("k=%d interior outer10%%: optimum %.3f, all rulers to G+extra mean %.3f" % (k, np.mean([f(A) for A in R if A[-1] == G]), np.mean([f(A) for A in R])))
