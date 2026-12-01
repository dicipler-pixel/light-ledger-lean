#!/usr/bin/env python3
"""Recompute M(q) from the shipped Singer difference sets, and test the
summary statistics of PROJECTION_TABLE.md against its own M column."""
import json, math, re, statistics
ROOT = "../../.."

def factor(n):
    f={}; d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d += 1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1
    return f

def largest_gap(S,d):
    pts=sorted({x%d for x in S})
    if d==1 or len(pts)==d: return 0
    return max((pts[(i+1)%len(pts)]-pts[i]-1)%d for i in range(len(pts)))

def cyc_max(d,proj):
    return max(largest_gap([u*x for x in proj],d) for u in range(1,d) if math.gcd(u,d)==1)

def M_of(q,D):
    v=q*q+q+1; best,arg=0,None
    for d in range(2,v):
        if v%d: continue
        c=cyc_max(d,[x%d for x in D])
        if c>best: best,arg=c,d
    return best,arg

rows=[]
for line in open(ROOT+"/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m=re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$",line)
    if m: rows.append(dict(q=int(m.group(1)),v=int(m.group(2)),k=int(m.group(3)),pmin=int(m.group(4)),
                           dstar=int(m.group(5)),M=int(m.group(6)),ratio=float(m.group(7)),Moverk=float(m.group(8))))
tab={r['q']:r for r in rows}

data=json.load(open(ROOT+"/results/erdos30/D_constructions/constructions256.json"))
sing={}
for r in data:
    if r.get('construction','').startswith('Singer') and r['size']==r['q']+1 and r['period']==r['q']**2+r['q']+1:
        sing[r['q']]=r['original_D']
print("shipped Singer (v,k,1) candidate sets:", len(sing))

# certify the shipped sets first
bad=[]
for q,D in sorted(sing.items()):
    v,k=q*q+q+1,q+1
    if len(set(D))!=k or max(D)>=v or min(D)<0:
        bad.append((q,'size/range',len(set(D)),k)); continue
    diffs={(a-b)%v for a in D for b in D if a!=b}
    if len(diffs)!=v-1 or 0 in diffs: bad.append((q,'differences'))
print("shipped Singer sets failing (v,k,1):",len(bad),bad[:6])

agree=[];disagree=[];nodata=[]
for q in sorted(tab):
    if q not in sing: nodata.append(q); continue
    mine,arg=M_of(q,sing[q])
    (agree if mine==tab[q]['M'] else disagree).append((q,tab[q]['M'],mine,arg))
print("M(q) recomputed from shipped D:  agree %d   disagree %d   no shipped D %d"%(len(agree),len(disagree),len(nodata)))
print("   agreement q's:", [a[0] for a in agree])
for d in disagree[:20]: print("   q=%d  table M=%d  mine=%d  my argmax d=%s"%d)
print("   no shipped D (q>256):", nodata)

# ---- the summary statistics, recomputed from the table's own M column
rs={r['q']:r['M']/(r['q']*math.log(r['q'])) for r in rows}
groups={}
for r in rows: groups.setdefault(r['pmin'],[]).append(rs[r['q']])
print("\np_min  cases   doc 'measured median'   my mean    my median")
docmed={3:0.741,7:0.301,13:0.151,19:0.109,37:0.047,43:0.052,61:0.030,73:0.026,97:0.027,109:0.016,373:0.005}
for p in sorted(groups):
    xs=groups[p]
    print("%5d %6d %20.3f %10.3f %10.3f"%(p,len(xs),docmed.get(p,float('nan')),statistics.mean(xs),statistics.median(xs)))
