# SCRIPT: ANALYZE_DEFICIENCY
# Long-scale deficiency eye (target T2). For each q: the largest deficit Delta(L) = kL/v - fewest marks in an
# arc of length L, over all images, at L = q/4 * sqrt2^j up to v/2; the excess from cutting that arc,
# k - minc - sqrt(v - L); and the growth of Delta with t = Lk/v, Singer against random k-subsets.
# For Erdos 30 to fail by cutting, Delta(L) - L/(2 sqrt v) would have to grow like a power of q.
import json, math
rows=[json.loads(l) for l in open('deficiency.jsonl') if l.startswith('{')]
rows.sort(key=lambda r:r['q'])
print("q      best-excess S (t at best)   best-excess R   Delta at t~sqrt(q): S / R   Delta at largest L: S / R   (largest t)")
summary=[]
for r in rows:
    q,v,k=r['q'],r['v'],r['k']
    def ex(T):
        return max(((k-mc-math.sqrt(v-L)),L*k/v) for L,mc in zip(r['L'],T['minc']))
    eS,tS=ex(r['singer']); eR,tR=ex(r['rand'])
    ts=[L*k/v for L in r['L']]
    j=min(range(len(ts)),key=lambda i:abs(ts[i]-math.sqrt(q)))
    summary.append(dict(q=q,eS=eS,tS=tS,eR=eR,dS_last=r['singer']['maxdef'][-1],dR_last=r['rand']['maxdef'][-1],t_last=ts[-1],dS_mid=r['singer']['maxdef'][j],dR_mid=r['rand']['maxdef'][j],t_mid=ts[j]))
    if q in (16,31,64,101,128,199,256,331,397,521,625,729,733,961,967,1024,1031,1369,2048):
        s=summary[-1]
        print("%-6d %6.2f (t=%5.1f)            %6.2f          %5.2f / %5.2f (t=%4.1f)        %6.2f / %6.2f   (t=%.0f)"%(q,eS,tS,eR,s['dS_mid'],s['dR_mid'],s['t_mid'],s['dS_last'],s['dR_last'],s['t_last']))
big=[s for s in summary if s['q']>=64]
print("Singer long-scale deficit below random at the largest L in %d of %d q"%(sum(s['dS_last']<s['dR_last'] for s in big),len(big)))
print("mean ratio Delta_S/Delta_R at largest L: %.3f ; mean Delta_S/(sqrt(q)*ln q) at largest L: %.3f (min %.3f max %.3f)"%(
    sum(s['dS_last']/s['dR_last'] for s in big)/len(big), sum(s['dS_last']/(math.sqrt(s['q'])*math.log(s['q'])) for s in big)/len(big),
    min(s['dS_last']/(math.sqrt(s['q'])*math.log(s['q'])) for s in big), max(s['dS_last']/(math.sqrt(s['q'])*math.log(s['q'])) for s in big)))
print("t at which the best long-scale excess is reached (Singer): median %.1f, max %.1f"%(sorted(s['tS'] for s in big)[len(big)//2],max(s['tS'] for s in big)))
json.dump(summary,open('deficiency_summary.json','w'),indent=0)
