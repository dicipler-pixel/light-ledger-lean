import json, math, re
from fractions import Fraction as F
ROOT="../../.."
rows={}
for line in open(ROOT+"/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m=re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$",line)
    if m: rows[int(m.group(1))]=dict(v=int(m.group(2)),k=int(m.group(3)),pmin=int(m.group(4)),dstar=int(m.group(5)),M=int(m.group(6)),ratio=float(m.group(7)))
weak=[(q,rows[q]['pmin'],rows[q]['ratio']) for q in sorted(rows) if rows[q]['ratio']<0.25]
print("weak rows (ratio<0.25): n=%d"%len(weak))
print("  with p_min < 13:",[w for w in weak if w[1]<13])
print("  p_min distribution:",sorted({p for _,p,_ in weak}))

# certify the two parameter sets La Jolla does not cover, from the shipped sets
data=json.load(open(ROOT+"/results/erdos30/D_constructions/constructions256.json"))
for q in (32,243):
    for r in data:
        if r['q']==q and r.get('construction','').startswith('Singer') and r['size']==q+1:
            v,k=q*q+q+1,q+1; D=sorted(r['original_D'])
            diffs=[(a-b)%v for a in D for b in D if a!=b]
            print("q=%d: set size %d, v=%d, k=%d, pairs k(k-1)=%d, distinct nonzero differences=%d, v-1=%d, all in [1,v-1]: %s, first D=%s"%(
                q,len(D),v,k,len(diffs),len(set(diffs)),v-1,set(diffs)==set(range(1,v)),D[:6]))
            break

# the WT triple: alpha, beta exact from the certificate, then k0 = 4(1+ups*sqrt(beta/alpha))^2
d=json.load(open(ROOT+"/results/erdos30/L1_analytic/cot_wt/cert_400.json"))
ups=F(d['upsilon'][0],d['upsilon'][1]); N=d['N']; sig=F(d['sigma'][0],d['sigma'][1])
Gd,Hd,Pd=d['G_den'],d['H_den'],d['p_den']
G=[[F(x,Gd) for x in row] for row in d['G']]; H=[[F(x,Hd) for x in row] for row in d['H']]
p=[F(x,Pd) for x in d['p']]; K=d['K']; delta=ups/N
Et=delta*sum(p[i]*sum(H[i][j]**2 for j in range(3*N)) for i in range(K))
Ew=delta*sum(p[i]*sum(G[i][j]**2 for j in range(N)) for i in range(K))
alpha=Et-sig; beta=Ew
print("ups =",ups,"N =",N,"alpha =",float(alpha),"beta =",float(beta))
print("4*alpha*beta = %.10f  (doc 3.5572360752)"%float(4*alpha*beta))
r=(beta/alpha)
import decimal
decimal.getcontext().prec=40
sq=decimal.Decimal(r.numerator)/decimal.Decimal(r.denominator)
sq=sq.sqrt()
k0=4*(1+decimal.Decimal(ups.numerator)/decimal.Decimal(ups.denominator)*sq)**2
print("k0 = 4(1+ups*sqrt(beta/alpha))^2 = %.6f  (doc 482.35)"%float(k0))
print("sqrt(4ab) = %.12f  (doc 1.8860636456)"%math.sqrt(float(4*alpha*beta)))
print("half of it = %.10f  (doc 0.9430318228)"%(math.sqrt(float(4*alpha*beta))/2))
print("2*sqrt(2)/3 = %.10f   (doc 0.9428090416)"%(2*math.sqrt(2)/3))
