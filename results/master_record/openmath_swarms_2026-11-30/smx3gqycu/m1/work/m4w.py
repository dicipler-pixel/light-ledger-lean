from exact import *
from fractions import Fraction as F
import json
def sym4(s): return [F(s),F(1,2)-F(s),F(1,2)-F(s),F(s)]
best=[]
for (s1,s2) in [(F(14,100),F(30,100)),(F(7,50),F(3,10)),(F(29,200),F(59,200)),(F(1,7),F(3,10)),(F(15,100),F(29,100)),(F(143,1000),F(297,1000))]:
    for lam in [F(1,2),F(9,20),F(11,20),F(4,5)]:
        for L in [3,4,6]:
            r=Fval([sym4(s1),sym4(s2)],[lam,1-lam],4,L)
            if r['kkt_ok'] and r['covering_bad']==0: best.append((r['ab'],s1,s2,lam,L,r))
best.sort(key=lambda z:z[0])
for b in best[:5]:
    print(f"m=4 L={b[4]}: ab={float(b[0]):.10f} atoms=({b[1]},{b[2]}) lam={b[3]}  a={float(b[5]['a']):.6f} b={float(b[5]['b']):.6f} P={float(b[5]['P']):.6f}")
# store best
b=best[0]
r=b[5]
D,ok,y,wvecs,G,h=D_exact([sym4(b[1]),sym4(b[2])],[b[3],1-b[3]],4,b[4])
rec=dict(name="m4_L%d"%b[4],m=4,L=b[4],N=4*b[4],weights=[str(b[3]),str(1-b[3])],
         kernels=[[str(x) for x in sym4(b[1])],[str(x) for x in sym4(b[2])]],
         w_components=[[str(x) for x in wv] for wv in wvecs],y_dual=[str(x) for x in y],
         P=str(r['P']),D=str(r['D']),a=str(r['a']),b=str(r['b']),ab=str(r['ab']),ab_float=float(r['ab']))
W=json.load(open('witnesses.json')); W[rec['name']]=rec; json.dump(W,open('witnesses.json','w'),indent=1)
print("stored",rec['name'])
