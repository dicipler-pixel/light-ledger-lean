# SCRIPT: R4_LIB
# Shared helpers for the TRUE-side round-4 build (Erdos 30).
#  - multiplier images of Singer (prime g, modulus g^2+g+1) and Bose (prime p, modulus p^2-1) sets, one per class of the
#    multiplier subgroup <g> (Singer: order 3) or <p> (Bose: order 2), and the shortest window of k consecutive marks
#    of each image (the Rokicki-Dogon selection, done per image);
#  - O3: the triple-only depth-1 arrow (round-3 builder's r3_arrow.O3, pair term removed in closed form);
#  - the Sidon-preserving matched-regularity null: from a pool of Sidon sets with the SAME k (other images of the same
#    construction, or enumerated Golomb rulers), the n sets whose interior Fano factor at the target's own window length is
#    closest to the target's. This is the standing null from round 4 on.
import sys, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2"); sys.path.insert(0, "/home/claude/bb/true_r1"); sys.path.insert(0, "/home/claude/bb/true_r3")
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from r3_arrow import O3
from r3_moments import readings, matched, gshuffle
from brk_lib import singer2, bose2, load_records, ledger_float, sidon, lag_mult, counts


def images(kind, p):
    """all multiplier images (one per coset of the multiplier subgroup), as sorted numpy arrays, and the modulus"""
    if kind == "singer":
        S, v = singer2(p); sub = 3
    else:
        S, v = bose2(p); sub = 2
    seen = set(); out = []
    for l in range(1, v):
        if math.gcd(l, v) != 1 or l in seen:
            continue
        x = l
        for _ in range(sub):
            seen.add(x); x = (x * p) % v
        out.append((l, np.array(sorted(l * s % v for s in S))))
    return out, v


def shortest_k_window(D, v, kp):
    n = len(D); D2 = np.concatenate([D, D + v])
    sp = D2[kp - 1:kp - 1 + n] - D2[:n]; i0 = int(np.argmin(sp))
    return (D2[i0:i0 + kp] - D2[i0]).astype(int).tolist()


def cval(A):
    N = A[-1] + 1; return (len(A) - math.sqrt(N)) / N ** 0.25


def fano_at(A, u):
    return readings(A, u)["F"]


def ustar(A):
    return int(round(math.sqrt(len(A) * (A[-1] + 1))))


def sidon_matched(target, pool, n, u_fn=ustar):
    """n members of pool (Sidon sets with the same k) whose Fano factor at their own u matches the target's most closely"""
    Ft = fano_at(target, u_fn(target))
    cand = [(abs(fano_at(B, u_fn(B)) - Ft), i) for i, B in enumerate(pool) if B != target]
    cand.sort()
    return [pool[i] for _, i in cand[:n]]
