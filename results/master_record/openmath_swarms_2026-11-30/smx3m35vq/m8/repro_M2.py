#!/usr/bin/env python3
"""M(q) recomputation, gap-length convention; binding-divisor law; counts."""
import json, math, re, statistics
ROOT = "../../.."

def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d += 1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

def gap_len(S,d):                      # largest distance between consecutive points
    pts=sorted({x%d for x in S})
    if d==1 or len(pts)==d: return 0
    return max((pts[(i+1)%len(pts)]-pts[i])%d for i in range(len(pts)))

def cyc(d,proj):
    return max(gap_len([u*x for x in proj],d) for u in range(1,d) if math.gcd(u,d)==1)

def M_of(q,D):
    v=q*q+q+1; best,arg=0,None
    for d in range(2,v):
        if v%d: continue
        c=cyc(d,[x%d for x in D])
        if c>best: best,arg=c,d
    return best,arg

rows=[]
for line in open(ROOT+"/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m=re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$",line)
    if m: rows.append(dict(q=int(m.group(1)),v=int(m.group(2)),k=int(m.group(3)),pmin=int(m.group(4)),
                           dstar=int(m.group(5)),M=int(m.group(6)),ratio=float(m.group(7)),Moverk=float(m.group(8))))
tab={r['q']:r for r in rows}
data=json.load(open(ROOT+"/results/erdos30/D_constructions/constructions256.json"))
sing={r['q']:r['original_D'] for r in data
      if r.get('construction','').startswith('Singer') and r['size']==r['q']+1 and r['period']==r['q']**2+r['q']+1}

agree=[]; dis=[]; argmax_ok=0; myM={}
for q in sorted(tab):
    if q not in sing: continue
    mine,arg=M_of(q,sing[q]); myM[q]=mine
    (agree if mine==tab[q]['M'] else dis).append((q,tab[q]['M'],mine,arg))
    if arg==tab[q]['dstar']: argmax_ok+=1
print("q<=256 recomputed from shipped D: agree %d / %d, disagreements %s"%(len(agree),len(agree)+len(dis),dis))
print("my argmax divisor equals the tabulated d* = v/p_min in %d of %d cases"%(argmax_ok,len(agree)+len(dis)))
print("binding divisor d* = v/p_min for q<=256:", all(tab[q]['dstar']==tab[q]['v']//tab[q]['pmin'] for q in tab))

# counts recomputed from my M where I have it, and from the table for all
rs={r['q']:r['M']/(r['q']*math.log(r['q'])) for r in rows}
mine_rs={q:myM[q]/(q*math.log(q)) for q in myM}
for lab,r in (("table M",rs),("my M (q<=256)",mine_rs)):
    xs=list(r.values())
    print("%-15s n=%d  >=1: %d  >=0.5: %d  >=0.25: %d  >=0.1: %d  median %.4f  mean %.4f"%(
        lab,len(xs),sum(x>=1 for x in xs),sum(x>=0.5 for x in xs),sum(x>=0.25 for x in xs),
        sum(x>=0.1 for x in xs),statistics.median(xs),statistics.mean(xs)))
print("headline q=277 row:",tab[277],"  q=409:",tab[409],"  q=461:",tab[461])
print("M(277)/(277 ln 277) = %.6f   M(409)/(409 ln 409) = %.6f"%(
    1612/(277*math.log(277)), 2465/(409*math.log(409))))
print("v(461) =",461*461+461+1,"= 373*571 ->",373*571, " factor:",factor(212983))
