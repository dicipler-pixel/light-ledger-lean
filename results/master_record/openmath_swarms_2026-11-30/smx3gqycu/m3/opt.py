import numpy as np, core, sys
from scipy.optimize import minimize

def kernel(m,s,t):
    if m==4: return np.array([s,0.5-s,0.5-s,s])
    if m==5:
        return np.array([s,t,1-2*s-2*t,t,s])
    if m==6:
        return np.array([s,t,0.5-s-t,0.5-s-t,t,s])
    if m==7:
        return np.array([s,t,0.5-0.0-s-t,1-2*s-2*t-0.5+0.5,0.5-s-t,t,s])*0  # unused
    # general even m
    u=0.5-s-t
    half=[s,t,u]
    p=np.zeros(m)
    for i in range(m//2): p[i]=p[m-1-i]=half[i]
    tot=p.sum()
    return p/tot

def unpack(z,m,R):
    kerns=[]; aa=[]
    for r in range(R):
        w=np.exp(z[3*r:3*r+3]-z[3*r:3*r+3].max()); w=w/w.sum()*0.5
        aa.append(w); kerns.append(kernel(m,w[0],w[1]))
    b=np.exp(z[3*R:3*R+R]-z[3*R:3*R+R].max()); b=b/b.sum()
    return kerns,list(b),aa

def obj(z,m,R):
    kerns,lams,_=unpack(z,m,R)
    try:
        v=core.ab_float(m,m,kerns,lams)[0]
    except Exception as e:
        return 1e3
    return v if np.isfinite(v) else 1e3

def run(m,R,nstarts=40,seed=0):
    rs=np.random.RandomState(seed); n=4*R
    best=(9,None)
    for k in range(nstarts):
        z0=rs.randn(n)
        res=minimize(obj,z0,args=(m,R),method='Nelder-Mead',
                     options=dict(maxiter=2000,maxfev=4000,xatol=1e-9,fatol=1e-12))
        if res.fun<best[0]: best=(res.fun,np.array(res.x).ravel())
    z=best[1]
    for _ in range(4):
        res=minimize(obj,z,args=(m,R),method='Nelder-Mead',
                     options=dict(maxiter=4000,maxfev=8000,xatol=1e-12,fatol=1e-14))
        z=np.array(res.x).ravel()
    kerns,lams,_=unpack(z,m,R)
    return float(obj(z,m,R)),kerns,lams

if __name__=="__main__":
    m=int(sys.argv[1]); R=int(sys.argv[2]); ns=int(sys.argv[3]) if len(sys.argv)>3 else 40
    f,kerns,lams=run(m,R,ns)
    print("m",m,"R",R,"float ab",f)
    print("kerns",[ [round(float(x),9) for x in k] for k in kerns])
    print("lams",[round(float(x),9) for x in lams])
