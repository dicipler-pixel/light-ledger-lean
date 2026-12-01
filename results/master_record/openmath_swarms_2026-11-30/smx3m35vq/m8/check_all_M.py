#!/usr/bin/env python3
"""Compare M(q) from my own Singer construction with the table, for every prime q in (256,500]."""
import math, re, statistics
from singer_M import singer_set, certify, M_of, factor
ROOT="../../.."
rows={}
for line in open(ROOT+"/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m=re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$",line)
    if m: rows[int(m.group(1))]=dict(v=int(m.group(2)),k=int(m.group(3)),pmin=int(m.group(4)),dstar=int(m.group(5)),M=int(m.group(6)))
def prime(n): return n>=2 and len(factor(n))==1 and list(factor(n).values())[0]==1
ok=[];bad=[]
for q in sorted(rows):
    if q<=256 or not prime(q): continue
    D=singer_set(q)
    if D is None: bad.append((q,'no construction')); continue
    c=certify(q,D)
    M,arg=M_of(q,D)
    if arg!=rows[q]['dstar']: bad.append((q,'argmax %s != d* %s'%(arg,rows[q]['dstar'])))
    (ok if (M==rows[q]['M'] and c=='OK' and arg==rows[q]['dstar']) else bad).append((q,rows[q]['M'],M,c))
print("primes in (256,500] recomputed: agree %d, disagree %d"%(len(ok),len(bad)))
print("disagreements:",bad)
print("M column verified for %d of 98 rows (56 shipped-D + %d self-built); 289/343/361 not attempted"%(56+len(ok),len(ok)))
# conventions of the summary statistics
rs={q:rows[q]['M']/(q*math.log(q)) for q in rows}
xs=sorted(rs.values())
print("overall: n=%d median=%.6f median_low=%.6f median_high=%.6f mean=%.6f"%(len(xs),statistics.median(xs),statistics.median_low(xs),statistics.median_high(xs),statistics.mean(xs)))
weak=[q for q in rows if rs[q]<0.25]
print("rows with ratio<0.25:",len(weak)," min p_min among them:",min(rows[q]['pmin'] for q in weak),
      " all p_min>=13:",all(rows[q]['pmin']>=13 for q in weak))
print("rows with ratio>=0.25:",sum(1 for q in rows if rs[q]>=0.25),"of",len(rows),"(doc says '73 of 114')")
print("rows with ratio>1:",[q for q in rows if rs[q]>1])
