from fractions import Fraction as F
import numpy as np

def zeros_mul(p, m):
    return lambda i: p[i] if 0 <= i < m else F(0)

def build(m, L, comps):
    """comps = [(lam, kernel tuple)] ; lam Fractions summing to 1, kernel symmetric length m."""
    N = L*m
    nq = N+1
    c = [F(0)]*nq
    G = [[F(0)]*nq for _ in range(nq)]
    for (lam, p) in comps:
        z = zeros_mul(p, m)
        # c_q = sum_{j<N} p_{j-q}
        for q in range(nq):
            s = F(0)
            for j in range(N):
                s += z(j-q)
            c[q] += lam*s
        for q in range(nq):
            for q2 in range(q, nq):
                s = F(0)
                for j in range(N):
                    s += z(j-q)*z(j-q2)
                G[q][q2] += lam*s
                if q2 != q: G[q2][q] = G[q][q2]
    P = sum(lam*sum(x*x for x in p) for (lam,p) in comps)
    return N, c, G, P

def Gmat(G):
    return np.array([[float(x) for x in row] for row in G])

def cvec(c):
    return np.array([float(x) for x in c])

def solve_float(c, G, iters=200000, tol=1e-15):
    c = cvec(c); G = Gmat(G); n = len(c)
    lam = np.linalg.eigvalsh(G).max()
    if lam <= 0: return np.zeros(n)
    mu = np.ones(n)/n
    step = 1.0/(2*lam)
    prev = -1e18
    for it in range(iters):
        g = 2*c - 2*G@mu
        mu = np.maximum(0.0, mu + step*g)
        val = 2*c@mu - mu@G@mu
        if it % 500 == 0:
            if abs(val-prev) < tol*max(1,abs(val)): break
            prev = val
    return mu

def S_from_mu(c, G, mu):
    return 2*sum(F(mu[q])*c[q] for q in range(len(c))) - sum(F(mu[q])*G[q][q2]*F(mu[q2]) for q in range(len(c)) for q2 in range(len(c)))

def solve_exact(c, G, tol=1e-9):
    """float QP -> support -> exact KKT verification. returns (S, mu_exact or None, support)"""
    n = len(c)
    mu_f = solve_float(c, G)
    T = [q for q in range(n) if mu_f[q] > tol*max(1.0, mu_f.max())]
    # exact solve on support
    A = [[G[q][q2] for q2 in T] for q in T]
    b = [c[q] for q in T]
    sol = gauss(A, b)
    if sol is None:
        return None, None, T
    mu = [F(0)]*n
    for q, v in zip(T, sol): mu[q] = v
    # check mu_T >= 0
    if any(v < 0 for v in sol): return None, None, T
    # psi = 2(c - G mu) >= 0
    for q in range(n):
        s = c[q] - sum(G[q][q2]*mu[q2] for q2 in range(n))
        if s < 0: return None, None, T
    S = sum(c[q]*mu[q] for q in range(n))
    return S, mu, T

def gauss(A, b):
    n = len(A)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0: piv = r; break
        if piv is None: return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n+1): M[col][j] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                for j in range(col, n+1): M[r][j] -= f*M[col][j]
    return [M[i][n] for i in range(n)]

def report(m, L, comps, label=""):
    N, c, G, P = build(m, L, comps)
    S, mu, T = solve_exact(c, G)
    if S is None:
        return None
    ab = P*(m + 2*S - 2*N)
    return dict(m=m, L=L, N=N, P=P, S=S, D=N-S, ab=ab, supp=len(T), label=label)

def solve_exact2(c, G, tol=1e-9):
    n = len(c)
    mu_f = solve_float(c, G)
    cand = [q for q in range(n) if mu_f[q] > tol*max(1.0, mu_f.max()) and G[q][q] != 0]
    cand.sort(key=lambda q: -mu_f[q])
    while cand:
        A = [[G[q][q2] for q2 in cand] for q in cand]
        b = [c[q] for q in cand]
        sol = gauss(A, b)
        if sol is not None:
            mu = [F(0)]*n
            for q, v in zip(cand, sol): mu[q] = v
            if all(v >= 0 for v in sol):
                ok = all((sum(G[q][q2]*mu[q2] for q2 in range(n)) - c[q]) >= 0 for q in range(n))
                if ok:
                    S = sum(c[q]*mu[q] for q in range(n))
                    return S, mu, cand
        cand = cand[:-1]
    return None, None, []
