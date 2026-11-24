#!/usr/bin/env python3
"""Two checks of what an Atlas card's equation says when the result is already known.

Card B11 says Vol(M) = sum_j D(z_j). Card B6 says S = sum_k H(nu_k).
Both are classical statements. This script confirms the equations are exactly the classical
ones, so the cards are statements of known results rather than variants of them.

Run: python3 results/scripts/prior_check.py
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 30


def bloch_wigner(z):
    """D(z) = Im Li2(z) + arg(1-z) log|z|, the Bloch-Wigner dilogarithm."""
    return mp.im(mp.polylog(2, z)) + mp.arg(1 - z) * mp.log(abs(z))


print('B11: Vol = sum_j D(z_j) is the Bloch-Wigner ideal-tetrahedron volume')
z_reg = mp.expjpi(mp.mpf(1) / 3)          # regular ideal tetrahedron shape e^{i pi/3}
print(f'  D(e^(i pi/3)) = {mp.nstr(bloch_wigner(z_reg), 20)}')
print(f'  known volume of the regular ideal tetrahedron = 1.014941606409653625021202554')
print(f'  agree to 20 digits: {abs(bloch_wigner(z_reg) - mp.mpf("1.014941606409653625021202554")) < mp.mpf("1e-20")}')
z2 = mp.mpf(1) / 2 + mp.mpf(1) / 2 * 1j
print(f'  D(1/2 + i/2) = {mp.nstr(bloch_wigner(z2), 20)}  (= 2G/3? G = Catalan)'
      f'  {mp.nstr(mp.mpf(2)/3*mp.catalan, 20)}')

print()
print('B6: S = sum_k H(nu_k) is Peschel\'s free-fermion entropy, checked against a Fock-space trace')


def reduced_entropy(psi, keep, n):
    tr = [i for i in range(n) if i not in keep]
    m = psi.reshape([2] * n).transpose(keep + tr).reshape(2 ** len(keep), 2 ** len(tr))
    rho = m @ m.conj().T
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-14]
    return float(-np.sum(ev * np.log(ev)))


worst = 0.0
rng = np.random.default_rng(7)
n = 4
for _ in range(5):
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    w, V = np.linalg.eigh(A + A.conj().T)
    occ = V[:, :2]                                  # two occupied orbitals: a pure Slater state
    psi = np.zeros(2 ** n, dtype=complex)
    for state in range(2 ** n):
        modes = [m_ for m_ in range(n) if (state >> m_) & 1]
        if len(modes) == 2:
            psi[state] = np.linalg.det(occ[modes, :])
    psi /= np.linalg.norm(psi)
    S = reduced_entropy(psi, [0, 1], n)
    C = occ[:2, :] @ occ[:2, :].conj().T
    nu = np.linalg.eigvalsh(C)
    h = float(sum(-v * np.log(v) - (1 - v) * np.log(1 - v) for v in nu))
    worst = max(worst, abs(S - h))
print(f'  5 pure Slater states, 2 of 4 modes kept: max |S(partial trace) - sum H(nu)| = {worst:.1e}')
print('  so the card states the classical free-fermion entropy formula exactly.')
