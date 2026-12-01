# SCRIPT: R2_POPULATION
# Every round-2 eye on the enumerated ruler populations (all Golomb rulers of 6..11 marks up to length G(k)+extra,
# from the breaker folder; up to 400 per k, drawn uniformly), each beside matched random k-subsets.
# Readings per k: medians of the even-dual witness rho^2 (F^2, push x pull, E_minus, E_plus), orientation spread, plus share,
# feedback depth-1 orientation (featureless prediction -1/3), Conjecture 2 floor on the repaired range for c >= 0.5.
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *
from r2_eyes import eyes
from r2_feedback_eyes import fb_eyes

rng = np.random.default_rng(42)
res = {}
for k in (6, 7, 8, 9, 10, 11):
    R = json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k))
    idx = rng.choice(len(R), min(400, len(R)), replace=False)
    real = []; rnd = []
    for i in idx:
        A = R[int(i)]
        e = eyes(A); f = fb_eyes(A); e["fb_orient1"] = f["orient_depth"][1]; e["rho2_fb"] = f["rho2_fb"]; real.append(e)
        B = random_matched(A, rng); e2 = eyes(B, sidon=False); f2 = fb_eyes(B); e2["fb_orient1"] = f2["orient_depth"][1]; e2["rho2_fb"] = f2["rho2_fb"]; rnd.append(e2)
    keys = ["rho2_F2", "rho2_push_pull", "rho2_Eminus", "rho2_Eplus", "rho2_fb", "plus_share", "fb_orient1", "first3", "last3"]
    summ = {}
    for key in keys:
        a = np.array([x[key] for x in real], float); b = np.array([x[key] for x in rnd], float)
        a = a[~np.isnan(a)]; b = b[~np.isnan(b)]
        summ[key] = (float(np.median(a)), float(np.median(b)))
    o = np.array([abs(x["orient"]) for x in real]); ob = np.array([abs(x["orient"]) for x in rnd])
    summ["abs_orient"] = (float(np.median(o)), float(np.median(ob)))
    fl = [min(x["conj2"][lab] for lab in ("N^3/4", "u*", "2N^3/4")) for x in real if x["c"] >= 0.5]
    summ["conj2_floor_c_ge_0.5"] = float(min(fl)) if fl else float("nan")
    res[k] = summ
    print("k=%d n=%d | " % (k, len(real)) + "  ".join("%s %.2f/%.2f" % (kk, v[0], v[1]) for kk, v in summ.items() if isinstance(v, tuple)) +
          "  | Conj2 floor (c>=0.5, u in N^3/4..2N^3/4) %.3f" % summ["conj2_floor_c_ge_0.5"], flush=True)
json.dump(res, open("/home/claude/bb/true_r2/r2_population_out.json", "w"), indent=1)
