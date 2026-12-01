import importlib.util,sys,time,math,pickle,numpy as np
from scipy.optimize import minimize
sp=importlib.util.spec_from_file_location('j','work/joint_opt.py');j=importlib.util.module_from_spec(sp);sys.modules['j']=j;sp.loader.exec_module(j)
seed=int(sys.argv[1]);R=int(sys.argv[2]) if len(sys.argv)>2 else 8;m=int(sys.argv[4]) if len(sys.argv)>4 else 32;rng=np.random.default_rng(seed)
z=rng.normal(0,1.5,(R,m//2));x=np.r_[z.ravel(),rng.normal(0,1,R)];t=time.time();count=[0];best=[1e9,None]
def fun(x):
 count[0]+=1;f,g=j.fg(x,R,m)
 if f<best[0]:best[:]=[f,x.copy()]
 if count[0]%100==0:print(seed,count[0],math.exp(f),np.linalg.norm(g),'sec',time.time()-t,flush=True)
 return f,g
res=minimize(fun,x,jac=True,method='L-BFGS-B',options={'maxiter':int(sys.argv[3]) if len(sys.argv)>3 else 800,'ftol':1e-15,'gtol':1e-9,'maxcor':30,'maxls':40})
f,g,parts=j.fg(best[1],R,m,True)
print('DONE',seed,res.message,'best',math.exp(f),'a,b',parts[:2],flush=True)
with open(f'work/random_full_R{R}_m{m}_{seed}.pkl','wb') as out:pickle.dump({'x':best[1],'result':res,'parts':parts},out)
