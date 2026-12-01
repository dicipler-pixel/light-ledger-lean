import importlib.util,sys,time,math,pickle,numpy as np
from scipy.optimize import minimize
sp=importlib.util.spec_from_file_location('j','work/joint_opt.py');j=importlib.util.module_from_spec(sp);sys.modules['j']=j;sp.loader.exec_module(j)
with open('work/joint_R8_m32.pkl','rb') as f:base=pickle.load(f)['parts']
kernels=[x.copy() for x in base[2]];lam=base[3].copy();m=32
kind=sys.argv[1] if len(sys.argv)>1 else 'uniform';seed=int(sys.argv[2]) if len(sys.argv)>2 else 1
rng=np.random.default_rng(seed)
if kind=='uniform':new=np.ones(m)/m
elif kind.startswith('dup'):new=kernels[int(kind[3:])%8].copy()
elif kind=='random':
 z=rng.normal(0,2,m//2);h=np.exp(z);h=h/(2*h.sum());new=np.r_[h,h[::-1]]
elif kind=='delta':
 new=np.zeros(m);new[m//2-1:m//2+1]=.5
newweight=.003
kernels.append(new);lam=np.r_[lam*(1-newweight),newweight]
zs=[np.log(p[:m//2]/p[:m//2].sum()) for p in kernels];x=np.r_[*zs,np.log(lam)]
R=9;t=time.time();counts=[0];best=[1e9,None]
def fun(x):
 counts[0]+=1;f,g=j.fg(x,R,m)
 if f<best[0]:best[:]=[f,x.copy()]
 if counts[0]%100==0:print(counts[0],math.exp(f),np.linalg.norm(g),'sec',time.time()-t,flush=True)
 return f,g
res=minimize(fun,x,jac=True,method='L-BFGS-B',options={'maxiter':int(sys.argv[3]) if len(sys.argv)>3 else 700,'ftol':1e-15,'gtol':1e-9,'maxcor':40,'maxls':40})
f,g,parts=j.fg(best[1],R,m,True)
print(kind,seed,res.message,'best gamma',math.exp(f),'a,b',parts[:2],flush=True)
with open(f'work/grow_R9_{kind}_{seed}.pkl','wb') as out:pickle.dump({'x':best[1],'result':res,'parts':parts},out)
