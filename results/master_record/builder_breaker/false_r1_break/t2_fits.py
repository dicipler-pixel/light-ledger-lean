# SCRIPT: T2_FITS
# Breaker check of T2 claims. (1) Exact optimal Golomb ruler lengths k=10..28 (standard OGR table, k=21 included):
# can s_k = k^2 - length tell k^1.5 from k ln k? Fit one- and two-parameter forms of each law, compare by AIC.
# (2) Rokicki-Dogon record qualities b(R) = k - sqrt(length) along q = 2^11..2^21 (their page, fetched 1 Dec 2026):
# growth law of the excess along powers of two: linear in ln N, power of ln N, power of N.
import numpy as np, math
OGR={10:55,11:72,12:85,13:106,14:127,15:151,16:177,17:199,18:216,19:246,20:283,21:333,22:356,23:372,24:425,25:480,26:492,27:553,28:585}
k=np.array(sorted(OGR)); s=np.array([kk*kk-OGR[kk] for kk in k],float)
def fit(cols):
    X=np.column_stack(cols); c,res,_,_=np.linalg.lstsq(X,s,rcond=None); r=s-X@c; n=len(s); rss=(r**2).sum()
    return c, math.sqrt(rss/n), n*math.log(rss/n)+2*len(cols)
forms={'A1 c k^1.5':[k**1.5],'A2 c k^1.5 + b k':[k**1.5,k],'B1 a k ln k':[k*np.log(k)],'B2 a k ln k + b k':[k*np.log(k),k],
       'C2 c k^1.5 + a k ln k':[k**1.5,k*np.log(k)]}
print("(1) exact optima k=10..28, 19 values")
for name,cols in forms.items():
    c,rms,aic=fit(cols); print("  %-24s coef %s  rms %.2f  AIC %.2f"%(name,np.round(c,3),rms,aic))
# out of sample: best known savings (lower bounds) from the master record table
tab={89:1143,293:5213,833:21562,2046:68053,3999:116357}
cA,_,_=fit(forms['A2 c k^1.5 + b k']); cB,_,_=fit(forms['B2 a k ln k + b k'])
print("  out of sample (two-parameter forms):")
for kk,sv in tab.items(): print("   k=%5d best-known s=%7d  A2 %9.0f  B2 %9.0f"%(kk,sv,cA[0]*kk**1.5+cA[1]*kk,cB[0]*kk*math.log(kk)+cB[1]*kk))
# (2) Rokicki-Dogon records along powers of two
RD={11:16.70,12:19.87,13:22.13,14:24.60,15:28.74,16:31.23,17:36.65,18:33.97,19:35.90,20:38.39,21:40.76}
m=np.array(sorted(RD)); b=np.array([RD[i] for i in m]); lnq=m*math.log(2); lnN=2*lnq
print("(2) Rokicki-Dogon b(R) along q=2^m, m=11..21")
print("   b/ln q:",np.round(b/lnq,2)); print("   b/ln N:",np.round(b/lnN,2)); print("   b/N^(1/4):",np.round(b/np.exp(lnN/4),4))
def lin(xc,y):
    X=np.column_stack([xc,np.ones_like(xc)]); c,_,_,_=np.linalg.lstsq(X,y,rcond=None); r=y-X@c; return c,math.sqrt((r**2).mean())
c1,r1=lin(lnN,b); print("   b = %.3f ln N %+.2f  rms %.2f"%(c1[0],c1[1],r1))
c2,r2=lin(np.log(lnN),np.log(b)); print("   b = %.3f (ln N)^%.3f  rms(log) %.4f"%(math.exp(c2[1]),c2[0],r2))
c3,r3=lin(lnN,np.log(b)); print("   b = %.3f N^%.4f  rms(log) %.4f"%(math.exp(c3[1]),c3[0],r3))
# mechanism prediction for the doubling fixed-point gap alone, full search over M = phi(v)/(6m) ~ q^2/(6m) images:
# excess of the empty fixed-point bubble ~ 1/2 + Gamma/(2q), Gamma ~ 2q(ln M + ln ln M + gamma)
for mm in (11,13,15,17,19,21):
    q=2.0**mm; M=q*q/(6*mm); pred=0.5+(math.log(M)+math.log(math.log(M))+0.5772)
    print("   m=%d  empty fixed-point bubble prediction %.2f   x1.25 (marks inside) %.2f   RD %.2f"%(mm,pred,1.25*pred,RD[mm]))
