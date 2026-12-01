import importlib.util,sys,pickle,time
sp=importlib.util.spec_from_file_location('s','work/sidon_numerical_search.py');s=importlib.util.module_from_spec(sp);sys.modules['s']=s;sp.loader.exec_module(s)
with open('work/joint_R8_m32.pkl','rb') as f:p=pickle.load(f)['parts']
kernels,lam=p[2],p[3]
for L in map(int,sys.argv[1:]):
 t=time.time()
 try:
  r=s.solve_boundary_qp(kernels,lam,L=L)
  print('L',L,'gamma',r.gamma,'a',r.a,'b',r.b,'slack',r.minimum_slack,'sec',time.time()-t,flush=True)
 except Exception as e:print('L',L,type(e).__name__,e,flush=True)
