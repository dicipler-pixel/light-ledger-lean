#!/usr/bin/env python3
"""The speed limit off the orthogonal locus.

For an idempotent P (P^2 = P, P != P*) and a P-off-diagonal velocity X, with C = E^*PE,
W = -(C(I-C))^-1, F = EWE^*, Q = I-P:

    |Tr(FX)|^2 <= ||X||_F^2 ( ||PFQ||_F^2 + ||QFP||_F^2 )        (always true)
    dot tau = Tr(FX),  g = ||X||^2/2,  so   dot tau^2 <= 2g( ... ).

For P = P* the right-hand side is 4gS with S = Tr[(C(I-C))^-1]; off it, S and
half of (||PFQ||^2+||QFP||^2) are unrelated, which is why the printed bound fails.

Checks: (1) the inequality on random idempotents with non-Hermitian H; (2) the
identity 2S = ||PFQ||^2+||QFP||^2 on the orthogonal locus and its failure off it;
(3) the corpus's own A1 witness (FAILURES.md), recomputed.
Run: python3 results/scripts/nonnormal_bound.py   (numpy only, about 2 s)
"""
import numpy as np

rng = np.random.default_rng(5)


def n2(A):
    return float(np.linalg.norm(A, 'fro') ** 2)


def idempotent(n, k, maxcond=8.0):
    while True:
        U = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        if np.linalg.cond(U) < maxcond:
            return U @ np.diag([1.0] * k + [0.0] * (n - k)) @ np.linalg.inv(U)


def probe(n, k, a, orthogonal=False, hermH=False):
    if orthogonal:
        Z = rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k))
        Qm, _ = np.linalg.qr(Z)
        P = Qm @ Qm.conj().T
    else:
        P = idempotent(n, k)
    Q = np.eye(n) - P
    E = np.linalg.qr(rng.normal(size=(n, a)) + 1j * rng.normal(size=(n, a)))[0]
    Hr = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    H = 0.5 * (Hr + Hr.conj().T) if hermH else Hr
    C = E.conj().T @ P @ E
    if np.min(np.abs(np.linalg.eigvals(C))) < 1e-2:
        return None
    W = -np.linalg.inv(C @ (np.eye(a) - C))
    F = E @ W @ E.conj().T
    X = -1j * (H @ P - P @ H)
    off = n2(P @ F @ Q) + n2(Q @ F @ P)
    S = np.trace(np.linalg.inv(C @ (np.eye(a) - C)))
    return dict(X=X, F=F, off=off, S=S, P=P, Q=Q)


print('1. the repaired inequality, idempotent P and non-Hermitian H')
print(f"   {'n':>4}{'k':>4}{'a':>4}  {'max lhs/rhs':>14}{'cases':>8}")
for (n, k, a) in [(3, 1, 1), (4, 2, 2), (5, 2, 2), (6, 3, 2), (8, 3, 3)]:
    worst = 0.0
    cnt = 0
    for _ in range(400):
        d = probe(n, k, a)
        if d is None or d['off'] <= 0 or n2(d['X']) <= 0:
            continue
        worst = max(worst, abs(np.trace(d['F'] @ d['X'])) ** 2 / (n2(d['X']) * d['off']))
        cnt += 1
    print(f'   {n:4d}{k:4d}{a:4d}  {worst:14.12f}{cnt:8d}')

print('\n2. the identity 2S = ||PFQ||^2 + ||QFP||^2, orthogonal versus idempotent')
for label, kw in (('orthogonal P, Hermitian H', dict(orthogonal=True, hermH=True)),
                  ('idempotent P, non-Hermitian H', dict(orthogonal=False, hermH=False))):
    rel = []
    for _ in range(300):
        d = probe(6, 3, 3, **kw)
        if d is None:
            continue
        rel.append(abs(2 * d['S'] - d['off']) / max(abs(2 * d['S']), 1e-30))
    print(f'   {label:32} median {np.median(rel):9.2e}   max {max(rel):9.2e}')

print("\n3. the corpus's A1 witness (FAILURES.md, Fit.MThm8_fails_without_orthogonality)")
c = 0.2
P = np.array([[c, 10.0], [c * (1 - c) / 10.0, 1 - c]], dtype=complex)
dP = np.array([[1.0, 0.0], [(1 - 2 * c) / 10.0, -1.0]], dtype=complex)
E = np.array([[1.0], [0.0]], dtype=complex)
Q = np.eye(2) - P
g = 0.5 * n2(dP)
C = E.conj().T @ P @ E
W = -np.linalg.inv(C @ (np.eye(1) - C))
F = E @ W @ E.conj().T
td = np.trace(F @ dP)
S = np.trace(np.linalg.inv(C @ (np.eye(1) - C)))
off = n2(P @ F @ Q) + n2(Q @ F @ P)
print(f'   ||P^2 - P|| = {np.linalg.norm(P @ P - P):.1e}   C = {C[0,0].real:.6f}')
print(f'   tau-dot^2        = {abs(td)**2:.6f}   (recorded 625/16 = {625/16:.6f})')
print(f'   printed 4gS      = {4*g*abs(S):.6f}   (recorded 5009/200 = {5009/200:.6f})'
      f'   -> violated by {abs(td)**2 - 4*g*abs(S):.6f}')
print(f'   repaired 2g*off  = {2*g*off:.6f}   -> holds, ratio {abs(td)**2/(2*g*off):.6f}')
print(f'   S = {abs(S):.6f} but off/2 = {off/2:.6f}: the identity fails by a factor {abs(S)/(off/2):.6f}')
print('\nSo: the printed bound needs "orthogonal"; the repaired bound holds for every idempotent;')
print('and S is the right functional exactly on the orthogonal locus.')
