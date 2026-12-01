# SCRIPT: ANALYZE_WINDOWS
# Reads window_sweep.jsonl. For m = 0 (empty window) prints, per source and q: P_far / hypergeometric and
# P_all / hypergeometric at t = 1, 2, 4, 6, 8, 10, 12 (the (*) quantity is P_all; P_far excludes windows near the
# doubling resonances). For m = 2, P_far / Poisson. Then the dilate-null ratios real / rinv at 1024 and 2048.
import json, math, collections
rows=[json.loads(l) for l in open('window_sweep.jsonl') if l.startswith('{')]
def get(d,t,m): return next(r for r in d['rows'] if r['t']==t and r['m']==m)
print("EMPTY WINDOWS (m = 0): P / hypergeometric ; 'all' = the (*) ensemble ; 'far' = away from resonances")
for d in rows:
    if d['src']!='real': continue
    s="%s q=%-5d imgs=%-6d"%(d['fam'],d['q'],d['images'])
    for t in (1,2,4,6,8,10,12):
        r=get(d,float(t),0); h=r['hyp_m0']
        s+=" | t=%d all %.3f far %s"%(t,r['P_all']/h,('%.3f'%(r['P_far']/h)) if r['P_far']>0 else '0')
    print(s)
print("\nBUDGET m = 2: P_far / Poisson")
for d in rows:
    if d['src']!='real': continue
    print("%s q=%-5d"%(d['fam'],d['q'])+"".join(" | t=%d %.3f"%(t,get(d,float(t),2)['P_far']/get(d,float(t),2)['poisson']) for t in (4,8,10,12,14,16)))
print("\nDILATE NULL: real / rinv (seeds) for P_far, m = 0 and m = 2")
by=collections.defaultdict(dict)
for d in rows: by[(d['fam'],d['q'])][d['src']]=d
for key,dd in sorted(by.items()):
    if 'real' not in dd or len(dd)<2: continue
    for m in (0,2):
        s="%s q=%d m=%d"%(key[0],key[1],m)
        for t in (4,6,8,10,12,14):
            re_=get(dd['real'],float(t),m)['P_far']; nul=[get(dd[x],float(t),m)['P_far'] for x in dd if x!='real']
            s+=" | t=%d %s"%(t,"/".join('%.2f'%(re_/z) if z>0 else 'inf' for z in nul))
        print(s)
