from fractions import Fraction as Fr
from qp import rz_exact
for name,m,L,comps in [
 ("m5",5,3,[(Fr(29,32),[Fr(31,200),Fr(11,50),Fr(1,4),Fr(11,50),Fr(31,200)]),
            (Fr(3,32),[Fr(0),Fr(59,500),Fr(191,250),Fr(59,500),Fr(0)])]),
 ("m6",6,3,[(Fr(7,10),[Fr(23,200),Fr(23,200),Fr(27,100),Fr(27,100),Fr(23,200),Fr(23,200)]),
            (Fr(3,10),[Fr(1,5),Fr(1,5),Fr(1,10),Fr(1,10),Fr(1,5),Fr(1,5)])])]:
    N=L*m; R,y=rz_exact(comps,m,L)
    ws=[]
    for w,p in comps:
        wr=[]
        for j in range(N):
            c=Fr(0)
            for i in range(m):
                q=j-i
                if 0<=q<=N: c+=p[i]*y[q]
            wr.append(c/2)
        ws.append(wr)
    cov=[]
    for q in range(N+1):
        s=Fr(0)
        for r,(w,p) in enumerate(comps):
            t=Fr(0)
            for i in range(m):
                j=q+i
                t+=p[i]*(Fr(1) if j>=N else ws[r][j])
            s+=w*t
        cov.append(s)
    print(name,"covering values all ==1 :",all(c==1 for c in cov),"  n tight:",sum(1 for c in cov if c==1),"of",N+1)
    print("   y positive count:",sum(1 for v in y if v>0),"of",N+1)
