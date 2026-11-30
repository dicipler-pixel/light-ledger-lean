from fractions import Fraction as F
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

def check(m,L,lam,ps,label=""):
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
    act=list(range(N)); dropped=[]
    while True:
        try:
            x=solve([[M[i][j] for j in act] for i in act],[b[i] for i in act])
        except ZeroDivisionError:
            # singular: drop a coordinate with zero rhs contribution
            act.pop(); dropped.append('sing'); continue
        if all(t>=0 for t in x): break
        w=min(range(len(act)), key=lambda i: x[i]); dropped.append(act[w]); act.pop(w)
    y=[F(0)]*N
    for k,i in enumerate(act): y[i]=2*x[k]
    S=sum(b[i]*y[i] for i in range(N))/2
    P=sum(lam[r]*sum(v*v for v in ps[r]) for r in range(len(ps)))
    c=[[sum(y[q]*ps[r][j-q] for q in range(N) if 0<=j-q<m) for j in range(N)] for r in range(len(ps))]
    wv=[[c[r][j]/2 for j in range(N)] for r in range(len(ps))]
    S2=sum(lam[r]*sum(wv[r][j]**2 for j in range(N)) for r in range(len(ps)))
    cov=[sum(lam[r]*sum(ps[r][i]*(wv[r][q+i] if q+i<N else F(1)) for i in range(m)) for r in range(len(ps))) for q in range(N+1)]
    ab=P*(m+2*S-2*N)
    print(f"{label} m={m} L={L}: S={float(S):.12f} energy(w)={float(S2):.12f} EQUAL={S==S2} | cov min={float(min(cov)):.10f} all>=1={all(v>=1 for v in cov)} | ab={float(ab):.12f} margin={float(ab-F(8,9)):+.6f}" + (f" | dropped={dropped}" if dropped else ""))
    return ab

p1=[F(31,200),F(11,50),F(1,4),F(11,50),F(31,200)]
p2=[F(0),F(59,500),F(191,250),F(59,500),F(0)]
lam5=[F(29,32),F(3,32)]
q1=[F(23,200),F(23,200),F(27,100),F(27,100),F(23,200),F(23,200)]
q2=[F(1,5),F(1,5),F(1,10),F(1,10),F(1,5),F(1,5)]
lam6=[F(7,10),F(3,10)]
print("=== m=5 witness across L (is ab nonincreasing in L, as m8 claims, or increasing, as d2 claimed?) ===")
vals=[check(5,L,lam5,[p1,p2]) for L in [1,2,3,4]]
print("   ab sequence:", [f"{float(v):.6f}" for v in vals], " nonincreasing:", all(vals[i+1]<=vals[i] for i in range(len(vals)-1)))
print()
print("=== m=6 witness across L ===")
vals6=[check(6,L,lam6,[q1,q2]) for L in [1,2,3]]
print("   ab sequence:", [f"{float(v):.6f}" for v in vals6], " nonincreasing:", all(vals6[i+1]<=vals6[i] for i in range(len(vals6)-1)))
