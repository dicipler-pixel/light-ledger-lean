from fractions import Fraction as Fr
from qp import Afr, rz_exact, rz_float
lam1=Fr(906,1000)
p1=[Fr(156,1000),Fr(219,1000),Fr(1,4),Fr(219,1000),Fr(156,1000)]
p2=[Fr(1,1000),Fr(118,1000),Fr(381,500),Fr(118,1000),Fr(1,1000)]
comps=[(lam1,p1),(1-lam1,p2)]
m,L=5,3; N=L*m; n=N+1
R,y=rz_exact(comps,m,L)
print("R_z=",R,float(R),"S=N-R=",N-R,float(N-R))
print("y=",[float(v) for v in y])
# Q and u
Q=Fr(0); 
for r,(w,p) in enumerate(comps):
    A=Afr(p,m,N)
    for j in range(N):
        c=sum(A[j][q]*y[q] for q in range(n))
        Q+=w*c*c
print("Q/4=",float(Q/4))
# u = sum_q y_q(1-b_q)
u=Fr(0)
for q in range(n):
    b=Fr(0)
    for w,p in comps:
        for i in range(m):
            if q+i>=N: b+=w*p[i]
    u+=y[q]*(1-b)
print("u=",float(u),"Q/2=",float(Q/2),"u-Q/4=",float(u-Q/4))
# primal energy from w=c/2
E=Fr(0)
ws=[]
for r,(w,p) in enumerate(comps):
    A=Afr(p,m,N); wr=[]
    for j in range(N):
        c=sum(A[j][q]*y[q] for q in range(n))
        wr.append(c/2)
    ws.append(wr); E+=w*sum(x*x for x in wr)
print("E=",float(E))
# covering values
for q in range(n):
    s=Fr(0)
    for r,(w,p) in enumerate(comps):
        t=Fr(0)
        for i in range(m):
            j=q+i
            t+=p[i]*(Fr(1) if j>=N else ws[r][j])
        s+=w*t
    print(q,float(s),float(y[q]/2 if y[q] else 0))
