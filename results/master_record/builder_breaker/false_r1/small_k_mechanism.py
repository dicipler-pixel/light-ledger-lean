# SCRIPT: SMALL_K_MECHANISM
# Why the exact optima (k <= 28) look "flat" in s/k^1.5 and in (h - sqrt N)/N^(1/4):
# fit two laws to the exact savings s_k = k^2 - G(k), k = 10..28 (OGR lengths from the witness file):
#   law A (Erdos 30 false shape): s = c k^1.5
#   law B (log law): s = a k ln k + b k
# then read both laws out of sample against the best known constructions (k = 29..3999 witnesses,
# lower bounds on s) at k = 89, 293, 833, 2046, 3999. Also report where ln k / sqrt k is stationary.
import math
W={}
for line in open('/home/claude/light-ledger-lean/results/erdos30/G_excess/results/record_witnesses.txt'):
    a,b=line.split(':')[0].split(); W[int(a)]=int(b)
# rulers in the witness file are the ones used for the excess records; add the master-record table values
table={89:89*89-1143,293:293*293-5213,833:833*833-21562,2046:2046*2046-68053,3999:3999*3999-116357}
ks=[k for k in range(10,29) if k in W]
s={k:k*k-W[k] for k in ks}
import statistics as st
c=sum(s[k]*k**1.5 for k in ks)/sum(k**3 for k in ks)
# least squares for a,b in s = a k ln k + b k
X=[(k*math.log(k),k) for k in ks]; Y=[s[k] for k in ks]
Sxx=sum(x[0]**2 for x in X); Sxy=sum(x[0]*x[1] for x in X); Syy=sum(x[1]**2 for x in X)
Sxz=sum(x[0]*y for x,y in zip(X,Y)); Syz=sum(x[1]*y for x,y in zip(X,Y))
det=Sxx*Syy-Sxy**2; a=(Sxz*Syy-Syz*Sxy)/det; b=(Sxx*Syz-Sxy*Sxz)/det
rA=math.sqrt(st.mean((s[k]-c*k**1.5)**2 for k in ks)); rB=math.sqrt(st.mean((s[k]-a*k*math.log(k)-b*k)**2 for k in ks))
print("exact optima k=%d..%d (%d values): law A c=%.3f rms %.2f ; law B a=%.3f b=%+.3f rms %.2f"%(min(ks),max(ks),len(ks),c,rA,a,b,rB))
print("k      best-known s    law A pred   law B pred")
for k,G in sorted(table.items()):
    sk=k*k-G
    print("%-6d %-14d %-12.0f %-12.0f"%(k,sk,c*k**1.5,a*k*math.log(k)+b*k))
print("d/dk (ln k / sqrt k) = 0 at k = e^2 = %.2f; ln k/sqrt k at k=10,20,28: %.3f %.3f %.3f (change %.1f%%); at 89, 3999: %.3f %.3f"%(
    math.e**2,*(math.log(k)/math.sqrt(k) for k in (10,20,28)),100*(math.log(28)/math.sqrt(28)/(math.log(10)/math.sqrt(10))-1),math.log(89)/math.sqrt(89),math.log(3999)/math.sqrt(3999)))
