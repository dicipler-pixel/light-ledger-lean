import numpy as np, json, time, pickle
from certify import certify
from search import make_mix, ab_mix
cands=pickle.load(open("cands.pkl","rb"))
res={}
for (m,L,R),x in sorted(cands.items()):
    mix=make_mix(m,x,R)
    num,_,_=ab_mix(m,L,mix)
    t=time.time(); c=certify(m,L,mix)
    if c.get("ok"):
        print(f"m={m} L={L} R={R}: numeric {num:.8f}  CERTIFIED ab={float(c['ab']):.9f}  dual_eq={c['dual_eq']} minslack={float(c['min_slack']):.2e} ab-8/9={float(c['ab'])-8/9:+.3e}  [{time.time()-t:.1f}s]",flush=True)
        res[f"{m},{L},{R}"]=dict(num=num, ab=str(c['ab']), abf=float(c['ab']), dual_eq=bool(c['dual_eq']),
                                 min_slack=str(c['min_slack']), N=c['N'], P=str(c['P']), S=str(c['S']), mix=c['mix'])
    else:
        print(f"m={m} L={L} R={R}: numeric {num:.8f} CERT FAILED {c.get('why')}",flush=True)
    json.dump(res,open("cert_results.json","w"),indent=1)
