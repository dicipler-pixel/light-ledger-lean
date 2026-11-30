from fractions import Fraction as Fr
import core, json
m=5; N=5
k1=[Fr(445,17962),Fr(4879,19487),Fr(0),Fr(4879,19487),Fr(445,17962)]
k1[2]=1-2*k1[0]-2*k1[1]
k2=[Fr(2221,18830),Fr(3569,11203),Fr(0),Fr(3569,11203),Fr(2221,18830)]
k2[2]=1-2*k2[0]-2*k2[1]
for p in (k1,k2):
    assert all(x>=0 for x in p), p
    assert sum(p)==1, sum(p)
    assert all(p[i]==p[4-i] for i in range(5))
l1=Fr(49782691,100000000); l2=1-l1
print("kernels:", [[str(x) for x in p] for p in (k1,k2)])
print("lams:", l1, l2, sum([l1,l2]))
ab,S,P=core.ab_exact(m,N,[k1,k2],[l1,l2],verbose=True,ystart=None)
print("EXACT: S =",S,"=",float(S) if S else None)
print("       P =",P,"=",float(P))
print("       ab =",ab,"=",float(ab) if ab is not None else None,"  8/9=",float(Fr(8,9)),"  ab-8/9 =",float(ab-Fr(8,9)) if ab is not None else None)
yy=core.exact_S(m,N,[k1,k2],[l1,l2])
S2,y=yy
print("dual y:",[str(v) for v in y],"all>=0:",all(v>=0 for v in y))
w=core.w_from_y(m,N,[k1,k2],y)
print("primal w1:",[str(v) for v in w[0]],float(w[0][0]))
print("primal w2:",[str(v) for v in w[1]],float(w[1][0]))
A,b,cols=core.matrices_exact(m,N,[k1,k2],[l1,l2])
Aw=core.Aw_exact(A,w,N)
print("slacks Aw-b:",[str(Aw[q]-b[q]) for q in range(N+1)])
print("2*b.y == y'My check:  b.y/2 =",sum(b[q]*y[q] for q in range(N+1))/2," = S:",sum(b[q]*y[q] for q in range(N+1))/2==S)
# covering with the actual w extended by 1
print("raw covering rows (sum lam_r sum_i p_i W_{q+i}):")
for q in range(N+1):
    s=Fr(0)
    for r,(p,lam) in enumerate([(k1,l1),(k2,l2)]):
        acc=Fr(0)
        for i in range(m):
            j=q+i
            acc+=p[i]*(w[r][j] if j<N else Fr(1))
        s+=lam*acc
    print("   q",q,s,float(s))
