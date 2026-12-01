# SCRIPT: TWO_WALLS_EYE
# Owner's direction: read BOTH walls of each gap separately and signed, add a back-reaction term
# (how the marks just outside respond to the gap's size across the phase-turned family of dilates),
# and keep the two books on a fixed budget.
# Frame: the multiplier-fixed translate D' (p*D' = D'), so the fixed point 0 gives every image a natural
# left/right orientation. For every distinct image u*D' (and the same number of random k-subsets):
#   G      = largest gap; gL, gR = the gaps just left and right of it (the two walls' outside neighbours)
#   Y-, Y+ = for the gap containing 0: distance from 0 to its left wall and to its right wall (signed sides)
#   books on the cyclic weighted next-mark shift H (H e_i = g_i e_{i+1}):
#       E_minus = (1/8)||[H,H*]||^2 = (1/8) sum_i (g_i^2 - g_{i+1}^2)^2
#       E_plus  = (1/8)||H^2 - H*^2||^2 = (1/4) sum_i g_i^2 g_{i+1}^2
#       budget  = E_minus + E_plus = (1/4) sum_i g_i^4   (identity checked numerically below)
# Readings: back-reaction corr(G, gL+gR); signed wall share gR/(gL+gR); fixed-point split Y+/(Y-+Y+) and
# corr(Y-,Y+); parity of the fixed-point walls and the forced echo marks 2b, 4b; whether the book share
# E_minus/budget sees which image holds the largest gap (Spearman rho), Singer vs random.
import subprocess, sys, json, math
import numpy as np
def pp(q):
    for p in range(2,q+1):
        if q%p==0:
            m,t=0,q
            while t%p==0: t//=p; m+=1
            return p,m
def spearman(a,b):
    ra=np.argsort(np.argsort(a)); rb=np.argsort(np.argsort(b)); return float(np.corrcoef(ra,rb)[0,1])
rng=np.random.default_rng(5)
for q in [int(a) for a in sys.argv[1:]]:
    p,m=pp(q); v=q*q+q+1; k=q+1
    D=np.array([int(z) for z in subprocess.run(['./singer_bubble_eye_d',str(q),str(p),str(m),'3','0','dump'],capture_output=True,text=True).stdout.split()],dtype=np.int64)
    Ds=set(D.tolist()); pD=(p*D)%v
    sh=next(t for t in ((int(pD[0])-int(d))%v for d in D) if set(((pD-t)%v).tolist())==Ds)
    gg=math.gcd(p-1,v); assert sh%gg==0
    c=((sh//gg)*pow((p-1)//gg,-1,v//gg))%(v//gg); Dp=np.sort((D-c)%v)
    assert set(((p*Dp)%v).tolist())==set(Dp.tolist())
    ordp=1; t=p%v
    while t!=1: t=t*p%v; ordp+=1
    seen=np.zeros(v,bool); g=np.gcd(np.arange(v,dtype=np.int64),v); us=[]
    for u in range(1,v):
        if seen[u] or g[u]!=1: continue
        w=u
        for j in range(ordp): seen[w]=True; seen[v-w]=True; w=w*p%v
        us.append(u)
    us=np.array(us,dtype=np.int64); M=len(us)
    def readings(X):
        X=np.sort(X,axis=1); Gp=np.diff(np.concatenate([X,X[:,:1]+v],axis=1),axis=1).astype(float)
        n=len(X); i=np.argmax(Gp,axis=1); r=np.arange(n)
        G=Gp[r,i]; gL=Gp[r,(i-1)%k]; gR=Gp[r,(i+1)%k]
        Em=(1/8)*((Gp**2-np.roll(Gp,-1,axis=1)**2)**2).sum(1); Ep=(1/4)*((Gp**2)*(np.roll(Gp,-1,axis=1)**2)).sum(1)
        bud=(1/4)*(Gp**4).sum(1)
        # gap containing the fixed point 0 (= v): the wrap gap from the last mark to the first mark + v
        b=X[:,0].astype(float); a=(v-X[:,-1]).astype(float)   # Y+ = b (right wall), Y- = a (left wall)
        return G,gL,gR,Em,Ep,bud,a,b,X
    out={}
    for lab in ('singer','random'):
        acc=[[] for _ in range(9)]
        for s in range(0,M,1500):
            if lab=='singer': X=(us[s:s+1500,None]*Dp[None,:])%v
            else:
                n=min(1500,M-s); X=np.array([rng.choice(v,k,replace=False) for _ in range(n)],dtype=np.int64)
            R=readings(X)
            for j in range(9): acc[j].append(R[j])
        G,gL,gR,Em,Ep,bud,a,b,X=[np.concatenate(z) for z in acc]
        assert np.allclose(Em+Ep,bud)
        share=Em/bud; mu=v/k
        row=dict(back_reaction_corr_G_vs_walls=float(np.corrcoef(G,gL+gR)[0,1]),
                 mean_wall_neighbours_over_mean_gap=float(((gL+gR)/2).mean()/mu),
                 top_decile_G_wall_neighbours_over_mean_gap=float(((gL+gR)/2)[G>=np.quantile(G,0.9)].mean()/mu),
                 signed_wall_share_sd=float((gR/(gL+gR)).std()),
                 spearman_bookshare_vs_G=spearman(share,G),
                 spearman_Eplus_over_budget_vs_G=spearman(Ep/bud,G),
                 fixedpoint_gap_mean_over_mu=float((a+b).mean()/mu),
                 corr_Yminus_Yplus=float(np.corrcoef(a,b)[0,1]),
                 Yplus_share_quartiles=[round(float(z),3) for z in np.quantile(b/(a+b),[0.25,0.5,0.75])])
        if lab=='singer':
            # parity of the fixed-point walls (representatives in (-v/2, v/2)) and forced echo marks
            rw=X[:,0]; lw=X[:,-1]-v
            odd_r=float((rw%2==1).mean()) if p==2 else float((rw%p!=0).mean())
            odd_l=float(((-lw)%2==1).mean()) if p==2 else float(((-lw)%p!=0).mean())
            Ss=[set(x.tolist()) for x in X[:200]]
            echo=np.mean([all(((p**j)*int(x[0]))%v in S for j in range(1,4) if (p**j)*int(x[0])<v/2) for x,S in zip(X[:200],Ss)])
            row.update(right_wall_not_divisible_by_p=odd_r,left_wall_not_divisible_by_p=odd_l,echo_marks_pb_p2b_p3b_present=float(echo),
                       max_fixedpoint_gap_over_max_gap=float((a+b).max()/G.max()))
        out[lab]=row
    print(json.dumps(dict(q=q,p=p,images=M,**out))); sys.stdout.flush()
