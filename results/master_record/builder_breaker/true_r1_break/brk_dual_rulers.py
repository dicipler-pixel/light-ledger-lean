# SCRIPT: BRK_DUAL_RULERS
# The dual-flow eyes (signed two-wall flow, feedback wall weight, two books) on real rulers and at the record events.
# Readings per set at u* = sqrt(kN):
#   orient = corr(a_t, F_t) along the slide (F = WR - WL). Mirror-odd: a ruler and its reflection read +x and -x.
#   rho2_fb = corr(a_t, FL+FR)^2 for the feedback wall weight (compare the builder's rank-one rho^2 0.03-0.26).
#   rho2_F2 = corr(a_t, F^2)^2;  plus_share = sum E_plus / (sum E_plus + sum E_minus) at reach s = u.
#   edge_flow = sum of a_t F_t over EDGE windows / sum over all windows (where the push-pull sits).
# Event reading: for each record cluster, the same eyes, plus a NESTING test: is ruler k a translate of a sub-window
# (consecutive marks) of ruler k+1, or both windows of one cyclic set? If nested, 'slack moves from LAG to EDGE at
# a record' is the effect of adding one mark at one end, i.e. the boundary moved, by construction.
# Predictions before running: (i) orient is small (|orient| < 0.2) on cut cyclic sets (no preferred direction) - fails if large;
# (ii) the feedback wall weight's rho2 is not near 1 (it is a cross-wall weight) - fails if > 0.8.
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r1_break")
from brk_lib import *
from brk_dual_flow import window_rows


def eyes(A, u, s, stride):
    R, berr = window_rows(A, u, s, tstride=stride)
    N = A[-1] + 1
    t = R[:, 0]; a = R[:, 1]; F = R[:, 3] - R[:, 2]; fb = R[:, 4] + R[:, 5]
    def corr(x, y):
        return float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else float("nan")
    edge = (t < 0) | (t + u > N)
    aF = (a - a.mean()) * F
    return dict(orient=corr(a, F), rho2_fb=corr(a, fb) ** 2, rho2_F2=corr(a, F * F) ** 2,
                plus_share=float(R[:, 7].sum() / max(1e-12, R[:, 6].sum() + R[:, 7].sum())),
                plus_share_fb=float(R[:, 9].sum() / max(1e-12, R[:, 8].sum() + R[:, 9].sum())),
                edge_flow=float(aF[edge].sum() / aF.sum()) if aF.sum() != 0 else float("nan"), budget_err=berr)


def nested(A, B):
    """is A (k marks) equal, up to translation, to k consecutive marks of B (k+j marks)? also try the mirror of A"""
    k = len(A)
    for C in (A, sorted(A[-1] - x for x in A)):
        Cs = np.array(C)
        for i in range(len(B) - k + 1):
            W = np.array(B[i:i + k]); W = W - W[0]
            if np.array_equal(W, Cs):
                return True
    return False


if __name__ == "__main__":
    rec = load_records()
    out = {"sets": [], "events": []}
    sets = [("optimal", rec[k]) for k in (10, 14, 18, 24, 28)]
    sets += [("optimal_mirror", sorted(rec[28][-1] - x for x in rec[28]))]
    for p in (31, 61):
        S, v = singer2(p); sets.append(("singer_cut", cut_at(S, v, int(np.argmax(gaps(S, v))))))
    sets += [("record", rec[k]) for k in (54, 89, 138, 293)]
    for name, A in sets:
        k = len(A); N = A[-1] + 1; u = int(round(math.sqrt(k * N)))
        stride = max(1, (N + u) // 3000)
        e = eyes(A, u, u, stride); e2 = eyes(A, u, max(2, u // 2), stride)
        row = dict(set=name, k=k, N=N, u=u, full=e, half=e2); out["sets"].append(row)
        print("%-15s k=%4d u=%5d | s=u: orient %+.3f rho2_fb %.2f rho2_F2 %.2f plus_share %.3f (fb %.3f) edge_flow %+.2f | s=u/2: orient %+.3f rho2_fb %.2f"
              % (name, k, u, e["orient"], e["rho2_fb"], e["rho2_F2"], e["plus_share"], e["plus_share_fb"], e["edge_flow"], e2["orient"], e2["rho2_fb"]))
    print("\nrecord events (u* each; stride so that ~2500 windows; feedback is a coarse slide at that stride)")
    clusters = [(605, 606, 607, 608), (1311, 1312, 1313), (2043, 2044, 2045, 2046)]
    recs = {606, 1312, 2046}
    for grp in clusters:
        for k in grp:
            if k not in rec:
                continue
            A = rec[k]; N = A[-1] + 1; u = int(round(math.sqrt(k * N)))
            stride = max(1, (N + u) // 2500)
            e = eyes(A, u, max(2, u // 2), stride)
            nxt = rec.get(k + 1)
            ne = nested(A, nxt) if nxt else None
            out["events"].append(dict(k=k, record=k in recs, N=N, u=u, nested_in_next=ne, **e))
            print("  k=%5d %-6s N=%8d | orient %+.3f rho2_fb %.2f rho2_F2 %.2f edge_flow %+.2f | ruler is a sub-window of ruler k+1: %s"
                  % (k, "RECORD" if k in recs else "", N, e["orient"], e["rho2_fb"], e["rho2_F2"], e["edge_flow"], ne))
    json.dump(out, open("/home/claude/bb/true_r1_break/brk_dual_rulers_out.json", "w"), indent=1)
