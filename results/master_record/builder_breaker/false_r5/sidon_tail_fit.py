# SCRIPT: SIDON_TAIL_FIT
# Item 2: a Sidon tail law for the fixed-point gap G0, fitted on Singer 2048 only, then tested at Singer 4096, 8192 and
# Bose 2048, 4096, 8192. Null = the parameter-free orbit law (it reproduces the all-dilates-of-one-orbit-set null to
# 1-3%: round-4 break seed means, quoted below). Law under test (atlas B151, offset curvature):
#   ln[ P_real(G0 > x) / P_null(G0 > x) ] = alpha - beta x^2,     x in mean gaps,
# with three scaling hypotheses for the transfer across q:  (H0) beta fixed;  (H1) beta * q fixed;  (H2) beta * q / m fixed
# (alpha is refitted? NO: alpha transfers as fitted, so each hypothesis is a zero-parameter prediction off the fit point).
# Reading: predicted against observed counts, Poisson z, and the summed chi-square per hypothesis.
import math, numpy as np
XS=np.array([8,12,16,20,24])
data={ # family q: (real counts, orbit-law expected counts) from g0_tails.out (all images)
 ('S',2048):([4910,840,110,17,2],[4797.3,853.4,134.8,19.9,2.6]),
 ('B',2048):([5281,921,139,17,1],[5277.1,941.0,149.3,22.2,3.0]),
 ('S',4096):([12572,2199,357,42,9],[12549.1,2295.2,378.3,58.4,8.2]),
 ('B',4096):([12629,2341,351,48,6],[12391.2,2269.7,375.1,58.2,8.2]),
 ('S',8192):([65877,12203,2017,315,52],[65996.1,12264.4,2070.5,328.6,47.9]),
 ('B',8192):([78215,14536,2309,352,51],[77906.2,14486.9,2448.8,389.4,57.0])}
dilate_null={('S',2048):[4784.4,855.1,134.4,21.2],('B',2048):[5273.3,944.2,150.8,23.6],('S',4096):[12664.4,2331.2,388.9,60.4],('B',4096):[12408.8,2286.8,388.4,56.4]}
print("orbit law against the dilate null (seed means, round-4 break), x = 8..20:")
for key,dn in dilate_null.items(): print("  %s %d: law/dilate-null %s"%(key[0],key[1],np.round(np.array(data[key][1][:4])/np.array(dn),3)))
obs,null=map(np.array,data[('S',2048)]); sel=obs>=5
w=obs[sel]; y=np.log(obs[sel]/null[sel]); X=np.column_stack([np.ones(sel.sum()),-XS[sel]**2.0])
W=np.diag(w); coef=np.linalg.solve(X.T@W@X,X.T@W@y); alpha,beta=coef
print("fit on Singer 2048 (x = 8..20, weights = counts): alpha = %+.4f, beta = %.3e per squared mean gap"%(alpha,beta))
qfit=2048; mfit=11
for hyp,scale in (('H0 beta fixed',lambda q,m:1.0),('H1 beta*q fixed',lambda q,m:qfit/q),('H2 beta*q/m fixed',lambda q,m:(qfit/mfit)/(q/m))):
    chi=0; lines=[]
    for (fam,q),(o,nl) in data.items():
        if (fam,q)==('S',2048): continue
        m=int(round(math.log2(q))); b=beta*scale(q,m)
        pred=np.array(nl)*np.exp(alpha-b*XS**2.0); o=np.array(o)
        z=(o-pred)/np.sqrt(pred); chi+=float((z[:4]**2).sum())
        lines.append("    %s %d: predicted %s observed %s z %s"%(fam,q,np.round(pred,1).tolist(),o.tolist(),np.round(z,1).tolist()))
    print("%s: chi-square over 5 test sets x 4 points (x = 8..20) = %.1f (20 points; null with no Sidon term: see below)"%(hyp,chi)); print("\n".join(lines))
chi0=0
for (fam,q),(o,nl) in data.items():
    if (fam,q)==('S',2048): continue
    o=np.array(o)[:4]; nl=np.array(nl)[:4]; chi0+=float((((o-nl)/np.sqrt(nl))**2).sum())
print("no Sidon term (pure orbit law), same 20 points: chi-square %.1f"%chi0)
# Opposite, written before this second run: drop the intercept (alpha = 0, a pure steepening that leaves the bulk
# alone), fit beta alone on Singer 2048, transfer with H0 and H1; and report the per-q deficit ratio real/null at
# x = 16 and 20 pooled, to read how the Sidon term moves with q.
o,nl=map(np.array,data[('S',2048)]); sel=(o>=5)&(XS>=12)
b1=float(-(o[sel]*np.log(o[sel]/nl[sel])*XS[sel]**2).sum()/(o[sel]*XS[sel]**4).sum())
print("\nalpha = 0 fit on Singer 2048 (x = 12..20): beta = %.3e"%b1)
for hyp,scale in (('H0 beta fixed',lambda q:1.0),('H1 beta*q fixed',lambda q:2048/q)):
    chi=0; zs=[]
    for (fam,q),(oo,nn) in data.items():
        if (fam,q)==('S',2048): continue
        pred=np.array(nn)*np.exp(-b1*scale(q)*XS**2.0); oo=np.array(oo); z=(oo-pred)/np.sqrt(pred); chi+=float((z[:4]**2).sum()); zs.append("%s%d %s"%(fam,q,np.round(z[:4],1).tolist()))
    print("  %s: chi-square (20 points) %.1f | %s"%(hyp,chi," ; ".join(zs)))
print("pooled real/null at x = 16 and 20 (counts summed):")
for key,(oo,nn) in data.items(): print("  %s %d: %.3f  (Poisson sd %.3f)"%(key[0],key[1],(oo[2]+oo[3])/(nn[2]+nn[3]),1/math.sqrt(nn[2]+nn[3])))
