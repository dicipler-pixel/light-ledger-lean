import numpy as np, time, sys
from fast import basis_forms, build_GH, lh_nnls, make_P
from scipy.optimize import minimize

def make_F(m,L):
    N=L*m; G,h=basis_forms(m,N); Pm=make_P(m)
    def F(terms):
        Gt,ht,P=build_GH(G,h,terms,Pm)
        mu,res=lh_nnls(Gt,ht,N)
        return P*(m-res/2.0)
    return F

def boxes(m):
    out=[]
    ws=range(2,m+1,2) if m%2==0 else range(1,m+1,2)
    for w in ws:
        p=np.zeros(m); s=(m-w)//2; p[s:s+w]=1.0/w
        out.append(p)
    return out

m=int(sys.argv[1]); L=int(sys.argv[2])
F=make_F(m,L); bs=boxes(m)
# R=1 grid (definitive for R=1)
best1=(9,None)
for i in range(0,61):
    for j in range(0,61-i):
        s=i/120.0; t=j/120.0
        f=F([(1.0,s,t)])
        if f<best1[0]: best1=(f,(s,t))
print(f"m={m} L={L} R=1 grid best F={best1[0]:.9f} at {best1[1]}",flush=True)
# nested-box mixtures with R up to floor(m/2): optimize lambda by scan/NM
R=min(len(bs),m//2)
def lamobj(v):
    v=np.abs(np.array(v,float)); v=np.append(v,1.0); v=v/v.sum()
    return F([(v[r],bs[r][0],bs[r][1]) for r in range(R)])
best=(9,None)
rng=np.random.default_rng(3)
for trial in range(30):
    v0=rng.random(R-1) if trial else np.array([l**3 for l in range(1,R+1)])[1:].astype(float)
    r=minimize(lamobj,v0,method='Nelder-Mead',options=dict(xatol=1e-11,fatol=1e-14,maxfev=1500))
    if r.fun<best[0]: best=(r.fun,r.x)
v=np.abs(np.array(best[1],float)); v=np.append(v,1.0); v/=v.sum()
print(f"m={m} L={L} box-mixture R={R} best F={best[0]:.9f} lam={np.round(v,6)}",flush=True)
l3=np.array([l**3 for l in range(1,R+1)],float); l3/=l3.sum()
print("   l^3 weights F=", F([(l3[r],bs[r][0],bs[r][1]) for r in range(R)]), " lam=",np.round(l3,6))
