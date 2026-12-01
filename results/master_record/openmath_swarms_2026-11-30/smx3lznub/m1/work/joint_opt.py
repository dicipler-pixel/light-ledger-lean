import importlib.util,sys,time,math,pickle
import numpy as np
from scipy.optimize import nnls,minimize
sp=importlib.util.spec_from_file_location('s','work/sidon_numerical_search.py');s=importlib.util.module_from_spec(sp);sys.modules['s']=s;sp.loader.exec_module(s)
L=4

def boundary(kernels,lam):
    R=len(kernels);m=len(kernels[0]);n=L*m
    A=np.zeros((n,R*n));c=np.ones(n)
    for q in range(n):
        for r,(p,la) in enumerate(zip(kernels,lam)):
            cnt=min(m,n-q)
            A[q,r*n+q:r*n+q+cnt]=la*p[:cnt]
            c[q]-=la*p[cnt:].sum()
    B=np.concatenate([A[:,r*n:(r+1)*n]/math.sqrt(lam[r]) for r in range(R)],axis=1)
    G=B@B.T
    try:
        chol=np.linalg.cholesky(G);target=np.linalg.solve(chol,c);nnls_matrix=.5*chol.T
    except np.linalg.LinAlgError:
        Q,Rmat=np.linalg.qr(B.T,mode='reduced');target_coeff=np.linalg.solve(Rmat.T,c);target=Q@target_coeff
        nnls_matrix=.5*B.T
    y,_=nnls(nnls_matrix,target,maxiter=100*n)
    y=s.polish_dual_active_set(G,c,y)
    aty=A.T@y;blocks=[];primal=0.
    for r,la in enumerate(lam):
        w=aty[r*n:(r+1)*n]/(2*la);blocks.append(w);primal+=la*w@w
    a=m*sum(lam[r]*(kernels[r]@kernels[r]) for r in range(R));b=1+2*(primal/m-L)
    return a,b,np.array(blocks),y,A,c,G

def unpack(x,R,m):
    hs=[];off=0
    for r in range(R):
        z=x[off:off+m//2];off+=m//2;z=z-z.max();e=np.exp(z);h=.5*e/e.sum();hs.append(h)
    z=x[off:off+R];z=z-z.max();e=np.exp(z);lam=e/e.sum()
    kernels=[np.r_[h,h[::-1]] for h in hs]
    return hs,kernels,lam

def fg(x,R,m,needParts=False):
    hs,kernels,lam=unpack(x,R,m);a,b,ws,y,A,c,G=boundary(kernels,lam);n=L*m
    dPhi_dp=[-lam[r]*np.array([sum(y[q]*ws[r][j] for q in range(max(0,j-m+1),min(j,n-1)+1)) for j in range(m)]) for r in range(R)]
    # q+i=j, q in 0..n-1, i in 0..m-1; w_j=1 for j>=n
    dPhi_dp=[]
    for r in range(R):
        ext=np.r_[ws[r],np.ones(m-1)]
        dPhi_dp.append(-lam[r]*np.array([sum(y[q]*ext[q+i] for q in range(n)) for i in range(m)]))
    dPhi_dl=np.array([ws[r]@ws[r]-sum(y[q]*sum(kernels[r][i]*(ws[r][q+i] if q+i<n else 1.) for i in range(m)) for q in range(n)) for r in range(R)])
    da_dp=[2*m*lam[r]*kernels[r] for r in range(R)]
    da_dl=np.array([m*(kernels[r]@kernels[r]) for r in range(R)])
    # log sqrt(ab), derivatives wrt full p then lambda
    gp=[.5*(da_dp[r]/a+(2/m)*dPhi_dp[r]/b) for r in range(R)]
    gl=.5*(da_dl/a+(2/m)*dPhi_dl/b)
    gx=np.empty_like(x);off=0
    for r,h in enumerate(hs):
        gh=gp[r][:m//2]+gp[r][m//2:][::-1]
        gx[off:off+m//2]=h*(gh-2*(h@gh));off+=m//2
    gx[off:off+R]=lam*(gl-lam@gl)
    f=.5*math.log(a*b)
    if needParts:return f,gx,(a,b,kernels,lam,ws,y)
    return f,gx

if __name__=='__main__':
    R=int(sys.argv[1]) if len(sys.argv)>1 else 8;m=int(sys.argv[2]) if len(sys.argv)>2 else 32
    if m==32 and R==8:
        kernels,lam=s.stored_candidates()[8]
    elif R<=8 and m==32:
        kernels,lam=s.stored_candidates()[R]
    else:
        kernels,lam=s.stored_candidates()[8]
        kernels=kernels[:R];lam=lam[:R];lam=lam/lam.sum()
        if m!=32:
            fac=m//32;assert fac*32==m
            kernels=[np.repeat(p/fac,fac) for p in kernels]
    hs=[p[:m//2] for p in kernels]
    zs=[np.log(h/h.sum()) for h in hs]
    x=np.r_[*zs,np.log(lam)]
    if len(sys.argv)>4 and sys.argv[4]=='continue':
        with open(f'work/joint_R{R}_m{m}.pkl','rb') as inp:x=pickle.load(inp)['x']
    if len(sys.argv)>3 and sys.argv[3]=='check':
        f,g=fg(x,R,m);print('f,g norm',f,np.linalg.norm(g))
        for j in [0,1,13,m//2,m//2+3,len(x)-2]:
            e=np.zeros(len(x));e[j]=1e-6
            fd=(fg(x+e,R,m)[0]-fg(x-e,R,m)[0])/2e-6
            print(j,g[j],fd,g[j]-fd)
        sys.exit()
    hist=[];t=time.time();counter=[0]
    def fun(x):
        counter[0]+=1
        f,g=fg(x,R,m)
        if counter[0]%20==0:
            print(counter[0],math.exp(f),np.linalg.norm(g),'sec',time.time()-t,flush=True)
            hist.append((counter[0],f,x.copy()))
        return f,g
    res=minimize(fun,x,jac=True,method='L-BFGS-B',options={'maxiter':int(sys.argv[3]) if len(sys.argv)>3 else 1000,'ftol':1e-15,'gtol':1e-9,'maxcor':30,'maxls':40})
    f,g,parts=fg(res.x,R,m,True)
    print(res.message,'nit',res.nit,'nfev',res.nfev,'f',f,'gamma',math.exp(f),'a,b',parts[:2],flush=True)
    with open(f'work/joint_R{R}_m{m}.pkl','wb') as out:pickle.dump({'x':res.x,'result':res,'parts':parts},out)
