# SCRIPT: RECORD_LDP
# The T2 observable read from the records themselves (atlas B20: a second measurement, not growth data).
# Each record ruler is the complement of a bubble in a modular Sidon set: bubble length L = v - d - 1,
# marks inside m = k - n, t = L k / v mean gaps, alpha = m / t. Over M images the record is a large-deviation
# event, so  t * I(alpha) ~ ln M  and the INFERRED RATE  I_rec = ln M / t  can be set against model rates:
#   generic Poisson count:          I_P(alpha)  = alpha ln alpha - alpha + 1
#   fixed-point compound Poisson (p=2): roots Poisson(1/2 per mean gap), chain length geometric 2^-j:
#       Lambda(theta) = (1/2)(e^theta/(2 - e^theta) - 1),  I_cp(alpha) = sup_theta (theta alpha - Lambda)
# A log law keeps I_rec / I_model constant in q; a power-law excess needs I_rec -> 0 along the family.
# NOTE: the RD projective rows for 2^17 and 2^18 are internally inconsistent in the source (n - sqrt(d) != b(R));
# they are printed but excluded from every reading in BUILD_FALSE_R3.md.
# Rows: own full-breadth searches (bubble_any, all images, bubbles to 110 marks) at 2^11, 2^12, and the
# Rokicki-Dogon rows 2^15..2^18 (n, d from cube20.org/golomb/indexp2.html, read 1 Dec 2026).
import math, re
def factor(n):
    f={}; d=2
    while d*d<=n and d<3_000_000:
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
def I_P(a): return 1.0 if a==0 else a*math.log(a)-a+1
def I_cp(a):
    best=-1e9; th=-40.0
    while th<math.log(2)-1e-9:
        L=0.5*(math.exp(th)/(2-math.exp(th))-1); best=max(best,th*a-L); th+=0.0005
    return best
def Ms(q):
    vS=q*q+q+1; vB=q*q-1
    return phi(vS)/(2*ordmod(2,vS)), phi(vB)/(2*ordmod(2,vB))
rows=[]
# own searches: parse full_*.out (best overall, and the whole m-curve for the LDP plot)
for fam,q in (('S',2048),('B',2048),('S',4096),('B',4096)):
    txt=open('full_%s%d.out'%(fam,q)).read()
    v=q*q+q+1 if fam=='S' else q*q-1; k=q+1 if fam=='S' else q
    curve=[(int(a),int(b)) for a,b in re.findall(r'^m (\d+) L (\d+)',txt,re.M)]
    rows.append(('own',fam,q,v,k,curve))
rd=[(15,'aff',32750,1070915788),(15,'proj',32756,1071073269),(16,'aff',65515,4288124720),(16,'proj',65523,4289307076),
    (17,'aff',131042,17162400535),(17,'proj',131033,17163471622),(18,'aff',262125,68691708709),(18,'proj',262122,68685856466)]
print("RECORD ROWS: family q | marks inside m | bubble t (mean gaps) | alpha | excess | ln(M_S+M_B) | I_rec | I_P(alpha) | I_cp(alpha) | I_rec/I_cp")
out=[]
def line(lab,q,v,k,m,L):
    MS,MB=Ms(q); lnM=math.log(MS+MB); t=L*k/v; a=m/t; e=k-m-math.sqrt(v-L); Ir=lnM/t
    ic=I_cp(a); print("%-10s 2^%d | %3d | %7.1f | %.3f | %6.2f | %.2f | %.4f | %.4f | %.4f | %.3f"%(lab,int(math.log2(q)),m,t,a,e,lnM,Ir,I_P(a),ic,Ir/ic))
    return Ir/ic
for _,fam,q,v,k,curve in rows:
    best=max(curve,key=lambda c:k-c[0]-math.sqrt(v-c[1]))
    out.append(line('own-'+fam,q,v,k,best[0],best[1]))
for mexp,typ,n,d in rd:
    q=2**mexp
    v=q*q-1 if typ=='aff' else q*q+q+1; k=q if typ=='aff' else q+1
    out.append(line('RD-'+typ,q,v,k,k-n,v-d-1))
print("\nLDP CURVE from the own searches (best over all images for each m): inferred rate ln M / t_m against models")
for _,fam,q,v,k,curve in rows:
    MS,MB=Ms(q); lnM=math.log(MS if fam=='S' else MB)
    pts=[]
    for m,L in curve:
        if m in (0,1,2,4,8,12,16,24,32,48,64,80,110):
            t=L*k/v; a=m/t; pts.append("m=%d a=%.2f Irec=%.3f Icp=%.3f IP=%.3f"%(m,a,lnM/t,I_cp(a),I_P(a)))
    print(" %s q=%d (own family M only):"%(fam,q)); print("   "+"\n   ".join(pts))
