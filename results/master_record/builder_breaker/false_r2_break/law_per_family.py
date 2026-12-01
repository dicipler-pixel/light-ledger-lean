# SCRIPT: LAW_PER_FAMILY
# Re-run the round-2 no-fit law "best excess ~ 1.553 ln M + 1/2" with M counted exactly per family:
#   Singer: v = q^2+q+1, M_S = phi(v) / (2 * ord_v(2))      (ord_v(2) = 3m; the 2 is reflection)
#   Bose:   v = q^2-1,   M_B = phi(v) / (2 * ord_v(2))      (ord_v(2) = 2m)
# and with the two families pooled (M_S + M_B: the record is the best over both).
# Records: Rokicki-Dogon b(R) at q = 2^11..2^21 as listed in the round-2 build.
import math
rec={11:16.70,12:19.87,13:22.13,14:24.60,15:28.74,16:31.23,17:36.65,18:33.97,19:35.90,20:38.39,21:40.76}
def factor(n):
    f={}; d=2
    while d*d<=n and d<3_000_000:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1 if d==2 else 2
    if n>1: f[n]=f.get(n,0)+1   # remaining cofactor treated as prime (checked below by size)
    return f
def phi(n):
    r=n
    for p in factor(n): r=r//p*(p-1)
    return r
def ordmod(a,n):
    # order of a mod n using phi's factorization
    ph=phi(n); o=ph
    for p in factor(ph):
        while o%p==0 and pow(a,o//p,n)==1: o//=p
    return o
print(" m   phi/v(S)  ord_S  ln M_S   phi/v(B)  ord_B  ln M_B   ln(M_S+M_B)  pred_S  pred_pool  record  res_S  res_pool")
rs=[];rp=[]
for m in range(11,22):
    q=2**m; vS=q*q+q+1; vB=q*q-1
    pS,pB=phi(vS),phi(vB); oS,oB=ordmod(2,vS),ordmod(2,vB)
    MS=pS/(2*oS); MB=pB/(2*oB)
    predS=1.553*math.log(MS)+0.5; predP=1.553*math.log(MS+MB)+0.5
    rs.append(rec[m]-predS); rp.append(rec[m]-predP)
    print("%2d   %.4f   %4d   %6.2f   %.4f   %4d   %6.2f   %6.2f       %6.2f   %6.2f    %6.2f  %+5.2f  %+5.2f"%(m,pS/vS,oS,math.log(MS),pB/vB,oB,math.log(MB),math.log(MS+MB),predS,predP,rec[m],rec[m]-predS,rec[m]-predP))
import statistics as st
print("residual Singer-only exact M: mean %+.2f sd %.2f ; pooled: mean %+.2f sd %.2f"%(st.mean(rs),st.stdev(rs),st.mean(rp),st.stdev(rp)))
print("residual trend per doubling (pooled), least squares slope: %+.3f"%(sum((m-16)*(r-st.mean(rp)) for m,r in zip(range(11,22),rp))/sum((m-16)**2 for m in range(11,22))))
# fitted coefficient (pooled M, intercept fixed at 1/2) and slope standard error of the residual trend
xs=[];ys=[]
for m in range(11,22):
    q=2**m; vS=q*q+q+1; vB=q*q-1
    MS=phi(vS)/(2*ordmod(2,vS)); MB=phi(vB)/(2*ordmod(2,vB)); xs.append(math.log(MS+MB)); ys.append(rec[m]-0.5)
c=sum(x*y for x,y in zip(xs,ys))/sum(x*x for x in xs)
res=[y-c*x for x,y in zip(xs,ys)]
print("fitted coefficient on ln(M_S+M_B) with intercept 1/2: %.3f (mechanism value 1.553); residual sd %.2f"%(c,st.stdev(res)))
ms=list(range(11,22)); mb=st.mean(ms)
sl=sum((m-mb)*(r-st.mean(rp)) for m,r in zip(ms,rp))/sum((m-mb)**2 for m in ms)
fit=[st.mean(rp)+sl*(m-mb) for m in ms]
se=math.sqrt(sum((r-f)**2 for r,f in zip(rp,fit))/(len(ms)-2)/sum((m-mb)**2 for m in ms))
print("pooled residual trend %+.3f +/- %.3f per doubling (%.1f standard errors)"%(sl,se,sl/se))
