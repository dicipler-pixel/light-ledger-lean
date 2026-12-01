# SCRIPT: MODEL_PREFACTOR
# How large is the large-deviation prefactor in the round-3 inferred-rate reading? For the compound-Poisson model itself
# (simulated at the real M, cp_model_sim outputs), compare its own inferred rate ln M / t_m with the first-order rate
# I_cp(m / t_m). A ratio below 1 is the prefactor (many placements, polynomial factors); if it moves toward 1 with M,
# first-order comparisons at larger q (the Rokicki-Dogon rows) need a smaller correction.
import math, numpy as np
def I_cp(a):
    best=-1e9; th=-40.0
    while th<math.log(2)-1e-9:
        L=0.5*(math.exp(th)/(2-math.exp(th))-1); best=max(best,th*a-L); th+=0.001
    return best
Ms={'S2048':54498,'B2048':60016,'S4096':139968,'B4096':138240,'S8192':728208,'B8192':859950}
for key,M in Ms.items():
    r=[]
    for seed in (1,2,3):
        prof={int(a):float(b) for a,b,c in (l.split() for l in open('cpm_%s_s%d.txt'%(key,seed)))}
        r.append([ (math.log(M)/prof[m])/I_cp(m/prof[m]) for m in (8,12,16,24,32,40)])
    r=np.array(r).mean(axis=0)
    print("%s ln M=%.2f  model I_sim/I_cp at m=8,12,16,24,32,40: %s  mean %.3f"%(key,math.log(M),np.round(r,3),r.mean()))
