# SCRIPT: BRK2_EVENT_NULL
# Is "a record event adds a short end gap" more than the definition of an event?
# A nested step k -> k+1 adds one mark with end gap g. The floor-excess k - floor(sqrt N) rises exactly when
# floor(sqrt(N+g)) = floor(sqrt N), i.e. g < room := (floor(sqrt N)+1)^2 - N. Null: shuffle the gaps g across all nested
# steps (keep each step's N and k), and read g/(2k+1) on the steps that then rise.
import json, math, numpy as np
S = json.load(open("/home/claude/bb/true_r2_break/nested_steps.json"))
k = np.array([s["k"] for s in S]); g = np.array([s["g"] for s in S]); N = np.array([s["Nk"] for s in S])
room = (np.floor(np.sqrt(N)) + 1) ** 2 - N
rise = g < room
ratio = g / (2 * k + 1)
print("nested steps:", len(S), " rises (floor-excess goes up):", int(rise.sum()))
print("median g/(2k+1): all steps %.3f, rising steps %.3f, non-rising %.3f" % (np.median(ratio), np.median(ratio[rise]), np.median(ratio[~rise])))
print("room/(2k+1) median over steps %.3f; rising steps g/room median %.3f" % (np.median(room / (2 * k + 1)), np.median(g[rise] / room[rise])))
rng = np.random.default_rng(5); meds = []; fr = []
for _ in range(20000):
    gp = rng.permutation(g); r = gp < room
    if r.sum():
        meds.append(np.median(gp[r] / (2 * k[r] + 1))); fr.append(r.mean())
meds = np.array(meds)
print("null (shuffled gaps): median g/(2k+1) on rising steps: mean %.3f, 5-95%% [%.3f, %.3f]; rise fraction %.2f (actual %.2f)" %
      (meds.mean(), np.quantile(meds, .05), np.quantile(meds, .95), np.mean(fr), rise.mean()))
# the dE law: E rises by 2k+1-g > 0 iff g < 2k+1
print("steps with g < 2k+1 (E rises): %d of %d" % ((g < 2 * k + 1).sum(), len(g)))
json.dump(dict(n=len(S), rises=int(rise.sum()), med_all=float(np.median(ratio)), med_rise=float(np.median(ratio[rise])),
               null_mean=float(meds.mean()), null_q05=float(np.quantile(meds, .05)), null_q95=float(np.quantile(meds, .95))),
          open("/home/claude/bb/true_r2_break/brk2_event_null_out.json", "w"), indent=1)
# variant: shuffle the scaled gap g/(2k+1) instead of g (gaps grow with k)
meds2 = []; fr2 = []
for _ in range(20000):
    rp = rng.permutation(ratio); gp = rp * (2 * k + 1); r = gp < room
    if r.sum():
        meds2.append(np.median(rp[r])); fr2.append(r.mean())
meds2 = np.array(meds2)
print("null (shuffled scaled gaps): median g/(2k+1) on rising steps: mean %.3f, 5-95%% [%.3f, %.3f]; rise fraction %.2f" %
      (meds2.mean(), np.quantile(meds2, .05), np.quantile(meds2, .95), np.mean(fr2)))
