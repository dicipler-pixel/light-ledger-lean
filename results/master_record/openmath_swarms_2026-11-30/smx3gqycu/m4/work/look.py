import numpy as np, sys
from floor import S_fast, S_num
from kernels import nfree, kernel_from_x
sys.path.insert(0,'.')
from search import make_mix
x=np.array([0.0,0.119,0.21, 0.124,0.19,0.186, 0.092,0.123,0.148, 0.5,0.5])
mix=make_mix(7,x,3)
v,S,P=__import__('search').ab_mix(7,3,mix)
print("m=7 L=3 R=3 ab=",v,"S=",S,"P=",P,"N=21")
S_,mu,X,A,beta,qinv,N,R=S_num(7,3,mix)
w=X.reshape(R,N)
np.set_printoptions(precision=4,suppress=True,linewidth=150)
for r in range(R): print("w^%d"%r, w[r])
print("mu",mu)
