"""Thm 5.2 (the commuting operator) of "The Weight Between and the Exit Line" v4: two questions.

(a) Is the entrywise identity [C_R, T_R] = 0 true on the paper's own chain?  The paper is careful to
    quote an *eigenvector residual*, not an operator norm — this script shows why that care was
    necessary: the operator norm of the finite-window commutator is dominated by an artefact at the
    FAR end of the truncation and grows with the window size, while the interior part is 1e-13.
(b) Does the identity follow from h(k)^2 = E(k)^2 I alone?  No.  Add a next-nearest-cell hop: h^2 = E^2 I
    still holds (E^2 = |q|^2 - u^2 for any q(k)), but T then has a bond across the cut with weight
    1/2(-2 + 0 + 1) = -1/2, T is no longer block diagonal, and the commutator is O(1) in the interior.
    The paper says "nearest-cell hopping" in Sec. 5.5 item 4 but not in the theorem.
"""
import numpy as np

def block_q(qfun, u, L, N=6000):
    ks = 2*np.pi*(np.arange(N)+0.5)/N
    q = qfun(ks); E = np.sqrt(np.abs(q)**2 - u*u + 0j)
    P = np.empty((N, 2, 2), complex)
    P[:, 0, 0] = 0.5*(1 - 1j*u/E); P[:, 1, 1] = 0.5*(1 + 1j*u/E)
    P[:, 0, 1] = -0.5*q/E; P[:, 1, 0] = -0.5*np.conj(q)/E
    d = np.arange(-(L-1), L)
    G = np.einsum('dk,kab->dab', np.exp(1j*np.outer(d, ks)), P)/N
    C = np.zeros((2*L, 2*L), complex)
    for c in range(L):
        for cp in range(L):
            C[2*c:2*c+2, 2*cp:2*cp+2] = G[c-cp+L-1]
    return C

def T_full(L, v, w, u, t2=0.0):
    """T_ij = (1/2)(x_i + x_j + 1) H_ij on the window's cells, with an optional two-cell hop."""
    T = np.zeros((2*L, 2*L), complex)
    def put(ci, ai, cj, aj, h):
        if 0 <= ci < L and 0 <= cj < L:
            T[2*ci+ai, 2*cj+aj] += 0.5*(ci + cj + 1)*h
    for c in range(L):
        put(c, 0, c, 0, 1j*u); put(c, 1, c, 1, -1j*u)
        put(c, 0, c, 1, v);    put(c, 1, c, 0, v)
        if c < L-1:
            put(c, 1, c+1, 0, w); put(c+1, 0, c, 1, w)
        if c < L-2 and t2:
            put(c, 0, c+2, 1, t2); put(c+2, 1, c, 0, t2)
    return T

v, w, u = 0.5, 1.0, 0.4
q0 = lambda k: v + w*np.exp(-1j*k)
q2 = lambda k: v + w*np.exp(-1j*k) + 0.3*np.exp(-2j*k)

print("(a) the paper's own chain: where does the finite-window commutator live?")
for L in (40, 80, 120):
    C = block_q(q0, u, L); T = T_full(L, v, w, u)
    K = C@T - T@C
    inner = np.linalg.norm(K[2*5:2*min(25, L), 2*5:2*min(25, L)])
    print(f"    L={L:4d}   ||[C_R,T_R]|| = {np.linalg.norm(K):9.3e}   interior cells [5,25): {inner:.2e}")

print("\n(b) h^2 = E^2 I alone is not enough: add a next-nearest-cell hop")
for name, qf, t2 in [("nearest cell only", q0, 0.0), ("two-cell hop t2 = 0.3", q2, 0.3)]:
    L = 60
    C = block_q(qf, u, L); T = T_full(L, v, w, u, t2)
    K = C@T - T@C
    inner = np.linalg.norm(K[2*10:2*30, 2*10:2*30])
    print(f"    {name:24s} ||K|| = {np.linalg.norm(K):9.3e}   interior cells [10,30): {inner:9.3e}")
print("\n    (E(k)^2 = |q(k)|^2 - u^2 holds for every q, so both rows satisfy the paper's")
print("     hypothesis h(k)^2 = E(k)^2 I. What fails is T = T_L + T_R: the crossing bond")
print("     (-2,b)-(0,a) has weight (1/2)(-2 + 0 + 1) = -1/2, not 0.)")
