#!/usr/bin/env python3
"""Self-contained exact verifier for the two witnesses.
Certificate format: kernels p^r (rational, symmetric, sum 1), weights lam_r>0 sum 1,
primal w^r on [0,N) (w^r_j := 1 for j>=N), dual y on [0,N].
Checks (all exact, fractions):
 (P) every covering row q in [0,N]: sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1
 (D) y >= 0 and |1 - z|^2 = N - sum_r lam_r |w^r|^2 with z_j = sum_r lam_r (p^r * y)_j, j<N
Then S = N - |1-z|^2 exactly (primal feasible + equal objectives = optimality),
D := |1-z|^2, P := sum_r lam_r sum_i (p^r_i)^2, ab = P(m-2D).
A witness with ab < 8/9 refutes the floor; a witness gives a certified upper bound on inf_m."""
from fractions import Fraction as F

def build(kernels, weights, m, L):
    N=L*m
    # Bmix[j][q] = sum_r lam_r p^r_{j-q}
    Bmix=[[F(0)]*(N+1) for _ in range(N)]
    for p,w in zip(kernels,weights):
        for j in range(N):
            for i in range(m):
                q=j-i
                if 0<=q<=N: Bmix[j][q]+=F(w)*F(p[i])
    return Bmix

def check(name,m,L,kernels,weights,w,y,verbose=True):
    N=L*m
    assert len(kernels)==len(weights)
    assert all(F(x)>0 for x in weights), "weights must be >0"
    assert sum(F(x) for x in weights)==1, "weights must sum to 1"
    for p in kernels:
        assert len(p)==m and sum(F(x) for x in p)==1
        assert all(F(p[i])>=0 for i in range(m)), "p>=0"
        assert all(F(p[i])==F(p[m-1-i]) for i in range(m)), "symmetric"
    assert len(w)==len(kernels) and all(len(wv)==N for wv in w) and len(y)==N+1
    # (P) covering
    minrow=None; bad=0
    for q in range(N+1):
        s=F(0)
        for r,(p,lam) in enumerate(zip(kernels,weights)):
            for i in range(m):
                j=q+i
                val=F(1) if j>=N else F(w[r][j])
                s+=F(lam)*F(p[i])*val
        if minrow is None or s<minrow: minrow=s
        if s<1: bad+=1
    # (D) dual
    assert all(F(t)>=0 for t in y), "dual y must be >=0"
    Bmix=build(kernels,weights,m,L)
    # D = sum_r lam_r |1 - z^r|^2, z^r_j = sum_q B_r[j][q] y_q  (dual is a single shared y)
    D=F(0)
    for r,(p,lam) in enumerate(zip(kernels,weights)):
        Br=[[F(0)]*(N+1) for _ in range(N)]
        for j in range(N):
            for i in range(m):
                q=j-i
                if 0<=q<=N: Br[j][q]+=F(p[i])
        zr=[sum(Br[j][q]*F(y[q]) for q in range(N+1)) for j in range(N)]
        D+=F(lam)*sum((1-zr[j])**2 for j in range(N))
    Sdual=N-D
    Sprimal=sum(F(lam)*sum(F(x)**2 for x in w[r]) for r,lam in enumerate(weights))
    P=sum(F(lam)*sum(F(x)**2 for x in p) for p,lam in zip(kernels,weights))
    ab=P*(F(m)-2*D)
    ok = (bad==0) and (Sdual==Sprimal) and all(F(t)>=0 for t in y)
    if verbose:
        print(f"[{name}] m={m} L={L} N={N} R={len(kernels)}")
        print(f"   covering rows violated : {bad}   min row = {minrow}")
        print(f"   dual y>=0              : {all(F(t)>=0 for t in y)}")
        print(f"   S primal = sum lam|w|^2 = {Sprimal}")
        print(f"   S dual  = N - |1-z|^2   = {Sdual}")
        print(f"   P = {P} ; a=mP = {F(m)*P}")
        print(f"   D = {D}")
        print(f"   b = 1+2(S-N)/m = {1+2*(Sprimal-N)/F(m)}")
        print(f"   ab = {ab} = {float(ab):.16f}   vs 8/9 = {8/9:.16f}  diff = {float(ab)-8/9:+.6f}")
        print(f"   VERDICT: {'CERTIFICATE VALID' if ok else 'INVALID'}")
        print()
    return ok,ab

if __name__=="__main__":
    # witness 1: m=5, L=3, R=2
    s1,t1=F(21,200),F(57,200); s2,t2=F(1,3),F(1,7); lam=F(17,20)
    p1=[s1,t1,1-2*s1-2*t1,t1,s1]; p2=[s2,t2,1-2*s2-2*t2,t2,s2]
    import json
    W=json.load(open('witnesses.json'))
    for name in ["m5_L3","m5_L8","m6_L3","m4_L6"]:
        rec=W[name]
        check(name,rec['m'],rec['L'],rec['kernels'],rec['weights'],
              [[F(x) for x in wv] for wv in rec['w_components']],[F(x) for x in rec['y_dual']])
