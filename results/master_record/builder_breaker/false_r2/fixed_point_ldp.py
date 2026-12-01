# SCRIPT: FIXED_POINT_LDP
# Half-density large-deviation rate at the doubling fixed point (derived model): the count of marks in (0, y], y = t mean
# gaps, is compound Poisson: Poisson(t/2) antipodal marks, each carrying a doubling chain of length c with P(c = j) = 2^-j.
# Rate I_fix(alpha) = sup_s [ -s alpha t - (t/2)(E e^{-s c} - 1) ] / t, with E e^{-s c} = (e^{-s}/2)/(1 - e^{-s}/2).
# Compared with the plain Poisson rate I(alpha) = alpha ln alpha - alpha + 1. General p: Poisson((1-1/p) t), P(c=j) = (p-1) p^-j.
import math
def rate_compound(alpha,p):
    lam=1-1/p; best=0
    for i in range(1,4000):
        s=i/400.0; z=math.exp(-s)
        mgf=(p-1)*(z/p)/(1-z/p)      # E e^{-s c}, P(c=j)=(p-1)p^{-j}
        val=-s*alpha-lam*(mgf-1)
        best=max(best,val)
    return best
pois=lambda a: a*math.log(a)-a+1
for alpha in (0.25,0.5,0.75):
    print("alpha=%.2f  Poisson %.4f | fixed point p=2 %.4f  p=3 %.4f  p=5 %.4f"%(alpha,pois(alpha),rate_compound(alpha,2),rate_compound(alpha,3),rate_compound(alpha,5)))
print("vacancy (alpha=0): Poisson 1, fixed point p=2 %.3f (= 1/2), p=5 %.3f (= 4/5)"%(rate_compound(1e-9,2),rate_compound(1e-9,5)))
# Inside-mark gain: a bubble of t mean gaps with alpha*t marks has excess about t(1/2 - alpha); reaching it among M images
# needs t * rate = ln M, so excess / ln M = (1/2 - alpha)/rate(alpha). Empty bubble: generic 1/2, fixed point (p=2) 1.
best_g=max(((0.5-a)/pois(a),a) for a in [i/1000 for i in range(1,500)])
best_f=max(((0.5-a)/rate_compound(a,2),a) for a in [i/200 for i in range(1,100)])
print("excess per ln M: generic empty 0.500, best %.3f at alpha %.3f (gain %.2f) | fixed point p=2 empty 1.000, best %.3f at alpha %.3f (gain %.2f)"%(best_g[0],best_g[1],best_g[0]/0.5,best_f[0],best_f[1],best_f[0]))
