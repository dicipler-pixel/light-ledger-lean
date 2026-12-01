# SCRIPT: EXPONENT_EYE
# Target (1): is the cubic exponent of the round-5 vacancy law real, or a fit artefact?
# Data: the round-5 break's WINDOW_EYE sweep (window_sweep.jsonl: empty-window probability over all images and all
# translates, far from the doubling resonances) plus the recomputed q = 211 row (this folder). For each set and t:
#     y(t) = -ln(P_far(N=0) / hypergeometric),   weight = 1/variance, variance of ln P ~ 1/(P M k) (one empty run per gap).
# Fits, all weighted least squares on y:
#   fixed exponent a in {2, 3, 4}:  y = c t^a / q      (one c per group)
#   free exponent:                  y = c t^a / q^b    (c, a, b free)
# Groups: Singer powers of 2 (q >= 256), Bose powers of 2 (q >= 256), prime q. Hold-outs: fit on Singer q <= 1024 and
# predict Singer 2048, 4096; fit on Singer and predict Bose; and the same for the split pieces
#   symmetric part y_sym = -ln(P_rinv / hyp), Sidon part y_S = -ln(P_real / P_rinv)   (rinv = dilate null, 2 seeds).
# Each set's readings are also written to mixer_eyes/ as its own CSV on its own clock t [mean gaps].
import json, math, numpy as np, os, glob
rows=[json.loads(l) for l in open('/home/claude/bb/false_r5_break/window_sweep.jsonl') if l.startswith('{')]
for f in glob.glob('window_q211.jsonl'):
    for l in open(f):
        if l.startswith('{'): rows.append(json.loads(l))
def get(fam,q,src):
    c=[d for d in rows if d['fam']==fam and d['q']==q and d['src']==src]; return c[-1] if c else None
def series(d):
    hyp={r['t']:r['hyp_m0'] for r in d['rows'] if r['m']==0}
    out=[]
    for r in d['rows']:
        if r['m']!=0 or r['t']<4: continue
        P=r['P_far']; n=P*d['images']*d['k']*(1-d['near_fraction'])
        if P<=0 or n<20: continue
        out.append((r['t'],-math.log(P/hyp[r['t']]),1.0/max(1.0/n,1e-12),P,hyp[r['t']]))
    return out
groups={'Singer powers of 2':[('S',q) for q in (256,512,1024,2048,4096)],'Bose powers of 2':[('B',q) for q in (256,512,1024,2048,4096)],
        'prime q (v composite except 101)':[('S',q) for q in (101,211,401,809,1601,2003)]}
os.makedirs('mixer_eyes',exist_ok=True)
data={}
for g,lst in groups.items():
    for fam,q in lst:
        d=get(fam,q,'real')
        if d is None: continue
        s=series(d); data[(fam,q)]=s
        with open('mixer_eyes/vacancy_far_%s%d.csv'%(fam,q),'w') as f:
            f.write("t [mean gaps],P_far empty [probability],hypergeometric [probability],ratio P_far/hyp [ratio],c3 = -ln(ratio) q/t^3 [dimensionless],c2 = -ln(ratio) q/t^2 [dimensionless],c4 = -ln(ratio) q/t^4 [dimensionless]\n")
            for t,y,w,P,h in s: f.write("%g,%.6e,%.6e,%.6f,%.5f,%.5f,%.6f\n"%(t,P,h,P/h,y*q/t**3,y*q/t**2,y*q/t**4))
def fit_fixed(pts,a):
    # pts: (t,q,y,w); y = c t^a/q
    X=np.array([t**a/q for t,q,y,w in pts]); Y=np.array([y for t,q,y,w in pts]); W=np.array([w for t,q,y,w in pts])
    c=float((W*X*Y).sum()/(W*X*X).sum()); chi=float((W*(Y-c*X)**2).sum()); return c,chi
def fit_free(pts):
    best=None
    for a in np.arange(1.0,5.01,0.05):
        for b in np.arange(0.4,1.61,0.05):
            X=np.array([t**a/q**b for t,q,y,w in pts]); Y=np.array([y for t,q,y,w in pts]); W=np.array([w for t,q,y,w in pts])
            c=float((W*X*Y).sum()/(W*X*X).sum()); chi=float((W*(Y-c*X)**2).sum())
            if best is None or chi<best[0]: best=(chi,a,b,c)
    return best
def pts_of(keys,src='real'):
    P=[]
    for key in keys:
        for t,y,w,_,_ in data.get(key,[]): P.append((t,key[1],y,w))
    return P
print("(1a) fixed and free exponents, per group (weighted chi-square; points = (q,t) cells)")
for g,lst in groups.items():
    pts=pts_of(lst)
    if len(pts)<4: continue
    res=[(a,)+fit_fixed(pts,a) for a in (2,3,4)]; fr=fit_free(pts)
    print("  %-34s %2d points | a=2: c %.3f chi %.0f | a=3: c %.3f chi %.0f | a=4: c %.4f chi %.0f | free: a %.2f b %.2f c %.3f chi %.0f"%(
        g,len(pts),res[0][1],res[0][2],res[1][1],res[1][2],res[2][1],res[2][2],fr[1],fr[2],fr[3],fr[0]))
print("(1b) hold-outs (fit on the first set, chi-square per point on the second)")
def holdout(trainkeys,testkeys,label):
    tr=pts_of(trainkeys); te=pts_of(testkeys); line=[]
    for a in (2,3,4):
        c,_=fit_fixed(tr,a); chi=sum(w*(y-c*t**a/q)**2 for t,q,y,w in te); line.append("a=%d chi/pt %.1f"%(a,chi/len(te)))
    fr=fit_free(tr); chi=sum(w*(y-fr[3]*t**fr[1]/q**fr[2])**2 for t,q,y,w in te); line.append("free(a %.2f b %.2f) chi/pt %.1f"%(fr[1],fr[2],chi/len(te)))
    print("  %-52s %s"%(label," | ".join(line)))
holdout([('S',256),('S',512),('S',1024)],[('S',2048),('S',4096)],'Singer q<=1024 -> Singer 2048, 4096')
holdout([('S',q) for q in (256,512,1024,2048,4096)],[('B',q) for q in (256,512,1024,2048,4096)],'all Singer -> all Bose')
holdout([('B',q) for q in (256,512,1024,2048,4096)],[('S',q) for q in (256,512,1024,2048,4096)],'all Bose -> all Singer')
print("(1c) the split: symmetric part (dilate null / hyp) and Sidon part (real / dilate null), per t; c3 and c2 readings")
for fam,q in (('S',1024),('S',2048),('B',1024),('B',2048)):
    real=get(fam,q,'real'); nulls=[get(fam,q,s) for s in ('1','2') if get(fam,q,s)]
    if not real or not nulls: continue
    f=open('mixer_eyes/vacancy_split_%s%d.csv'%(fam,q),'w')
    f.write("t [mean gaps],symmetric part -ln(P_rinv/hyp) [nats],Sidon part -ln(P_real/P_rinv) [nats],Sidon c3 [dimensionless],Sidon c2 [dimensionless],symmetric c3 [dimensionless],symmetric c2 [dimensionless],seed spread of symmetric part [nats]\n")
    lines=[]
    for r in real['rows']:
        if r['m']!=0 or r['t']<4: continue
        t=r['t']; h=r['hyp_m0']; pr=r['P_far']
        pn=[next(x['P_far'] for x in n['rows'] if x['t']==t and x['m']==0) for n in nulls]
        if pr<=0 or min(pn)<=0: continue
        ys=[-math.log(x/h) for x in pn]; ysym=float(np.mean(ys)); yS=-math.log(pr/np.mean(pn))
        f.write("%g,%.5f,%.5f,%.4f,%.4f,%.4f,%.4f,%.5f\n"%(t,ysym,yS,yS*q/t**3,yS*q/t**2,ysym*q/t**3,ysym*q/t**2,(max(ys)-min(ys))/2))
        lines.append("t=%g sym %.3f (c3 %.3f c2 %.2f, seed half-spread %.3f) Sidon %.3f (c3 %.3f c2 %.2f)"%(t,ysym,ysym*q/t**3,ysym*q/t**2,(max(ys)-min(ys))/2,yS,yS*q/t**3,yS*q/t**2))
    f.close(); print("  %s %d: "%(fam,q)+" | ".join(lines))
