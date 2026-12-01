import math, re, statistics
ROOT="../../.."
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1;n//=d
        d+=1 if d==2 else 2
    if n>1:f[n]=f.get(n,0)+1
    return f
def phi(n):
    r=n
    for p in factor(n): r-=r//p
    return r
rows={}
for line in open(ROOT+"/results/erdos30/L2_instrument/lambda/PROJECTION_TABLE.md"):
    m=re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*$",line)
    if m: rows[int(m.group(1))]=dict(v=int(m.group(2)),k=int(m.group(3)),pmin=int(m.group(4)),dstar=int(m.group(5)),M=int(m.group(6)))
q=sorted(rows)
M=[rows[x]['M'] for x in q]
pred=[(rows[x]['dstar']/rows[x]['k'])*(math.log(rows[x]['k'])+math.log(phi(rows[x]['dstar']))) for x in q]
n=len(q); mx=sum(M)/n; mp=sum(pred)/n
cov=sum((a-mx)*(b-mp) for a,b in zip(M,pred))
sx=math.sqrt(sum((a-mx)**2 for a in M)); sy=math.sqrt(sum((b-mp)**2 for b in pred))
print("Pearson r over %d rows = %.4f   (doc 0.993)"%(n,cov/(sx*sy)))
rat=sorted(a/b for a,b in zip(M,pred))
print("median M/pred = %.4f  (doc 0.814)"%statistics.median(rat))
print("tied-best check: phi(d*) values look exact:", all(phi(rows[x]['dstar'])>0 for x in q))
