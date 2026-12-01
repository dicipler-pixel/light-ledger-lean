# SCRIPT: FIT_GROWTH
# Growth laws (fits, not theorems) of the ledger pieces along the record rulers, at u = sqrt(kN) and u = N^(3/4).
import json, numpy as np
R = json.load(open("/home/claude/bb/true_r1/eye_ledger_out.json"))
for lab in ("u*=sqrt(kN)", "1N^3/4", "sqrtN"):
    rows = [r for r in R if r["set"] == "record" and r["ulab"] == lab]
    for lo in (29, 300):
        rr = [r for r in rows if r["k"] >= lo]
        N = np.array([r["N"] for r in rr], float); lN = np.log(N)
        out = []
        for key in ("ET", "EDGE", "LAG", "INT"):
            y = np.array([r[key] for r in rr], float)
            if key == "ET":
                y = y - np.array([r["E"] for r in rr], float)  # total slack ET - E
            sl = np.polyfit(lN, np.log(np.maximum(y, 1e-9)), 1)[0]
            out.append("%s~N^%.3f" % ("SLACK" if key == "ET" else key, sl))
        E = np.array([r["E"] for r in rr], float)
        out.append("E~N^%.3f" % np.polyfit(lN, np.log(E), 1)[0])
        d = np.array([r["defect"] for r in rr]); uu = np.array([r["u"] for r in rr], float)
        out.append("(1-F_int)/(u/N)~N^%.3f" % np.polyfit(lN, np.log(d / (uu / N)), 1)[0])
        print("%-12s k>=%4d n=%3d  " % (lab, lo, len(rr)) + "  ".join(out))
