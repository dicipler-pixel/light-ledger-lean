import numpy as np
from fractions import Fraction as F
from scipy.optimize import minimize

def kernel_std(m, s, t):
    if m % 2 == 1:
        u = 1.0 - 2*s - 2*t
        return np.array([s, t, u, t, s])
    else:
        u = 0.5 - s - t
        return np.array([s, t, u, u, t, s])

def matrices(m, L, mix):
    """A (N x R*N) with A w >= beta ; Qdiag per column; M = A Q^-1 A^T."""
    N = L*m; R = len(mix)
    A = np.zeros((N, R*N)); beta = np.ones(N)
    for qi in range(N):
        for r,(lam,p) in enumerate(mix):
            for i in range(m):
                j = qi + i
                if j < N: A[qi, r*N + j] += lam*p[i]
                else:     beta[qi] -= lam*p[i]
    qinv = np.concatenate([np.full(N, 1.0/lam) for lam,p in mix])
    M = (A*qinv[None,:])@A.T
    return A, beta, qinv, M, N, R

def S_num(m, L, mix):
    A, beta, qinv, M, N, R = matrices(m,L,mix)
    f  = lambda mu: -(beta@mu - 0.5*mu@(M@mu))
    jac= lambda mu: -(beta - M@mu)
    res = minimize(f, np.zeros(N), jac=jac, method='L-BFGS-B', bounds=[(0,None)]*N,
                   options=dict(maxiter=50000, ftol=1e-22, gtol=1e-18, maxfun=100000))
    mu = np.maximum(res.x,0.0)
    w = qinv*0 
    Qd = np.concatenate([np.full(N, lam) for lam,p in mix])
    w = (A.T@mu)/Qd
    obj = float(np.sum(Qd*w*w))
    return obj, mu, w, A, beta, qinv, N, R

def S_exact(m, L, mix):
    """mix of rational (lam, p). returns (S, ok, mu, w) all Fractions."""
    A, beta, qinv, M, N, R = matrices(m,L,mix)
    obj, mu, w, A, beta, qinv, N, R = S_num(m,L,mix)
    act = [i for i in range(N) if mu[i] > 1e-9*np.maximum(1.0, np.abs(mu).max())]
    # exact solve on active set
    if not act: return F(0), False, [], []
    Ai = [[F(0)]*len(act) for _ in act]
    for a,q in enumerate(act):
        for b,q2 in enumerate(act):
            Ai[a][b] = F(float(M[q,q2])).limit_denominator(10**9)
    bi = [F(float(beta[q])).limit_denominator(10**9) for q in act]
    # gaussian elimination
    n=len(act); Mx=[row[:]+[bi[i]] for i,row in enumerate(Ai)]
    sing=False
    for c in range(n):
        piv=None
        for r in range(c,n):
            if Mx[r][c]!=0: piv=r;break
        if piv is None: sing=True; break
        Mx[c],Mx[piv]=Mx[piv],Mx[c]
        pv=Mx[c][c]
        Mx[c]=[x/pv for x in Mx[c]]
        for r in range(n):
            if r!=c and Mx[r][c]!=0:
                f=Mx[r][c]; Mx[r]=[a-f*b for a,b in zip(Mx[r],Mx[c])]
    if sing: return None, False, None, None
    muA=[Mx[i][n] for i in range(n)]
    if any(x<0 for x in muA): return None, False, None, None
    mufull={act[i]:muA[i] for i in range(n)}
    # exact A, beta with Fractions
    Af=[[] for _ in range(N)]
    for qi in range(N):
        row=[]
        for r,(lam,p) in enumerate(mix):
            for j in range(N):
                i=j-qi
                row.append(lam*p[i] if (0<=i<m) else F(0))
        Af[qi]=row
    Ntot=R*N
    bf=[F(1)-sum(lam*p[i] for r,(lam,p) in enumerate(mix) for i in range(m) if qi+i>=N)
        for qi in range(N)]
    Qd=[lam for r,(lam,p) in enumerate(mix) for j in range(N)]
    w=[F(0)]*Ntot
    for q,mq in mufull.items():
        for c in range(Ntot):
            if Af[q][c]!=0: w[c]+= mq*Af[q][c]/Qd[c]
    obj=sum(Qd[c]*w[c]*w[c] for c in range(Ntot))
    ok=True
    for qi in range(N):
        if sum(Af[qi][c]*w[c] for c in range(Ntot)) < bf[qi]: ok=False;break
    # dual value check
    dual=sum(mufull[q]*bf[q] for q in mufull)-F(1,2)*sum(mufull[q1]*sum(F(float(M[q1,q2])).limit_denominator(10**9)*mufull[q2] for q2 in mufull) for q1 in mufull)
    return obj, ok and (2*dual==obj), mufull, w

def ab_num(m,L,mix):
    N=L*m
    S,mu,w,A,beta,qinv,N,R = S_num(m,L,mix)
    P=sum(lam*float(np.dot(np.array([float(x) for x in p]),np.array([float(x) for x in p]))) for lam,p in mix)
    return P*(m+2*S-2*N), S, P

def S_fast(m, L, mix):
    """fast dual NNLS solve of the S-QP; returns (S, mu)."""
    from scipy.optimize import nnls
    A, beta, qinv, M, N, R = matrices(m,L,mix)
    e,U = np.linalg.eigh(M)
    e = np.maximum(e,0.0)
    B = (np.sqrt(e)[:,None])*U.T              # B^T B = M
    Bt = B.T
    d = np.linalg.pinv(Bt)@beta               # so that B^T d = beta (in range)
    mu,_ = nnls(B, d, maxiter=200*N)
    Qd = np.concatenate([np.full(N, lam) for lam,p in mix])
    w = (A.T@mu)/Qd
    obj = float(np.sum(Qd*w*w))
    return obj, mu
