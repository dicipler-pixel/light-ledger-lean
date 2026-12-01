import numpy as np, json, time
from fractions import Fraction as F
from certify import certify
from search import make_mix, f, ab_mix
from hunt import refine, randstart

out={}
# m=5
t0=time.time(); rng=np.random.default_rng(11); bestv=1e9; bestx=None
while time.time()-t0<25:
    x0=randstart(5,2,rng); v,x=refine(5,3,2,x0,secs=12,seed=int(rng.integers(1e6)))
    if v<bestv: bestv=v; bestx=x.copy()
print("m=5 L=3 R=2 numeric",bestv,flush=True)
# m=7
t0=time.time(); bestv7=1e9; bestx7=None
while time.time()-t0<45:
    x0=randstart(7,3,rng); v,x=refine(7,3,3,x0,secs=20,seed=int(rng.integers(1e6)))
    if v<bestv7: bestv7=v; bestx7=x.copy()
print("m=7 L=3 R=3 numeric",bestv7,flush=True)
cands={(5,3,2):bestx,(7,3,3):bestx7}
hres=json.load(open("hunt_results.json"))
for k,v in hres.items():
    m,L,R=map(int,k.split(',')); cands[(m,L,R)]=np.array(v[1])
np.save("cands.npy",np.array([1]))
import pickle; pickle.dump(cands,open("cands.pkl","wb"))
res={}
for (m,L,R),x in cands.items():
    mix=make_mix(m,x,R)
    num,_,_=ab_mix(m,L,mix)
    t=time.time(); c=certify(m,L,mix)
    if c["ok"]:
        print(f"m={m} L={L} R={R}: numeric {num:.8f}  CERTIFIED ab = {float(c['ab']):.8f}  ({float(c['ab'])} vs 8/9={8/9:.8f}) dual_eq={c['dual_eq']} minslack={c['min_slack']}  [{time.time()-t:.1f}s]",flush=True)
        res[f"{m},{L},{R}"]=dict(num=num, ab=str(c['ab']), dual_eq=c['dual_eq'], min_slack=str(c['min_slack']), mix=c['mix'], N=c['N'], P=str(c['P']), S=str(c['S']))
    else:
        print(f"m={m} L={L} R={R}: numeric {num:.8f} CERT FAILED",flush=True)
    json.dump(res,open("cert_results.json","w"),indent=1)
