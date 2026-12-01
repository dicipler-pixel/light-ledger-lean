# SCRIPT: EXTRACT_VERIFY
# Rebuild a ruler from a fixed-point bubble found by break_eye fp mode and certify it from the definition.
# Args: FAM q p m u L mInside seed.  The image u*D' (D' = multiplier-invariant translate) is read on (-v/2, v/2];
# the bubble is the open arc (a, b) through 0 with b - a - 1 = L holding mInside marks. The ruler is every other mark,
# shifted so the right wall b sits at 0: marks (x - b) mod v, all in [0, v - (b - a)].
# Certificate: all pairwise differences distinct (Sidon in the integers), count, length, excess k' - sqrt(length + 1).
import numpy as np, subprocess, sys, math
fam,q,p,m,u,L,mi,seed=sys.argv[1],*map(int,sys.argv[2:9])
D=np.array(subprocess.run(['./break_eye2',fam,str(q),str(p),str(m),'dump',str(seed)],capture_output=True,text=True).stdout.split(),dtype=np.int64)
v={'S':q*q+q+1,'B':q*q-1}[fam]; k=len(D)
y=(u*D)%v; y=np.where(y>v//2,y-v,y); y=np.sort(y)
neg=y[y<0][::-1]; pos=y[y>0]; z=int((y==0).sum())
found=None
for i,a in enumerate(neg):
    for j,b in enumerate(pos):
        if b-a-1==L and i+j+z==mi: found=(int(a),int(b))
assert found, 'bubble not found'
a,b=found
inside=((y>a)&(y<b))
R=np.sort((y[~inside]-b)%v)
assert R[0]==0
n=len(R); length=int(R[-1])
diffs=(R[None,:]-R[:,None])[np.triu_indices(n,1)]
ok=len(np.unique(diffs))==len(diffs)
N=length+1
print("fam=%s q=%d u=%d: bubble (%d,%d) through the fixed point 0, length %d, %d marks inside"%(fam,q,u,a,b,L,mi))
print("ruler: %d marks, length %d, Sidon (all %d differences distinct): %s"%(n,length,len(diffs),ok))
print("h(%d) >= %d ; real excess %.4f ; floor excess %d"%(N,n,n-math.sqrt(N),n-math.isqrt(N)))
np.savetxt('ruler_%s%d_u%d_m%d.txt'%(fam,q,u,mi),R[None,:],fmt='%d')
