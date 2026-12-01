import json
from fractions import Fraction as F
r=json.load(open("cert_results.json"))
def dec(fr,n=12): return f"{float(F(fr)):.{n}f}"
def gap(k): return f"{float(F(r[k]['ab'])-F(8,9)):+.3e}"
txt=open("report_template.md").read()
rep={
 "@ab532@": r['5,3,2']['ab'], "@S532@": dec(r['5,3,2']['S'],15), "@P532@": r['5,3,2']['P'],
 "@lam1@": r['5,3,2']['mix'][0][0], "@p1@": r['5,3,2']['mix'][0][1],
 "@lam2@": r['5,3,2']['mix'][1][0], "@p2@": r['5,3,2']['mix'][1][1],
 "@d532@": dec(r['5,3,2']['ab']), "@g532@": gap('5,3,2'),
 "@d633@": dec(r['6,3,3']['ab']), "@g633@": gap('6,3,3'),
 "@d643@": dec(r['6,4,3']['ab']), "@g643@": gap('6,4,3'),
 "@d733@": dec(r['7,3,3']['ab']), "@g733@": gap('7,3,3'),
 "@d834@": dec(r['8,3,4']['ab']), "@g834@": gap('8,3,4'),
 "@d824@": dec(r['8,2,4']['ab']), "@g824@": gap('8,2,4'),
}
for k,v in rep.items(): txt=txt.replace(k,str(v))
assert "@" not in txt.replace("@@",""), [l for l in txt.split("\n") if "@" in l]
open("../report.md","w").write(txt)
print("written")
