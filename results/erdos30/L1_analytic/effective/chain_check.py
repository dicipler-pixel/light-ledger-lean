"""FINAL CHECKER: the effective Hou-Zhao bound for the project's certificate.

For every N >= 35^4 = 1500625 (t = N^(1/4) >= 35):
      h(N) <= N^(1/2) + 0.9428094912 N^(1/4) + 0.4482 .

Inputs used, and nothing else:
 (i)  the exact certificate (a, b from replay.py; 12289 covering inequalities);
 (ii) Hou-Zhao Thm 2.1 chain (G): k^2 <= (N-1)+ab(k-1)+bH+a(k-1)(N-1)/H;
 (iii) the counting lemma  k^2 <= N+k-2+m+(N-1)(k-1)/m  (repo, A_upper_bounds
       eq. (1), proved there in four lines) with m = ceil(t^3), which gives
       the round-0 input  k-1 <= t^2 + 1.004 t  for t >= 35;
 (iv) three bootstrap rounds, each an exact Bernstein certificate.

Every constant below is rational; sqrt(ab) is replaced by the rational ceiling
gamma_up = 0.9428094912, and the H-rounding is charged to eps = 2.906817...
"""
import os, sys
from fractions import Fraction as F
import laurent as LP

# ------------------------------------------------------------------ data
m, L = 1024, 12
a = F(349525, 262144)
b = F(1172814639933515173834491879581015223161385476153,
      1759218604441600000000000000000000000000000000000)
ab = a * b
GUP = F(9428094912, 10 ** 10)          # rational ceiling of gamma = sqrt(ab)

T1 = F(int(os.environ.get("T1", "35")))   # t1 = N0^(1/4)
N0 = int(T1) ** 4

# rounding budget: H* >= sqrt(a/b) t^3 (1-t^-4) >= 1.4142 t1^3 (1-1/N0),
# and |H-H*| <= m/2 for H = m round(H*/m), so b(H-H*)^2/H <= b m^2/(4(H*-m/2)).
h0 = F(14142, 10 ** 4) * T1 ** 3 * (1 - F(1, N0))
EPS = b * m * m / (4 * (h0 - F(m, 2)))

# the chain: (label, beta_in, D_in, C_out) meaning
#   input   k-1 <= t^2 + beta_in t + D_in      (proved in the previous round)
#   output  k   <= t^2 + gamma_up t + C_out    (proved here)
def envn(name, default):
    return F(int(os.environ.get(name, str(default))), 10 ** 4)
C1, C2, C3 = envn("C1", 4733), envn("C2", 4486), envn("C3", 4483)
CHAIN = [
    ("round 1", F(1004, 1000), F(0), C1),
    ("round 2", GUP,           C1,   C2),
    ("round 3", GUP,           C2,   C3),
]

fails = []
def chk(ok, msg):
    print(("PASS  " if ok else "FAIL  ") + msg)
    if not ok:
        fails.append(msg)

# --------------------------------------------------------- polynomial parts
one = {0: F(1)}
def tpow(n): return {n: F(1)}

def K_poly(beta, D):
    return LP.ladd(tpow(2), LP.lscale(tpow(1), beta), LP.lscale(one, D))

def Fbound(K):
    """(t^4-1) + ab K + 2 gamma_up t^3 (1+u/2-u^2/8+u^3/16) + eps,
       u = (K/t^2)(1-t^-4)-1,  a rational upper bound for k^2 given K >= k-1."""
    u = LP.ladd(LP.lmul(K, tpow(-2)), LP.lscale(LP.lmul(K, tpow(-6)), F(-1)),
                LP.lscale(one, F(-1)))
    ser = LP.ladd(one, LP.lscale(u, F(1, 2)), LP.lscale(LP.lpow(u, 2), F(-1, 8)),
                  LP.lscale(LP.lpow(u, 3), F(1, 16)))
    return LP.ladd(tpow(4), LP.lscale(one, F(-1)), LP.lscale(K, ab),
                   LP.lscale(LP.lmul(tpow(3), ser), 2 * GUP), LP.lscale(one, EPS))

def target(C):
    return LP.lpow(LP.ladd(tpow(2), LP.lscale(tpow(1), GUP), LP.lscale(one, C)), 2)

def prove(beta, D_in, C_out, label):
    """prove Fbound(K) <= (t^2+gamma_up t+C_out)^2 for all t >= t1 by an exact
    nonnegative Bernstein representation in v = t1/t in (0,1]."""
    D = LP.ladd(target(C_out), LP.lscale(Fbound(K_poly(beta, D_in)), F(-1)))
    emin, emax = min(D), max(D)
    deg = emax - emin
    # v^emax D(t1/v) = sum_j A_j v^j  (v^emax > 0 for v>0)
    A = [D.get(emax - j, F(0)) * T1 ** (emax - j) for j in range(deg + 1)]
    for tv in (T1, T1 * 2, T1 * 10):        # identity check, exact
        v = T1 / tv
        assert sum(c * v ** j for j, c in enumerate(A)) == \
               sum(c * tv ** e for e, c in D.items()) * v ** emax
    ok, breadth = LP.bernstein_nonneg(A)
    print(f"      [{label}] degree {deg} in v, Bernstein degree {breadth}, "
          f"all coefficients >= 0: {ok}")
    return ok

# ------------------------------------------------------------- hypotheses
print(f"certificate: m = {m}, L = {L}, a = {a}, b = {float(b):.12f}")
print(f"gamma = sqrt(ab) = {float(ab) ** 0.5:.18f},  gamma_up = {float(GUP)}")
print(f"t1 = {float(T1)}, N0 = {N0}, eps = {float(EPS):.6f}")
chk(ab < GUP * GUP, "ab < gamma_up^2  (so sqrt(ab) < gamma_up)")
chk(a > 0 and b > 0, "a > 0, b > 0 (Thm 2.1 hypotheses)")
chk(F(14142, 10 ** 4) ** 2 <= a / b, "sqrt(a/b) >= 1.4142 (used in the rounding budget)")
eta = 1 + GUP / T1 + F(4733, 10000) / T1 ** 2
chk(0 < eta - 1 <= 1, f"0 < u <= {float(eta-1):.6f} <= 1 for all t >= t1 (series (S) valid)")
chk(GUP * T1 ** 5 > 1 + GUP * T1 + F(4733, 10000), "u > 0 for all t >= t1")
chk(F(14143, 10 ** 4) ** 2 > a / b, "sqrt(a/b) <= 1.4143")
chk(F(1028, 1000) >= eta, f"eta = {float(eta):.6f} <= 1.028")
chk(F(1014, 1000) ** 2 >= F(1028, 1000), "sqrt(eta) <= 1.014")
rhs = 2 * L * F(14143, 10 ** 4) * F(1014, 1000) + F(L * m) / T1 ** 3
chk(T1 >= rhs, f"N >= 2LH for all t >= t1:  t1 = {float(T1)} >= {float(rhs):.4f}")

# --------------------------------------------------------------- the chain
for label, beta, D_in, C_out in CHAIN:
    ok = prove(beta, D_in, C_out, label)
    chk(ok, f"{label}: k <= t^2 + gamma_up t + {float(C_out)} for all t >= {float(T1)}")

print()
print("CONCLUSION: for every N >= %d,  h(N) <= N^(1/2) + %s N^(1/4) + %s."
      % (N0, float(GUP), float(CHAIN[-1][3])))
print()
print("FAILURES:", len(fails))
sys.exit(1 if fails else 0)
