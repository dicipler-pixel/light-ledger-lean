# SCRIPT: HEAVY_PROBE
# Where are the largest ratio counts T(rho), and are they the family rho = p^i + p^(-i)?
import sys, subprocess, numpy as np
sys.path.insert(0, '/home/claude/bb/tools')
from three_way_eye import T_of, pp, BE
for q in (8, 27, 512):
    p, m = pp(q); v = q*q+q+1
    D = np.array(subprocess.run([BE,'S',str(q),str(p),str(m),'dump','1'],capture_output=True,text=True).stdout.split(),dtype=np.int64)
    T = T_of(D, v); T[0]=T[1]=0
    top = np.argsort(T)[::-1][:8]
    inv = lambda a: pow(int(a), v-2, v)
    fam = {}
    for i in range(1, 3*m):
        a = pow(p, i, v); fam[(a+inv(a))%v] = i
    print('q', q, 'mean T', round(T[2:].mean(),2), 'q^(1/3)(q+1)=', round(q**(1/3)*(q+1),1))
    for r in top: print('   rho', int(r), 'T', int(T[r]), 'family i' , fam.get(int(r)))
    print('   family values:', sorted((i, int(T[r])) for r, i in fam.items()))
