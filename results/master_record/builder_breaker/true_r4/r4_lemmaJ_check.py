# SCRIPT: R4_LEMMAJ_CHECK
# Lemma J must hold on every Sidon set (it is a theorem): C(C(J-1),2) + C(C'(J-1),2) + x(J) + S_J/J <= J - 1, with S_J the
# interior pair moment over windows of length J inside [J, L-J]. Checked on every enumerated ruler (6..11 marks, every
# J with 2J <= L-1) and on records; a single violation breaks it. Also reports how often it is TIGHT (equality).
import sys, json, math
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r4")
from r4_lib import *
def check(A):
    A = np.asarray(sorted(A)); N = int(A[-1]) + 1; L = N - 1
    ind = np.zeros(N + 1, np.int64); np.add.at(ind, A + 1, 1); Cs = np.cumsum(ind)
    r = lag_mult(A.tolist(), N); v = t = n = 0
    for J in range(2, N):
        if 2 * J > L - 1:
            break
        C = int(Cs[J]); Cp = int(np.sum(A >= L - J + 1)); x = int(np.sum(r[1:J] == 0))
        lo, hi = J, L - J
        S = 0.0
        if hi - lo + 1 >= J:
            tt = np.arange(lo, hi - J + 2); a = Cs[tt + J] - Cs[tt]; S = float((a * (a - 1) / 2).sum())
        lhs = C * (C - 1) / 2 + Cp * (Cp - 1) / 2 + x + S / J
        n += 1; v += lhs > J - 1 + 1e-9; t += abs(lhs - (J - 1)) < 1e-9
    return n, v, t
N_ = V = Tt = 0
for k in range(6, 12):
    for A in json.load(open("/home/claude/bb/true_r1_break/rulers_k%d.json" % k)):
        n, v, t = check(A); N_ += n; V += v; Tt += t
rec = load_records()
for k in (29, 54, 89, 138):
    n, v, t = check(rec[k]); N_ += n; V += v; Tt += t
print("Lemma J: %d readings, %d violations, %d tight (equality)" % (N_, V, Tt))
