#!/usr/bin/env python3
"""One-pass exact gap curve for the Singer ensemble. Independent code.

For each q, over the ensemble {uD : u in (Z/v)^*} (each distinct image once,
weighted equally: every image has the same number of unit preimages), collect
  T[s] = number of gaps of length exactly s, summed over distinct images,
  Ghist[G] = number of images whose largest gap is G.
Then for EVERY r at once, exactly:
  lam[r] = (sum_{s>=r} T[s]) / M,          M = number of distinct images
  p[r]   = (sum_s T[s]*(s-r)_+) / (M*v),   v = q^2+q+1
Identity: v*(p[r-1]-p[r]) == lam[r].
"""
from __future__ import annotations
import json, math
from fractions import Fraction as Fr
from pathlib import Path

SRC = Path('../../../results/erdos30/D_constructions/constructions256.json')


def rows():
    return json.loads(SRC.read_text())


def row_for(q):
    for r in rows():
        if r['q'] == q and r.get('original_D'):
            return r
    raise SystemExit('no row for q=%d' % q)


def ensemble(q):
    row = row_for(q)
    v, k, D = row['period'], row['size'], sorted(row['original_D'])
    assert v == q*q + q + 1 and k == q + 1 and len(set(D)) == k
    units = [u for u in range(1, v) if math.gcd(u, v) == 1]
    S = [sum(pow(d, e, v) for d in D) % v for e in (1, 2, 3)]
    Ds = frozenset(D)
    stab = []
    for u in units:
        ok = True
        for e in (1, 2, 3):
            if (pow(u, e, v) * S[e-1]) % v != S[e-1]:
                ok = False
                break
        if ok and frozenset((u*d) % v for d in D) == Ds:
            stab.append(u)
    processed = bytearray(v)
    seen = {}
    for u in units:
        if processed[u]:
            continue
        img = tuple(sorted((u*d) % v for d in D))
        seen[img] = u
        for w in stab:
            processed[(u*w) % v] = 1
    return v, k, [list(i) for i in seen], len(units), len(stab)


def gap_hist(marks, v):
    k = len(marks)
    h = {}
    for i in range(k):
        a, b = marks[i], marks[(i+1) % k]
        g = b - a if b > a else b - a + v
        h[g] = h.get(g, 0) + 1
    return h


def curve(q):
    v, k, images, nunit, nstab = ensemble(q)
    T = [0]*(v+2)
    Ghist = {}
    for img in images:
        h = gap_hist(img, v)
        for g, c in h.items():
            T[g] += c
        G = max(h)
        Ghist[G] = Ghist.get(G, 0) + 1
    M = len(images)
    assert sum(T) == M*k and sum(s*T[s] for s in range(v+1)) == M*v
    return dict(q=q, v=v, k=k, M=M, nunit=nunit, nstab=nstab, T=T, Ghist=Ghist)


def profiles(T, M, v):
    """all-r lam and p as Fractions.
    lam[r] = sum_{s>=r} T[s]/M ;  p[r] = sum_s T[s]*(s-r)_+/(M v).
    p[r] = p[r+1] + sum_{s>=r+1} T[s]/(M v)."""
    n = len(T)
    lam = [Fr(0)]*(n+1)
    tail = 0
    for r in range(n-1, 0, -1):
        tail += T[r]
        lam[r] = Fr(tail, M)
    p = [Fr(0)]*(n+1)
    for r in range(n-2, -1, -1):
        p[r] = p[r+1] + lam[r+1]/v
    return lam, p
