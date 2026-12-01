import numpy as np, json, sys
from fractions import Fraction as F

def rat_kernel(m, p, D=10**4):
    """round free entries to multiples of 1/D, middle determined exactly."""
    nf = (m-1)//2 if m%2 else m//2-1
    free = [F(round(float(p[i])*D), D) for i in range(nf)]
    mid = F(1) - 2*sum(free)
    if m%2: k = free + [mid] + free[::-1]
    else:   k = free + [mid/2, mid/2] + free[::-1]
    assert sum(k)==1 and all(x>=0 for x in k), (k,)
    return k

def rat_weights(lams, D=10**4):
    n=[max(1,int(round(float(l)*D))) for l in lams]
    d=sum(n)-D
    i=int(np.argmax(n)); n[i]-=d
    while n[i]<1: raise ValueError("weight rounding failed")
    if sum(n)!=D: raise ValueError
    return [F(x,D) for x in n]

def exact_S(m,L,mix_fl, act_hint=None):
    """mix_fl: list of (Fraction lam, list of Fractions p). Returns (S, mu, w, report)."""
    N=L*m; R=len(mix_fl)
    lam=[l for l,p in mix_fl]; P=[p for l,p in mix_fl]
    # A[q][c], c = r*N+j ; beta
    A=[[F(0)]*(R*N) for _ in range(N)]
    beta=[F(1)]*N
    for q in range(N):
        for r in range(R):
            for i in range(m):
                j=q+i
                if j<N: A[q][r*N+j]+=lam[r]*P[r][i]
                else:   beta[q]-=lam[r]*P[r][i]
    Q=[lam[r] for r in range(R) for j in range(N)]
    # M = A Q^-1 A^T
    M=[[F(0)]*N for _ in range(N)]
    for a in range(N):
        for b in range(a,N):
            s=F(0)
            for c in range(R*N):
                if A[a][c]!=0 and A[b][c]!=0: s+=A[a][c]*A[b][c]/Q[c]
            M[a][b]=s; M[b][a]=s
    # float solve for active set
    import scipy.optimize as so
    Mf=np.array([[float(x) for x in row] for row in M]); bf=np.array([float(x) for x in beta])
    e,U=np.linalg.eigh(Mf); e=np.maximum(e,0); B=(np.sqrt(e)[:,None])*U.T
    d=np.linalg.pinv(B.T)@bf
    mu0,_=so.nnls(B,d,maxiter=200*N)
    act=[q for q in range(N) if mu0[q]>1e-9*max(1.0,abs(mu0).max())]
    if act_hint is not None: act=act_hint
    # active-set iteration with mu' = mu/2 convention: M mu' = beta on active set, w = Q^-1 A^T mu'
    act=[q for q in range(N) if mu0[q]>1e-9*max(1.0,abs(mu0).max())]
    for it in range(4*N+10):
        n=len(act)
        if n==0: break
        Mx=[[M[act[i]][act[j]] for j in range(n)]+[beta[act[i]]] for i in range(n)]
        ok=True
        for c in range(n):
            piv=next((r for r in range(c,n) if Mx[r][c]!=0),None)
            if piv is None: ok=False; break
            Mx[c],Mx[piv]=Mx[piv],Mx[c]
            pv=Mx[c][c]; Mx[c]=[x/pv for x in Mx[c]]
            for r in range(n):
                if r!=c and Mx[r][c]!=0:
                    fa=Mx[r][c]; Mx[r]=[x-fa*y for x,y in zip(Mx[r],Mx[c])]
        if not ok: return None
        muA=[Mx[i][n] for i in range(n)]
        mu=[F(0)]*N
        for i,q in enumerate(act): mu[q]=muA[i]
        w=[F(0)]*(R*N)
        for c in range(R*N):
            w[c]=sum(mu[q]*A[q][c] for q in range(N))/Q[c]
        # primal value of constraint rows
        vals=[sum(A[q][c]*w[c] for c in range(R*N))-beta[q] for q in range(N)]
        negmu=[q for q in act if mu[q]<0]
        viol=[q for q in range(N) if vals[q]<0 and q not in act]
        if negmu:
            act.remove(min(negmu,key=lambda q:mu[q])); continue
        if viol:
            act.append(min(viol,key=lambda q:vals[q])); act.sort(); continue
        break
    S=sum(Q[c]*w[c]*w[c] for c in range(R*N))
    muD=[2*mu[q] for q in range(N)]
    dual=sum(muD[q]*beta[q] for q in range(N))-F(1,4)*sum(muD[a]*M[a][b]*muD[b] for a in range(N) for b in range(N))
    return S, mu, w, (S==dual, min(vals), it)

def certify(m,L,mix_num,D=10**4):
    """mix_num: list of (float lam, np array p). returns dict"""
    lams=[l for l,p in mix_num]
    lamsr=rat_weights(lams,D)
    mix_fl=[(lamsr[r], rat_kernel(m, mix_num[r][1], D)) for r in range(len(mix_num))]
    r=exact_S(m,L,mix_fl)
    if r is None: return dict(ok=False, why="dual certificate failed")
    S,mu,w,rep=r
    N=L*m
    P=sum(lam*sum(x*x for x in p) for lam,p in mix_fl)
    ab=P*(m+2*S-2*N)
    return dict(ok=True, S=S, P=P, ab=ab, N=N, mix=[[str(l),[str(x) for x in p]] for l,p in mix_fl],
                dual_eq=rep[0], min_slack=rep[1], mu=[str(x) for x in mu],
                w=[[str(x) for x in w[r*N:(r+1)*N]] for r in range(len(mix_fl))])
