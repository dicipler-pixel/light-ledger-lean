# SCRIPT: EXTRACT_AND_VERIFY_RULER
# Rebuild the ruler from a Singer image: q, p, mexp, m (marks inside the cut bubble), u (dilate), seed (the seed used by the eye run, which fixes the Singer representation). Cut the arc of
# u*D holding m marks with the longest span, keep the other k-m marks as a ruler starting at 0,
# verify from the definition that all pairwise differences are distinct, and print N = length+1,
# the mark count and the certified excess against floor(sqrt(N)).
import subprocess, sys, math, numpy as np
q,p,mm,m,u,seed=[int(a) for a in sys.argv[1:7]]
v=q*q+q+1; k=q+1
D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d',str(q),str(p),str(mm),str(seed),'0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
x=np.sort((u*D)%v); xx=np.concatenate([x,x+v])
span=xx[np.arange(k)+m+1]-xx[np.arange(k)]
i=int(np.argmax(span))
kept=xx[i+m+1:i+k+1]          # k-m marks: from mark i+m+1 to mark i+k (= mark i shifted by v)
R=np.sort(kept-kept[0]); assert len(R)==k-m
n=len(R); length=int(R[-1]); N=length+1
d=(R[None,:]-R[:,None])[np.triu_indices(n,1)]
assert d.min()>0 and len(np.unique(d))==len(d), 'NOT SIDON'
print('ruler: %d marks, length %d, N=%d; all %d differences distinct (Sidon verified); h(N)>=%d; floor-excess %d; excess over sqrt(N) %.4f'%(n,length,N,len(d),n,n-math.isqrt(N),n-math.sqrt(N)))
if len(sys.argv)>7: open(sys.argv[7],'w').write(' '.join(map(str,R.tolist()))+'\n')
