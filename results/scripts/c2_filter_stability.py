#!/usr/bin/env python3
"""C2: is the exit gamma at endpoint filter 1e-12 a reproducible number?

The retry register records that MTOD's s09 prints gamma_exit = 0.122721579 (m = 0.4) and
0.474123961 (m = 0) at endpoint filter 1e-12, while the shipped
review/incoming_exit_filter_results.json records 0.122791365606 and 0.474227955778. This script
shows the disagreement is not a protocol dispute: at that filter the quantity is not defined to
more than about four digits in double precision.

Estimator (frozen, from review/incoming_exit_filter.py, unchanged):
  antiperiodic ring N = 2000, region L = 40 cells, t1 = 0.5,
  h(k) = (t1 + cos k) sigma_x + sin k sigma_y + (m + i gamma) sigma_z,
  P(k) = (I - h/E)/2 with principal E = sqrt(det),
  levels nu = spec of the 2L x 2L block, retained when |nu| > cut and |1-nu| > cut,
  rotation = max over retained of |Im log((1-nu)/nu)| / pi,
  exit = first gamma where rotation reaches 1/2 (scan then 26 bisections).

It measures three things.
  1  the exit against a 1e-14 relative perturbation of the block, by filter;
  2  which level attains the maximum, and how well that level is known;
  3  the size of the disagreement among the paper, the shipped JSON and this rerun.
The reproduction floor of a rotation computed from a level with |nu| ~ cut is ~eps/cut, because
the log is only as good as the relative accuracy of nu. So the 1e-9 rows are worth about eight
digits and the 1e-12 rows about three.

Run: python3 results/scripts/c2_filter_stability.py          (~30 s, numpy + scipy)
"""
import numpy as np
from scipy.linalg import eigvals

N, L, t1 = 2000, 40, 0.5
k = 2 * np.pi * (np.arange(N) + 0.5) / N
lags = np.arange(-(L - 1), L)
ph = np.exp(1j * np.outer(lags, k)) / N
disp = np.arange(L)[:, None] - np.arange(L)[None, :] + L - 1


def band(m, g):
    dz = m + 1j * g
    q = t1 + np.exp(1j * k)
    E = np.sqrt(abs(q) ** 2 + dz * dz + 0j)
    P = np.zeros((N, 2, 2), complex)
    P[:, 0, 0] = (1 - dz / E) / 2
    P[:, 1, 1] = (1 + dz / E) / 2
    P[:, 0, 1] = -q.conj() / (2 * E)
    P[:, 1, 0] = -q / (2 * E)
    return P, E


def spectrum(m, g, eps=0.0, seed=0):
    """Eigenvalues of the 2L ring block; eps perturbs the block by a relative 1e-14-scale amount."""
    P, E = band(m, g)
    coeff = np.einsum('lk,kab->lab', ph, P, optimize=True)
    c = coeff[disp].transpose(0, 2, 1, 3).reshape(2 * L, 2 * L)
    if eps:
        rng = np.random.default_rng(seed)
        d = rng.normal(size=c.shape) + 1j * rng.normal(size=c.shape)
        d = (d + d.conj().T) / 2
        c = c + eps * np.linalg.norm(c) * d / np.linalg.norm(d)
    return eigvals(c, check_finite=False)


def rotation(m, g, cut, eps=0.0, seed=0):
    nu = spectrum(m, g, eps, seed)
    nu = nu[(np.abs(nu) > cut) & (np.abs(1 - nu) > cut)]
    if len(nu) == 0:
        return 0.0
    return float(np.max(np.abs(np.log((1 - nu) / nu).imag)) / np.pi)


def exit_at(m, cut, eps=0.0, seed=0):
    lo, g = 0.0, 0.05
    while g < 0.8:
        if rotation(m, g, cut, eps, seed) >= 0.5:
            hi = g
            break
        lo, g = g, g * 1.4
    else:
        return None
    for _ in range(26):
        mid = (lo + hi) / 2
        if rotation(m, mid, cut, eps, seed) < 0.5:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


print('1. the exit against a 1e-14 relative perturbation of the block')
print(f"   {'m':>4}{'filter':>9}{'exit':>18}{'max shift, 4 seeds':>21}{'rel. shift':>12}{'retained':>10}")
for m in (0.4, 0.0):
    for cut in (1e-9, 1e-10, 1e-11, 3e-12, 1e-12):
        a = exit_at(m, cut)
        sh = max(abs(exit_at(m, cut, eps=1e-14, seed=s) - a) for s in (1, 2, 3, 4))
        nu = spectrum(m, a)
        n = int(np.sum((np.abs(nu) > cut) & (np.abs(1 - nu) > cut)))
        print(f'   {m:4.1f}{cut:9.0e}{a:18.12f}{sh:21.2e}{sh/a:12.2e}{n:10d}')

print('\n2. the level that sets the exit, and how well it is known')
for m in (0.4, 0.0):
    for cut in (1e-9, 1e-12):
        g = exit_at(m, cut)
        nu0 = spectrum(m, g)
        nu1 = spectrum(m, g, eps=1e-14, seed=7)
        pair = np.array([nu1[np.argmin(np.abs(nu1 - v))] for v in nu0])
        keep = (np.abs(nu0) > cut) & (np.abs(1 - nu0) > cut)
        r0 = np.abs(np.log((1 - nu0) / nu0).imag)
        r1 = np.abs(np.log((1 - pair) / pair).imag)
        i = int(np.argmax(np.where(keep, r0, -1)))
        edge = min(abs(nu0[i]), abs(1 - nu0[i]))
        print(f'   m={m} filter={cut:.0e}  exit={g:.12f}')
        print(f'      governing level |nu| = {abs(nu0[i]):.3e}, |1-nu| = {abs(1-nu0[i]):.3e}, '
              f'distance to the filter edge {edge:.2e}')
        print(f'      its rotation under the perturbation: {r0[i]/np.pi:.9f} -> {r1[i]/np.pi:.9f}'
              f'   (change {abs(r0[i]-r1[i])/np.pi:.2e})')

print('\n3. the three artifacts at filter 1e-12 (paper and JSON values quoted, last row is this rerun)')
paper = {0.4: 0.122721579, 0.0: 0.474123961}
json_ = {0.4: 0.122791365606, 0.0: 0.474227955778}
for m in (0.4, 0.0):
    here = exit_at(m, 1e-12)
    v = [paper[m], json_[m], here]
    print(f'   m={m}: paper {paper[m]:.9f}  shipped json {json_[m]:.9f}  this rerun {here:.9f}'
          f'   spread {max(v)-min(v):.2e} ({max(v)/min(v)-1:.1e} relative)')
print(f'   at filter 1e-9 the same comparison: shipped {0.169169932476:.12f}, '
      f'this rerun {exit_at(0.4,1e-9):.12f}, spread {abs(0.169169932476-exit_at(0.4,1e-9)):.2e}')
