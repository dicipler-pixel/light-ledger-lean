from fractions import Fraction as F
import json, random

def solve(M,rhs):
    n=len(M); A=[row[:]+[rhs[i]] for i,row in enumerate(M)]
    for c in range(n):
        piv=next((r for r in range(c,n) if A[r][c]!=0),None)
        if piv is None: raise ZeroDivisionError(c)
        A[c],A[piv]=A[piv],A[c]; pv=A[c][c]; A[c]=[x/pv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]; A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return [A[i][n] for i in range(n)]

def exact_S(m,L,lam,ps):
    N=L*m
    B=[[[F(0)]*N for _ in range(N)] for _ in ps]
    for r,p in enumerate(ps):
        for q in range(N):
            for i in range(m):
                j=q+i
                if j<N: B[r][q][j]=p[i]
    M=[[F(0)]*N for _ in range(N)]
    for r in range(len(ps)):
        for a in range(N):
            for c in range(a,N):
                s=sum(B[r][a][j]*B[r][c][j] for j in range(N))
                if s:
                    M[a][c]+=lam[r]*s
                    if c!=a: M[c][a]+=lam[r]*s
    b=[sum(lam[r]*sum(B[r][q]) for r in range(len(ps))) for q in range(N)]
    act=list(range(N))
    while True:
        try: x=solve([[M[i][j] for j in act] for i in act],[b[i] for i in act])
        except ZeroDivisionError: act.pop(); continue
        if all(t>=0 for t in x): break
        act.pop(min(range(len(act)), key=lambda i: x[i]))
    y=[F(0)]*N
    for k,i in enumerate(act): y[i]=2*x[k]
    S=sum(b[i]*y[i] for i in range(N))/2
    P=sum(lam[r]*sum(v*v for v in ps[r]) for r in range(len(ps)))
    return S,P,N

print("=== verifying m1's four witnesses with my own exact solver ===")
d=json.load(open('.ultramath/smx3gqycu/m1/witnesses.json'))
for k,v in d.items():
    if not (isinstance(v,dict) and 'kernels' in v): continue
    m=v['m']; L=v['L']
    lam=[F(s) for s in v['weights']]
    ps=[[F(s) for s in kern] for kern in v['kernels']]
    S,P,N=exact_S(m,L,lam,ps)
    ab=P*(m+2*S-2*N)
    claim=F(v.get('ab_claim') or v.get('ab'))
    print(f"  {k}: m={m} L={L} | my ab = {float(ab):.16f} | claimed = {float(claim):.16f} | EQUAL: {ab==claim} | D=N-S={float(N-S):.10f} | m/2={m/2}")

print()
print("=== m6 Theorem A: is D = N-S <= (m-1)/2 (odd) or (2m-3)/4 (even), uniformly in L? ===")
random.seed(7)
worst=[]
for m in [3,4,5,6,7,8]:
    bound=F(m-1,2) if m%2 else F(2*m-3,4)
    mx=None
    for trial in range(6):
        R=random.randint(1,max(1,m//2))
        ps=[]
        for r in range(R):
            half=(m+1)//2
            v=[F(0)]*m
            cuts=sorted(random.sample(range(1,half+1),min(half,max(1,half-1)))) if half>1 else [half]
            # random monotonically decreasing symmetric kernel
            vals=[]; prev=F(1)
            for c in cuts[:-1]+[half]:
                x=F(random.randint(0,7),random.randint(1,12))*prev
                x=min(x,prev); vals.append(x); prev=x
            for t,x in enumerate(vals):
                v[t]=x; v[m-1-t]=x
            s=sum(v)
            if s==0: v[m//2]=F(1); s=1
            ps.append([x/s for x in v])
        lam=[F(1,R)]*R
        for L in [1,2,3]:
            S,P,N=exact_S(m,L,lam,ps)
            D=N-S
            if mx is None or D>mx: mx=D
    ok = mx<=bound
    print(f"  m={m}: max D over my random systems = {float(mx):.6f} ; bound = {float(bound):.4f} ; holds: {ok} ; m/2 = {m/2}")
print()
print("=== m6 sharpness claim: odd-m centre delta has D=(m-1)/2 ===")
for m in [3,5,7]:
    v=[F(0)]*m; v[m//2]=F(1)
    for L in [1,2,3]:
        S,P,N=exact_S(m,L,[F(1)],[v])
        print(f"  m={m} (delta kernel), L={L}: D = {float(N-S):.10f}  vs (m-1)/2 = {(m-1)/2}")
