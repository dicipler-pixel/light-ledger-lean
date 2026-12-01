import numpy as np, core
m=4; N=4
p=np.array([0.25]*4)
kerns=[p,p]; lams=[0.5,0.5]
A,b=core.matrices_float(m,N,kerns,lams)
print("b",b)
M=core.M_from_A(A,lams,N)
print("M diag",np.diag(M))
y=core.dual_float(m,N,kerns,lams)
print("y",np.round(y,6))
print("dual val",float(b@y-0.25*y@M@y))
w=core.w_from_y(m,N,[list(p),list(p)],y)
print("w",[np.round(x,6) for x in w])
print("S",0.5*np.dot(w[0],w[0])+0.5*np.dot(w[1],w[1]))
# covering check
for q in range(N+1):
    s=0
    for r in range(2):
        acc=sum(p[i]*(w[r][q+i] if q+i<N else 1.0) for i in range(m))
        s+=lams[r]*acc
    print("cover",q,s)
print("eig M",np.linalg.eigvalsh(M))
