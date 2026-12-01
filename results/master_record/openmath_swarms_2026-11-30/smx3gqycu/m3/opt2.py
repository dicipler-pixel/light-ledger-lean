import numpy as np, core, opt
from scipy.optimize import minimize
from fractions import Fraction as Fr

def rat(m,k):
    if m==5:
        a=Fr(float(k[0])).limit_denominator(20000); b=Fr(float(k[1])).limit_denominator(20000)
        c=1-2*a-2*b
        if c<0 or a+b>Fr(1,2): return None
        return [a,b,c,b,a]
    if m==6:
        a=Fr(float(k[0])).limit_denominator(20000); b=Fr(float(k[1])).limit_denominator(20000)
        u=Fr(1,2)-a-b
        if u<0: return None
        return [a,b,u,u,b,a]
    if m==4:
        a=Fr(float(k[0])).limit_denominator(20000)
        if a<0 or a>Fr(1,2): return None
        return [a,Fr(1,2)-a,Fr(1,2)-a,a]
    return None

def obj_exact(z,m,R):
    kerns,lams,_=opt.unpack(z,m,R)
    kq=[rat(m,k) for k in kerns]
    if any(k is None for k in kq): return 50.0
    lq=[Fr(float(x)).limit_denominator(20000) for x in lams]
    t=sum(lq)
    if any(x<=0 for x in lq): return 50.0
    lq=[x/t for x in lq]
    ab,S,P=core.ab_exact(m,m,kq,lq)
    if ab is None: return 50.0
    return float(ab)

def run(m,R,nstarts=15,seed=0):
    rs=np.random.RandomState(seed); n=4*R; best=(99,None)
    for k in range(nstarts):
        z0=rs.randn(n)
        res=minimize(obj_exact,z0,args=(m,R),method='Nelder-Mead',
                     options=dict(maxiter=1200,maxfev=1500,xatol=1e-8,fatol=1e-10))
        if res.fun<best[0]: best=(float(res.fun),np.array(res.x).ravel()); print("  start",k,"best",round(best[0],7),flush=True)
    return best
if __name__=="__main__":
    import sys
    m=int(sys.argv[1]); R=int(sys.argv[2]); ns=int(sys.argv[3])
    b=run(m,R,ns,seed=m*10+R)
    kerns,lams,_=opt.unpack(b[1],m,R)
    print("FINAL m",m,"R",R,"exact ab",b[0])
    print("kerns",[[str(x) for x in rat(m,k)] for k in kerns])
    print("floats",[[round(float(x),8) for x in k] for k in kerns],[round(float(x),8) for x in lams])
