# SCRIPT: FIXED_POINT_OF_BUBBLE
# For a cut bubble (q, p, mexp, m marks inside, dilate u, seed): locate the multiplier fixed point of the image u*D
# (z = u*c where D - c is p-invariant) and report whether it lies inside the removed bubble arc,
# and where (as a fraction of the bubble from its left wall).
import subprocess, sys, numpy as np
q,p,mm,m,u,seed=[int(a) for a in sys.argv[1:7]]
v=q*q+q+1; k=q+1
D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d',str(q),str(p),str(mm),str(seed),'0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
Ds=set(D.tolist()); pD=(p*D)%v
# pD = D + s for a unique shift s; try the k candidates s = p*D[0] - d
sh=next(t for t in ((int(pD[0])-int(d))%v for d in D) if set(((pD-t)%v).tolist())==Ds)
c=(sh*pow(p-1,-1,v))%v   # (p-1)c = s  =>  p(D-c) = D-c
assert set(((p*((D-c)%v))%v).tolist())==set(((D-c)%v).tolist())
z=(u*c)%v
x=np.sort((u*D)%v); xx=np.concatenate([x,x+v])
span=xx[np.arange(k)+m+1]-xx[np.arange(k)]; i=int(np.argmax(span))
a,b=int(xx[i]),int(xx[i+m+1])   # bubble = open arc (a,b), walls are marks a and b
zz = z if z>a else z+v
inside = a < zz < b
print('q=%d m=%d u=%d: bubble (%d,%d) length %d holds %d marks; fixed point %d inside: %s; position %.3f of the way across'%(q,m,u,a,b,b-a-1,m,z,inside,(zz-a)/(b-a)))
