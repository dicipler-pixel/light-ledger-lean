import importlib.util,time,sys,numpy as np
sp=importlib.util.spec_from_file_location('s','work/sidon_numerical_search.py');s=importlib.util.module_from_spec(sp);sys.modules['s']=s;sp.loader.exec_module(s)
kernels,lam=s.stored_candidates()[8]
M=int(sys.argv[1])
fac=M//32
ks=[np.repeat(p/fac,fac) for p in kernels]
t=time.time();res=s.solve_boundary_qp(ks,lam)
print('M',M,'gamma',res.gamma,'a',res.a,'b',res.b,'primal',res.primal,'dual',res.dual,'minslack',res.minimum_slack,'seconds',time.time()-t,flush=True)
np.savez(f'work/refined_{M}.npz',kernels=np.array(ks),lambdas=lam,gamma=res.gamma,a=res.a,b=res.b)
