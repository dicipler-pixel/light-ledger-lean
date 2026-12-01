# SCRIPT: RD_ROWS_CHECK
# The Rokicki-Dogon rows g = 2^15..2^18 (fetched verbatim 1 Dec 2026: g, n, d, b(R), type, # rulers).
# (1) Is "# rulers" the exact image count M = phi(v) / (2 ord_v(2)) for every row (round 3 checked two rows)?
# (2) The two projective rows where n - sqrt(d) != b(R): which single field is wrong? Hypotheses, each a one-field
#     error: (a) n wrong (b and d right), (b) b wrong (n and d right), (c) d wrong (n and b right). For each, the implied
#     marks inside m, bubble length t (mean gaps) and the inferred rate ratio against the compound-Poisson rate, and the
#     digit distance of the implied correction from the printed field (a one-digit typo is the parsimonious reading).
import math
from fractions import Fraction
def factor(n):
    f={}; d=2
    while d*d<=n and d<5_000_000:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f
def phi(n):
    r=n
    for p in factor(n): r=r//p*(p-1)
    return r
def ordmod(a,n):
    ph=phi(n); o=ph
    for p in factor(ph):
        while o%p==0 and pow(a,o//p,n)==1: o//=p
    return o
def I_cp(a):
    best=-1e9; th=-40.0
    while th<math.log(2)-1e-9:
        L=0.5*(math.exp(th)/(2-math.exp(th))-1); best=max(best,th*a-L); th+=0.0005
    return best
rows=[(32768,32750,1070915788,25.15,'aff',8910000),(32768,32756,1071073269,28.74,'proj',11748240),
      (65536,65515,4288124720,31.23,'aff',33554432),(65536,65523,4289307076,30.20,'proj',23224320),
      (131072,131042,17162400535,36.65,'aff',168424950),(131072,131033,17163471622,33.57,'proj',142888536),
      (262144,262125,68691708709,33.97,'aff',362797056),(262144,262122,68685856466,32.13,'proj',424189440)]
Mfam={}
for g,n,d,b,typ,nr in rows:
    v=g*g-1 if typ=='aff' else g*g+g+1; k=g if typ=='aff' else g+1
    M=phi(v)//(2*ordmod(2,v)); Mfam[(g,typ)]=M
    print("g=2^%d %-4s  # rulers %d  exact M %d  equal: %s   n - sqrt(d) = %.2f  listed b = %.2f"%(int(math.log2(g)),typ,nr,M,nr==M,n-math.sqrt(d),b))
def lnM(g): return math.log(Mfam[(g,'aff')]+Mfam[(g,'proj')])
def digits_diff(a,b):
    sa,sb=str(a),str(b)
    if len(sa)!=len(sb): return 99
    return sum(x!=y for x,y in zip(sa,sb))
print()
for g,n,d,b,typ,nr in rows:
    if abs((n-math.sqrt(d))-b)<0.01: continue
    v=g*g+g+1; k=g+1
    print("g=2^%d proj row: n=%d d=%d b=%.2f"%(int(math.log2(g)),n,d,b))
    # (a) n wrong
    na=round(b+math.sqrt(d)); m=k-na; L=v-d-1; t=L*k/v; a=m/t
    print("  (a) n wrong: n should be %d (digits changed %d): m=%d t=%.1f alpha=%.3f I_rec/I_cp=%.3f"%(na,digits_diff(n,na),m,t,a,lnM(g)/t/I_cp(a)))
    # (b) b wrong
    m=k-n; t=L*k/v; a=m/t
    print("  (b) b wrong: b would be %.2f (beats the listed best at this g? %s): m=%d t=%.1f alpha=%.3f I_rec/I_cp=%.3f"%(n-math.sqrt(d),(n-math.sqrt(d))>max(r[3] for r in rows if r[0]==g),m,t,a,lnM(g)/t/I_cp(a)))
    # (c) d wrong
    dc=round((n-b)**2); m=k-n; L=v-dc-1; t=L*k/v; a=m/t
    print("  (c) d wrong: d should be about %d (digits changed %d): m=%d t=%.1f alpha=%.3f I_rec/I_cp=%.3f"%(dc,digits_diff(d,dc),m,t,a,lnM(g)/t/I_cp(a)))
