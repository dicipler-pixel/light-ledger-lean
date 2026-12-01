import numpy as np
from mm import *
s1,s2,lam=0.1,0.4,0.5; m=4; L=1; N=4
p1=np.array([s1,0.5-s1,0.5-s1,s1]); p2=np.array([s2,0.5-s2,0.5-s2,s2])
mu=lam*s1+(1-lam)*s2; nu=lam*s1*s1+(1-lam)*s2*s2; var=nu-mu*mu
y=np.array([1.,1.,1.,1.,0.])
def z(p,y):
    N=len(y)-1; out=np.zeros(N)
    for j in range(N):
        for i in range(len(p)):
            q=j-i
            if 0<=q<=N: out[j]+=p[i]*y[q]
    return out
z1=z(p1,y); z2=z(p2,y)
direct=lam*np.sum((1-z1)**2)+(1-lam)*np.sum((1-z2)**2)
A,B,C=deriv_rows(m,L,None)
pb=mean_kernel_m4(mu)
zb=z(pb,y)
Bj=B@y
moment=np.sum((1-zb)**2)+var*np.sum(Bj**2)
print("direct",direct,"moment",moment)
print("z1",z1,"z2",z2,"zb",zb)
print("mean2+var",np.sum((1-zb)**2)+0.5*np.sum((z1-z2)**2)**0+lam*(1-lam)*np.sum((z1-z2)**2))
print("B_j",Bj, " check (z1-z2)/(s1-s2)", (z1-z2)/(s1-s2))
