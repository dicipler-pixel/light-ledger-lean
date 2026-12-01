"""Independent exact verification of the two certified witnesses, plus the reflected-lift
sanity check and the mixture diagnostics.  Run:  python3 verify.py
Everything is Fraction arithmetic; floats appear only in printed diagnostics.
"""
from fractions import Fraction as Fr
from qp import rz_exact, rz_float
from certify import certify

R89 = Fr(8, 9)


def refl_lift():
    """Guard rail: reflected lift at m=4 must give ab = 80/81 exactly."""
    p = [Fr(1, 6), Fr(1, 3), Fr(1, 3), Fr(1, 6)]
    ab, P, R, S, y = certify([(Fr(1), p)], 4, 1, verbose=False)
    print("[sanity] reflected lift m=4, L=1: P=%s  R_z=%s  S=%s  ab=%s  (=80/81: %s)"
          % (P, R, S, ab, ab == Fr(80, 81)))
    assert ab == Fr(80, 81)
    return ab


def witness_m5(L=3):
    lam1 = Fr(29, 32)
    p1 = [Fr(31, 200), Fr(11, 50), Fr(1, 4), Fr(11, 50), Fr(31, 200)]
    p2 = [Fr(0), Fr(59, 500), Fr(191, 250), Fr(59, 500), Fr(0)]
    print("\n=== m=5 witness: R=2, L=%d, N=%d ===" % (L, L * 5))
    ab, P, R, S, y = certify([(lam1, p1), (1 - lam1, p2)], 5, L, verbose=True)
    assert ab > R89
    return ab, P, R, y, [(lam1, p1), (1 - lam1, p2)]


def witness_m6(L=3):
    mu = Fr(7, 10)
    q1 = [Fr(23, 200), Fr(23, 200), Fr(27, 100), Fr(27, 100), Fr(23, 200), Fr(23, 200)]
    q2 = [Fr(1, 5), Fr(1, 5), Fr(1, 10), Fr(1, 10), Fr(1, 5), Fr(1, 5)]
    print("\n=== m=6 witness: R=2, L=%d, N=%d ===" % (L, L * 6))
    ab, P, R, S, y = certify([(mu, q1), (1 - mu, q2)], 6, L, verbose=True)
    assert ab > R89
    return ab, P, R, y, [(mu, q1), (1 - mu, q2)]


def diagnostics(name, m, comps, L):
    """L-monotonicity of R_z and the mixture/single-component comparison."""
    print("\n--- %s diagnostics ---" % name)
    vals = []
    for LL in range(1, L + 3):
        R = rz_exact(comps, m, LL)[0]
        P = sum(w * sum(x * x for x in p) for w, p in comps)
        vals.append((LL, R, P * (m - 2 * R)))
        print("   L=%d  R_z=%s (%.10f)   ab=%.12f" % (LL, R, float(R), float(m * P - 2 * P * R)))
    assert all(vals[i][1] <= vals[i + 1][1] for i in range(len(vals) - 1)), "R_z not monotone in L"
    print("   R_z nondecreasing in L, ab nonincreasing in L: OK")
    for r, (w, p) in enumerate(comps):
        Rr = rz_exact([(Fr(1), p)], m, L)[0]
        Pr = sum(x * x for x in p)
        print("   component %d alone (L=%d): P_r=%s (%.8f)  R_z=%s (%.8f)  ab_r=%.12f"
              % (r + 1, L, Pr, float(Pr), Rr, float(Rr), float(Pr * (m - 2 * Rr))))
    Rmix = rz_exact(comps, m, L)[0]
    avg = sum(w * rz_exact([(Fr(1), p)], m, L)[0] for w, p in comps)
    print("   mixture R_z = %s (%.8f)  vs  weight-average of component R_z = %.8f  -> superadditivity %+0.8f"
          % (Rmix, float(Rmix), float(avg), float(Rmix - avg)))
    return vals


if __name__ == "__main__":
    refl_lift()
    ab5, P5, R5, y5, c5 = witness_m5(3)
    ab6, P6, R6, y6, c6 = witness_m6(3)
    diagnostics("m=5", 5, c5, 3)
    diagnostics("m=6", 6, c6, 3)
    print("\n===== SUMMARY (all values exact) =====")
    print("  8/9 = %s = %.12f" % (R89, float(R89)))
    print("  m=4 reflected lift  ab = 80/81 = %.12f" % (80 / 81))
    print("  m=5 witness (R=2,L=3) ab = %s" % ab5)
    print("                        = %.12f   margin over 8/9 = %.12f" % (float(ab5), float(ab5 - R89)))
    print("  m=6 witness (R=2,L=3) ab = %s" % ab6)
    print("                        = %.12f   margin over 8/9 = %.12f" % (float(ab6), float(ab6 - R89)))
    assert ab5 > R89 and ab6 > R89
    print("  both witnesses lie in the task class (R <= floor(m/2), L in {1,2,3})")
