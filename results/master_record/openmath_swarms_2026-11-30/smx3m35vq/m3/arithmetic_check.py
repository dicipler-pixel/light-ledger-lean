"""Audit of the two number-theoretic computations the tree leans on outside the Atlas cards:
   (A) Ramanujan sums  c_d(t) = sum_{u in (Z/d)^*} e(tu/d)  and the bound |c_d(t)| <= (d,t)
       (results/erdos30/L2_instrument/lambda/PHASE_LOOP.md:58, CORRECTION_3HALVES.md item 3,
        swarm_smx3fol7a/m7/audit_exact.py:check_ramanujan)
   (B) the two dilogarithm/L-value identities behind Atlas card B11 and results/exit_v4_pass.md §5."""
from math import gcd, ceil
import mpmath as mp

# ---------- (A) Ramanujan sums ----------
def mobius(n):
    f, m = n, 1
    p = 2
    while p*p <= f:
        if f % p == 0:
            f //= p
            if f % p == 0: return 0
            m = -m
        p += 1
    if f > 1: m = -m
    return m

def phi(n): return sum(1 for a in range(1, n+1) if gcd(a, n) == 1)
def tau(n): return sum(1 for a in range(1, n+1) if n % a == 0)

def c_divisor(d, t):   # the tree's definition (audit_exact.py:ramanujan)
    return sum(e*mobius(d//e) for e in range(1, d+1) if d % e == 0 and t % e == 0)
def c_closed(d, t):
    g = gcd(d, t); m = d//g
    return mobius(m)*(phi(d)//phi(m))
def c_fourier(d, t):   # the definition it must equal: DFT of the unit indicator
    mp.mp.dps = 25
    return complex(sum(complex(mp.expj(2*mp.pi*t*a/d)) for a in range(d) if gcd(a, d) == 1))

print("== (A) Ramanujan sums ==")
bad = [(d, t) for d in range(1, 301) for t in range(d)
       if not (c_divisor(d, t) == c_closed(d, t) and abs(c_divisor(d, t)) <= gcd(d, t))]
print("d <= 300, all t: divisor form = closed form and |c_d(t)| <= (d,t)?", "no failure" if not bad else bad[:5])
fmax = max(abs(c_fourier(d, t).imag) for d in range(1, 60) for t in range(d))
fdev = max(abs(c_fourier(d, t).real - c_closed(d, t)) for d in range(1, 60) for t in range(d))
print("sum over u in (Z/d)^* of e(tu/d) agrees with the closed form (d<60): max dev %.2e, max |Im| %.2e"
      % (fdev, fmax))
print("c_91(13) =", c_divisor(91, 13), " closed =", c_closed(91, 13), " tau(91) =", tau(91),
      " gcd(91,13) =", gcd(91, 13))
print("the retracted bound |c_d| <= tau(d) fails first at:",
      [(d, t, c_divisor(d, t), tau(d)) for d in range(1, 200) for t in range(1, d)
       if abs(c_divisor(d, t)) > tau(d)][:4])

# ---------- (B) B11: dilogarithms, the two quadratic fields, the L-values ----------
mp.mp.dps = 30
def chi3(n): return 0 if n % 3 == 0 else (1 if n % 3 == 1 else -1)
def chi4(n): return 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
def L(s, chi, f):
    # L(s,chi) = f^-s * sum_a chi(a) zeta(s, a/f)
    return float(mp.mpf(f)**(-s) * sum(chi(a)*mp.zeta(s, mp.mpf(a)/f) for a in range(1, f)))
def bloch_wigner(z):
    z = mp.mpc(z)
    return mp.im(mp.polylog(2, z)) + mp.arg(1-z)*mp.log(abs(z))

w = mp.expj(mp.pi/3); i = mp.mpc(0, 1)
L2chi3 = L(2, chi3, 3); L2chi4 = L(2, chi4, 4)
print("\n== (B) card B11 / exit_v4_pass §5 ==")
print("L(2, chi_-3) =", mp.nstr(L2chi3, 20))
print("L(2, chi_-4) =", mp.nstr(L2chi4, 20), "  Catalan G =", mp.nstr(mp.catalan, 20))
print("D(e^{i pi/3}) =", mp.nstr(bloch_wigner(w), 20), "  2D =", mp.nstr(2*bloch_wigner(w), 20))
print("D(i) =", mp.nstr(bloch_wigner(i), 20), "  4D(i) =", mp.nstr(4*bloch_wigner(i), 20))
print("2D(e^{ipi/3}) - (3 sqrt3/2)L(2,chi_-3) =",
      mp.nstr(2*bloch_wigner(w) - 3*mp.sqrt(3)/2*L2chi3, 5))
print("D(i) - L(2,chi_-4) =", mp.nstr(bloch_wigner(i) - L2chi4, 5))
print("LMFDB stored L(1,chi_-3) = 0.604599788078072616864692752547 ; pi/(3 sqrt3) =",
      mp.nstr(mp.pi/(3*mp.sqrt(3)), 32))
print("Humbert for Q(i): |d|^{3/2} zeta_F(2)/(4 pi^2) =",
      mp.nstr(4**mp.mpf(1.5)*mp.zeta(2)*L2chi4/(4*mp.pi**2), 12),
      " G/3 =", mp.nstr(mp.catalan/3, 12), " 12*(G/3) =", mp.nstr(12*mp.catalan/3, 12))
print("small integer relation between 2D(w) and 4D(i), coefficients <= 10^6:",
      mp.pslq([2*bloch_wigner(w), 4*bloch_wigner(i), mp.mpf(1)], maxcoeff=10**6, maxsteps=10**5))
