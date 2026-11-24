#!/usr/bin/env python3
"""The saturation pair of *The Weight Between and the Exit Line* v4 (Prop 3.9): its converse.

Conventions, all from the paper, section 3.
  C          the full single-particle correlation matrix on H_A + H_B; for a pure Slater state
             C is an orthogonal projector (P = C, C^2 = C, C* = C).
  A_C, B_C   the (A,A) and (A,B) blocks of C;  X_A = B_C B_C*.
  nu_j       eigenvalues of A_C;  tau = sum log((1-nu)/nu);  S = sum 1/(nu(1-nu)).
  flow       dC/dt = -i[H,C];   g = ||C H (1-C)||_F^2 = (1/2)||dC/dt||_F^2.
  F          = E W E*,  W = -(A_C (1-A_C))^-1,  E the isometry onto region A.
  T          = [C,[C,F]];  the paper's Thm 3.8: dtau/dt = Tr[F dC/dt] and ||T||_F^2 = 2S.
  R          = (dtau/dt)^2 / (4 g S) <= 1, with equality iff dC/dt is proportional to T.

Five things are checked here.
  1  Prop 3.9's pair saturates (closed form, finite differences, and the ratios).
  2  With the Hamiltonian free, the four data do not determine R: the qubit sweeps R in
     [0,1] at fixed data, R = sin^2(phi) exactly.
  3  With the Hamiltonian fixed at H = omega*sigma_x, the qubit's data do determine R, by the
     closed form R = s_y^2/((1-s_z^2)(s_y^2+s_z^2)); the deficit factorises as
     1 - R = s_x^2 s_z^2 / ((1-s_z^2)(s_y^2+s_z^2)), so R = 1 iff <sigma_x> = 0 or nu = 1/2.
  4  n = 4, |A| = 2: an explicit pair with all four data equal to machine precision and
     R = 1 versus R = 0.
  5  The structural identity R = <dC/dt, T>^2 / (||dC/dt||^2 ||T||^2) on random instances:
     R is the squared cosine of the angle between the velocity and T.
  6  Fixed Hamiltonian with an OBLIQUE component (sigma_x+sigma_z): the data stop determining R.
     H = sigma_x + sigma_z, two surd Bloch vectors, R = 44/93 against 4/31, and the same in n = 4
     (176/651 against 16/217). The general fixed-H formula R = (v_x s_y - v_y s_x)^2/(g(1-s_z^2)).

Run:  python3 results/scripts/sat_converse.py
Requires numpy and scipy only.  Writes nothing; prints the tables quoted in the report.
"""
import numpy as np
from scipy.linalg import expm

sx = np.array([[0, 1], [1, 0]], dtype=complex)
sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
sz = np.array([[1, 0], [0, -1]], dtype=complex)
OM = 0.7


def blocks(Cfull, E):
    """Region block of the full correlation matrix, and the derived objects."""
    a = E.shape[1]
    AC = E.conj().T @ Cfull @ E
    return 0.5 * (AC + AC.conj().T)


def data(C, E, H):
    """The four data of the abstract plus everything needed for R."""
    n, a = C.shape[0], E.shape[1]
    AC = blocks(C, E)
    BC = E.conj().T @ C @ (np.eye(n) - E @ E.conj().T)
    XA = BC @ BC.conj().T
    ev = np.linalg.eigvalsh(AC)
    tau = float(np.sum(np.log1p(-ev) - np.log(ev)))
    S = float(np.sum(1.0 / (ev * (1.0 - ev))))
    g = float(np.linalg.norm(C @ H @ (np.eye(n) - C)) ** 2)
    W = -np.linalg.inv(AC @ (np.eye(a) - AC))
    F = E @ W @ E.conj().T
    com = C @ F - F @ C
    T = C @ com - com @ C
    dC = -1j * (H @ C - C @ H)
    dtau = float(np.real(np.trace(F @ dC)))
    return dict(AC=AC, specXA=np.sort(np.linalg.eigvalsh(XA)), tau=tau,
                trX=float(np.real(np.trace(XA))), g=g, S=S, dtau=dtau,
                R=dtau ** 2 / (4 * g * S) if g > 0 else float('nan'),
                T2=float(np.linalg.norm(T) ** 2), dC2=float(np.linalg.norm(dC) ** 2),
                inner=float(np.real(np.trace(dC @ T))),
                Rcs=float(np.real(np.trace(dC @ T))) ** 2 /
                    (np.linalg.norm(dC) ** 2 * np.linalg.norm(T) ** 2))


def tau_of(C, E):
    AC = blocks(C, E)
    ev = np.linalg.eigvalsh(AC)
    return float(np.sum(np.log1p(-ev) - np.log(ev)))


def tau_at(C, E, H, t):
    U = expm(-1j * H * t)
    return tau_of(U @ C @ U.conj().T, E)


def hdr(t):
    print('\n' + '=' * 84 + '\n' + t + '\n' + '=' * 84)


# ---------------------------------------------------------------- 1
hdr('1. Prop 3.9: the pair saturates (this fixes the conventions)')
psi = np.array([1, -1j]) / np.sqrt(2)
psip = np.array([1, 1j]) / np.sqrt(2)
C = np.outer(psi, psi.conj())
E = np.array([[1], [0]], dtype=complex)
d = data(C, E, OM * sx)
print(f'  P = (I + sigma_y)/2, region = span e_1, H = omega sigma_x, omega = {OM}')
print(f'  nu = {d["AC"][0,0].real:.12f}   tau = {d["tau"]:.2e}   spec X_A = {d["specXA"].real}'
      f'   Tr X_A = {d["trX"]:.12f}')
print(f'  g = {d["g"]:.12f} = omega^2 ({OM**2:.12f})   S = {d["S"]:.6f}   '
      f'||T||^2 = {d["T2"]:.9f} = 2S ({2*d["S"]:.9f})')
print(f'  dtau/dt = {d["dtau"]:.12f} = <dC/dt, T> ({d["inner"]:.12f})   R = {d["R"]:.15f}')
fd = (tau_at(C, E, OM * sx, 1e-6) - tau_at(C, E, OM * sx, -1e-6)) / 2e-6
print(f'  finite difference dtau/dt = {fd:.10f}   (difference {abs(fd-d["dtau"]):.1e})')
t = np.array([0.1, 0.3, 0.6])
for s in (+1, -1):
    # exact pair: nu(t) = (1 + s sin 2wt)/2, tau(t) = -s 2 artanh(sin 2wt)
    Cs = 0.5 * (np.eye(2) + s * sy)
    ex = -s * 2 * np.arctanh(np.sin(2 * OM * t))
    nu = np.array([tau_at(Cs, E, OM * sx, ti) for ti in [0]])
    num = np.array([tau_of(expm(-1j * OM * sx * ti) @ Cs @ expm(1j * OM * sx * ti), E) for ti in t])
    print(f'  sign {s:+d}: closed form tau = {np.round(ex,9)}')
    print(f'          numerical  tau = {np.round(num,9)}   max diff {np.abs(ex-num).max():.1e}')

# ---------------------------------------------------------------- 1b
hdr('1b. dtau/dt = Tr[F dC/dt] at generic points, against finite differences of the flow')
rng0 = np.random.default_rng(3)
worst_rel = 0.0
def _generic_check():
    """Deliberately scoped: this loop must not touch the module-level P, E, H or C used by
    sections 1 and 2.  (It once did, and section 2 silently ran on a random region.)"""
    worst = 0.0
    for _ in range(40):
        n = int(rng0.integers(2, 7))
        k = int(rng0.integers(1, n))
        Q, _ = np.linalg.qr(rng0.normal(size=(n, k)) + 1j * rng0.normal(size=(n, k)))
        Pg = Q @ Q.conj().T
        Hr = rng0.normal(size=(n, n)) + 1j * rng0.normal(size=(n, n))
        Hg = 0.5 * (Hr + Hr.conj().T)
        a = int(rng0.integers(1, n))
        Eg = np.linalg.qr(rng0.normal(size=(n, a)) + 1j * rng0.normal(size=(n, a)))[0]
        ev = np.linalg.eigvalsh(blocks(Pg, Eg))
        if ev.min() < 1e-4 or ev.max() > 1 - 1e-4:
            continue
        dg = data(Pg, Eg, Hg)
        if abs(dg['dtau']) < 1e-6:
            continue
        hh = 1e-6
        fdg = (tau_at(Pg, Eg, Hg, hh) - tau_at(Pg, Eg, Hg, -hh)) / (2 * hh)
        worst = max(worst, abs(fdg - dg['dtau']) / abs(dg['dtau']))
    return worst


worst_rel = _generic_check()
assert np.allclose(E, np.array([[1], [0]], dtype=complex)), 'section 1b clobbered the global region'
assert np.allclose(C, np.outer(psi, psi.conj())), 'section 1b clobbered the global state'
print(f'  generic (P, H, region) with 0 < A_C < I: max relative |fd - Tr[F dC/dt]| = {worst_rel:.1e}')
print('  So the identity dtau/dt = Tr[F dC/dt] = <dC/dt,T> is the paper\'s flow, not just algebra.')

# ---------------------------------------------------------------- 2
hdr('2. Hamiltonian free: the four data do not determine R (qubit)')
rows = []
for phi in np.linspace(0, 2 * np.pi, 13):
    h = OM * np.exp(1j * phi)
    H = h * np.outer(psi, psip.conj()) + np.conj(h) * np.outer(psip, psi.conj())
    s = data(C, E, H)
    rows.append([phi, s['g'], s['tau'], s['trX'], s['specXA'][0].real, s['dtau'], s['R']])
rows = np.array(rows)
print(f'  H(phi) = h|psi><psi_perp| + h.c. with |h| = omega fixed')
print(f'  {"phi":>7}{"g":>12}{"tau":>10}{"Tr X_A":>9}{"spec X_A":>10}{"dtau/dt":>11}{"R":>16}')
for r in rows:
    print(f'  {r[0]:7.3f}{r[1]:12.9f}{r[2]:10.1e}{r[3]:9.4f}{r[4]:10.4f}{r[5]:11.6f}{r[6]:16.13f}')
print(f'  spread of the four data over the sweep: g {np.ptp(rows[:,1]):.1e}  tau {np.ptp(rows[:,2]):.1e}'
      f'  Tr X_A {np.ptp(rows[:,3]):.1e}  spec {np.ptp(rows[:,4]):.1e}')
print(f'  R range [{rows[:,6].min():.3e}, {rows[:,6].max():.3e}]  = [0,1]: R = sin^2(phi)')
print(f'  ||R - sin^2(phi)||_inf = {np.abs(rows[:,6]-np.sin(rows[:,0])**2).max():.1e}')
print('  phi = pi/2 and 3pi/2 are H = +-omega sigma_x, i.e. the paper pair: R = 1 both,')
print('  dtau/dt = +2.8 and -2.8: "opposite directions" is the sign of the alignment.')

# ---------------------------------------------------------------- 3
hdr('3. Fixed H transverse to the measurement axis (omega sigma_x): the data DO determine R')
print('  closed form (derived in the report): R = s_y^2 / ((1-s_z^2)(s_y^2+s_z^2)),')
print('     1 - R = s_x^2 s_z^2 / ((1-s_z^2)(s_y^2+s_z^2)),  so R = 1 iff <sigma_x> = 0 or nu = 1/2.')


def R_qubit(nx, ny, nz):
    P = 0.5 * (np.eye(2) + nx * sx + ny * sy + nz * sz)
    nu = float(np.real(P[0, 0]))
    if not 1e-9 < nu < 1 - 1e-9:
        return None, nu
    F = np.zeros((2, 2), dtype=complex)
    F[0, 0] = -1.0 / (nu * (1 - nu))
    H = OM * sx
    dP = -1j * (H @ P - P @ H)
    g = float(np.linalg.norm(P @ H @ (np.eye(2) - P)) ** 2)
    S = 1.0 / (nu * (1 - nu))
    dt = float(np.real(np.trace(F @ dP)))
    # g -> 0 is the degenerate case dC/dt = 0 (H commuting with C); R is then undefined
    return (dt ** 2 / (4 * g * S) if g > 1e-10 else None), nu


worst = 0.0
mism = 0
fibre = {}
for nz in np.linspace(-0.999, 0.999, 401):
    r = np.sqrt(max(0.0, 1 - nz * nz))
    for th in np.linspace(0, 2 * np.pi, 401):
        nx, ny = r * np.cos(th), r * np.sin(th)
        R, nu = R_qubit(nx, ny, nz)
        if R is None or not np.isfinite(R):
            continue
        pred = ny * ny / ((1 - nz * nz) * (ny * ny + nz * nz))
        worst = max(worst, abs(R - pred))
        fibre.setdefault((round(abs(nx), 6), round(nz, 6)), []).append(R)
spreads = [max(v) - min(v) for v in fibre.values() if len(v) == 2]
print(f'  grid 401 x 401 = 160,801 points over the Bloch sphere: max |R - closed form| = {worst:.1e}')
print(f'  fibres of the data map (same nu, same g; pairs differing in sign(s_y)): {len(spreads)}')
print(f'  max R spread inside one fibre = {max(spreads):.1e}  -> R is a function of the data')
print('  examples (s_x, s_y, s_z) -> nu, g/omega^2, R:')
for nx, ny, nz in [(0, 1, 0), (0, -1, 0), (0.6, 0.8, 0), (0.6, 0.6928, 0.4), (0.8, 0, 0.6), (0, 0.6, 0.8)]:
    R, nu = R_qubit(nx, ny, nz)
    print(f'    ({nx:5.2f},{ny:7.4f},{nz:5.2f})  nu = {nu:.4f}  g = {(ny*ny+nz*nz):.4f}  R = {R:.6f}')

# ---------------------------------------------------------------- 4
hdr('4. n = 4, |A| = 2: identical four data, R = 1 versus R = 0')
n, a = 4, 2
e = np.eye(n, dtype=complex)
u1 = (e[:, 0] + e[:, 2]) / np.sqrt(2)
u2 = (e[:, 1] + e[:, 3]) / np.sqrt(2)
P4 = np.outer(u1, u1.conj()) + np.outer(u2, u2.conj())
P4 = 0.5 * (P4 + P4.conj().T)
E4 = np.eye(n, dtype=complex)[:, :a]
base = data(P4, E4, np.zeros((n, n)))
print(f'  state: spec A_C = {np.linalg.eigvalsh(base["AC"]).real}  tau = {base["tau"]:.1e}'
      f'  spec X_A = {base["specXA"].real}  Tr X_A = {base["trX"]:.12f}  S = {base["S"]:.9f}')
print(f'  ||T||^2 = {base["T2"]:.9f}  2S = {2*base["S"]:.9f}')
F = base['F'] if 'F' in base else None
AC4 = blocks(P4, E4)
W4 = -np.linalg.inv(AC4 @ (np.eye(a) - AC4))
F = E4 @ W4 @ E4.conj().T
com = P4 @ F - F @ P4
T = P4 @ com - com @ P4
X1 = P4 @ T @ (np.eye(n) - P4)
H1 = -1j * X1 + (-1j * X1).conj().T
Y = np.zeros((n, n), dtype=complex)
Y[0, 3] = 1.0
X2 = P4 @ Y @ (np.eye(n) - P4)
X2 = X2 - np.trace(X1.conj().T @ X2) / np.trace(X1.conj().T @ X1) * X1
X2 = X2 / np.linalg.norm(X2) * np.linalg.norm(X1)
H2 = -1j * X2 + (-1j * X2).conj().T
s1, s2 = data(P4, E4, H1), data(P4, E4, H2)
print(f'  cosine of the two coupling blocks: '
      f'{abs(np.trace(X1.conj().T@X2))/(np.linalg.norm(X1)*np.linalg.norm(X2)):.1e}')
print(f'  {"case":22}{"g":>14}{"tau":>9}{"spec X_A":>22}{"Tr X_A":>8}{"dtau/dt":>11}{"R":>13}')
for nm, s in (('H1 aligned', s1), ('H2 orthogonal', s2)):
    print(f'  {nm:22}{s["g"]:14.10f}{s["tau"]:9.1e}{str(np.round(s["specXA"].real,10)):>22}'
          f'{s["trX"]:8.4f}{s["dtau"]:11.6f}{s["R"]:13.10f}')
print(f'  data agreement: |dg| = {abs(s1["g"]-s2["g"]):.1e}  |dtau| = {abs(s1["tau"]-s2["tau"]):.1e}'
      f'  |dTr X_A| = {abs(s1["trX"]-s2["trX"]):.1e}  |dspec| = {np.abs(s1["specXA"]-s2["specXA"]).max():.1e}')
print(f'  |R1 - R2| = {abs(s1["R"]-s2["R"]):.9f}')
dP1 = -1j * (H1 @ P4 - P4 @ H1)
cosang = abs(np.trace(dP1.conj().T @ T)) / (np.linalg.norm(dP1) * np.linalg.norm(T))
print(f'  |cos(angle between dC/dt and T)| for H1 = {cosang:.15f}  (equality case of Thm 3.8)')

# ---------------------------------------------------------------- 5
hdr('5. The structural identity on random instances')
rng = np.random.default_rng(11)
cnt = 0
err = dict(dtau=0.0, T2=0.0, dC2=0.0, cos2=0.0, F12=0.0)
for _ in range(4000):
    n = int(rng.integers(3, 8))
    k = int(rng.integers(1, n))
    a = int(rng.integers(1, n))
    Q, _ = np.linalg.qr(rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k)))
    P = Q @ Q.conj().T
    Hr = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    H = 0.5 * (Hr + Hr.conj().T)
    Eg = np.linalg.qr(rng.normal(size=(n, a)) + 1j * rng.normal(size=(n, a)))[0]
    ev = np.linalg.eigvalsh(blocks(P, Eg))
    if ev.min() < 1e-3 or ev.max() > 1 - 1e-3:
        continue
    s = data(P, Eg, H)
    cnt += 1
    err['dtau'] = max(err['dtau'], abs(s['dtau'] - s['inner']) / max(abs(s['dtau']), 1e-300)
                      if abs(s['dtau']) > 1e-8 else 0.0)
    err['T2'] = max(err['T2'], abs(s['T2'] - 2 * s['S']) / max(abs(s['T2']), 1.0))
    err['dC2'] = max(err['dC2'], abs(s['dC2'] - 2 * s['g']) / max(abs(s['dC2']), 1.0))
    err['cos2'] = max(err['cos2'], abs(s['R'] - s['Rcs']) / max(abs(s['R']), 1e-8))
    F12 = P @ (Eg @ (-np.linalg.inv(blocks(P, Eg) @ (np.eye(a) - blocks(P, Eg)))) @ Eg.conj().T) @ (np.eye(n) - P)
    err['F12'] = max(err['F12'], abs(np.linalg.norm(F12) ** 2 - s['S']) / max(abs(s['S']), 1.0))
print(f'  {cnt} admissible random instances, n = 3..7, random rank, random region isometry')
print(f'  max relative |dtau/dt - <dC/dt,T>|            = {err["dtau"]:.2e}')
print(f'  max relative | ||PF(1-P)||^2 - S |             = {err["F12"]:.2e}')
print(f'  max relative | ||T||^2 - 2S |                  = {err["T2"]:.2e}')
print(f'  max relative | ||dC/dt||^2 - 2g |              = {err["dC2"]:.2e}')
print(f'  max relative | R - <dC/dt,T>^2/(||dC/dt||^2||T||^2) | = {err["cos2"]:.2e}')
print('  So R is exactly the squared cosine of the angle between the velocity and T;')
print('  the four data fix C and ||dC/dt|| but not its direction, hence not R.')


# ---------------------------------------------------------------- 6
hdr('6. Fixed OBLIQUE H (sigma_x + sigma_z): the data stop determining R')
sx2, sz2 = sx, sz
Em = np.array([[1], [0]], dtype=complex)


def rank1(r):
    return 0.5 * (np.eye(2) + r[0] * sx + r[1] * sy + r[2] * sz)


Hlon = sx + sz            # v = (1, 0, 1)
r1 = np.array([-0.25, np.sqrt(11) / 4, 0.5])
r2 = np.array([-0.75, np.sqrt(3) / 4, 0.5])
print('  H = sigma_x + sigma_z fixed, region = e_1, rank-one states')
print(f'  {"state":>7}{"|s|":>8}{"nu":>7}{"tau":>12}{"Tr X_A":>9}{"g":>10}{"dtau/dt":>13}{"R":>18}')
for nm, r in (('s1', r1), ('s2', r2)):
    d = data(rank1(r), Em, Hlon)
    print(f'  {nm:>7}{np.linalg.norm(r):8.3f}{d["AC"][0,0].real:7.3f}{d["tau"]:12.6f}'
          f'{d["trX"]:9.4f}{d["g"]:10.6f}{d["dtau"]:13.6f}{d["R"]:18.15f}')
d1, d2 = data(rank1(r1), Em, Hlon), data(rank1(r2), Em, Hlon)
print(f'  data differences: |dnu|={abs(d1["AC"][0,0].real-d2["AC"][0,0].real):.1e}'
      f'  |dtau|={abs(d1["tau"]-d2["tau"]):.1e}  |dTrX|={abs(d1["trX"]-d2["trX"]):.1e}'
      f'  |dg|={abs(d1["g"]-d2["g"]):.1e}')
print(f'  R1 = {d1["R"]:.15f}  vs 44/93 = {44/93:.15f}   R2 = {d2["R"]:.15f}  vs 4/31 = {4/31:.15f}')
print(f'  |R1 - R2| = {abs(d1["R"]-d2["R"]):.12f}')

print('\n  general fixed-H formula R = (v_x s_y - v_y s_x)^2/(g(1-s_z^2)), g = |v|^2-(v.s)^2:')
rng2 = np.random.default_rng(21)
worst, cnt = 0.0, 0
for _ in range(2000):
    r = rng2.normal(size=3)
    r /= np.linalg.norm(r)
    v = rng2.normal(size=3)
    if abs(r[2]) > 0.999:
        continue
    d = data(rank1(r), Em, v[0] * sx + v[1] * sy + v[2] * sz)
    if d['g'] < 1e-9:
        continue
    pred = (v[0] * r[1] - v[1] * r[0]) ** 2 / (d['g'] * (1 - r[2] ** 2))
    worst = max(worst, abs(d['R'] - pred))
    cnt += 1
print(f'  {cnt} random (s, v): max |R_matrix - closed form| = {worst:.1e}')

print('\n  the same at fixed H in n = 4: P_j = P(s_j) + P_+,  H = (sigma_x+sigma_z) + 0_2')
Pp = 0.5 * (np.eye(2) + sy)
E4 = np.zeros((4, 2), dtype=complex)
E4[0, 0] = 1.0
E4[2, 1] = 1.0
H4 = np.zeros((4, 4), dtype=complex)
H4[:2, :2] = Hlon
for nm, r in (('s1', r1), ('s2', r2)):
    C4 = np.zeros((4, 4), dtype=complex)
    C4[:2, :2] = rank1(r)
    C4[2:, 2:] = Pp
    d = data(C4, E4, H4)
    print(f'  {nm}: spec A_C = {np.round(np.linalg.eigvalsh(d["AC"]), 12)}  spec X_A = '
          f'{np.round(d["specXA"].real, 12)}  tau = {d["tau"]:.9f}  Tr X_A = {d["trX"]:.9f}'
          f'  g = {d["g"]:.9f}  S = {d["S"]:.9f}  R = {d["R"]:.12f}')
print(f'  176/651 = {176/651:.12f}    16/217 = {16/217:.12f}')
print('  Careful with the words: sigma_x + sigma_z is OBLIQUE, not longitudinal. Longitudinal means')
print('  v aligned with the measurement axis (pure q sigma_z), and there R = 0 is determined.')
print('  So at two levels with Hermitian H the data determine R for transverse AND purely')
print('  longitudinal H, and not otherwise; at n >= 3 they do not even for transverse H.')


# ---------------------------------------------------------------- 7
hdr('7. WPMK\'s rank-one gap is the 2x2 Gram determinant')
rng7 = np.random.default_rng(5)
worst_gap = 0.0
for _ in range(50):
    v = rng7.normal(size=2) + 1j * rng7.normal(size=2)
    v /= np.linalg.norm(v)
    Pq = np.outer(v, v.conj())
    c = float(np.real(Pq[0, 0]))
    if not 1e-3 < c < 1 - 1e-3:
        continue
    Hr = rng7.normal(size=(2, 2)) + 1j * rng7.normal(size=(2, 2))
    Hq = 0.5 * (Hr + Hr.conj().T)
    Pdot = -1j * (Hq @ Pq - Pq @ Hq)
    d = data(Pq, Em, Hq)
    F = np.zeros((2, 2), dtype=complex)
    F[0, 0] = -1.0 / (c * (1 - c))
    T = Pq @ (Pq @ F - F @ Pq) - (Pq @ F - F @ Pq) @ Pq
    gram = np.linalg.norm(Pdot) ** 2 * np.linalg.norm(T) ** 2 - np.real(np.trace(Pdot @ T)) ** 2
    wpmk = 4 * (np.imag(np.conj(Pq[0, 1]) * Pdot[0, 1])) ** 2 / (c * (1 - c)) ** 2
    worst_gap = max(worst_gap, abs(gram - wpmk), abs(4 * d['g'] * d['S'] - d['dtau'] ** 2 - wpmk))
print(f'  50 random rank-one states and Hamiltonians: max |Gram determinant - WPMK gap| = {worst_gap:.1e}')
fd7 = 0.0
for _ in range(20):
    v = rng7.normal(size=2) + 1j * rng7.normal(size=2)
    v /= np.linalg.norm(v)
    Pq = np.outer(v, v.conj())
    c = float(np.real(Pq[0, 0]))
    if not 1e-3 < c < 1 - 1e-3:
        continue
    Hr = rng7.normal(size=(2, 2)) + 1j * rng7.normal(size=(2, 2))
    Hq = 0.5 * (Hr + Hr.conj().T)
    Pdot = -1j * (Hq @ Pq - Pq @ Hq)
    def _tau(t):
        U = expm(-1j * Hq * t)
        cc = float(np.real((U @ Pq @ U.conj().T)[0, 0]))
        return np.log((1 - cc) / cc)
    hh = 1e-6
    td = (_tau(hh) - _tau(-hh)) / (2 * hh)
    g7 = 0.5 * np.linalg.norm(Pdot) ** 2
    S7 = 1.0 / (c * (1 - c))
    wpmk = 4 * (np.imag(np.conj(Pq[0, 1]) * Pdot[0, 1])) ** 2 / (c * (1 - c)) ** 2
    fd7 = max(fd7, abs(4 * g7 * S7 - td ** 2 - wpmk))
print(f'  with a finite-difference taudot: max |4gS - taudot^2 - WPMK gap| = {fd7:.1e}')
