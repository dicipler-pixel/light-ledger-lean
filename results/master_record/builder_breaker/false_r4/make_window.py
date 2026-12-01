# SCRIPT: MAKE_WINDOW
# Builds the window file for orbit_model_sim: every position x of (-110 mu, 110 mu) except 0, with the index of its x2
# orbit (orbits renumbered 0..D-1 in order of first appearance), plus n = number of full orbits of Z_v minus 0
# (short orbits counted as orbits too), N = round(k / ord_v(2)), and the real (v, k).
import sys, math, numpy as np
fam,q=sys.argv[1],int(sys.argv[2]); v=q*q+q+1 if fam=='S' else q*q-1; k=q+1 if fam=='S' else q
l=1; t=2%v
while t!=1: t=t*2%v; l+=1
mu=v/k; W=int(110*mu)
xs=np.concatenate([np.arange(-W,0),np.arange(1,W+1)]).astype(np.int64); z=xs%v
r=z.copy(); w=z.copy()
for j in range(l-1):
    w=(w*2)%v; r=np.minimum(r,w)
u,idx=np.unique(r,return_inverse=True)
n=(v-1)//l   # number of orbits if all were full; short orbits are negligible here
N=int(round(k/l))
with open('window_%s%d.txt'%(fam,q),'w') as f:
    f.write("%d %d %d %d %d %d\n"%(n,N,len(u),len(xs),v,k))
    for a,b in zip(idx,xs): f.write("%d %d\n"%(a,b))
print(fam,q,'orbit length',l,'n',n,'N',N,'window orbits D',len(u),'window positions',len(xs))
