# SCRIPT: R2_ENDLEMMA_ALL
# Sidon end lemma on every Sidon data set (optima, all records, the 4,091-mark ruler, Singer and Bose dilates), at
# u = N^(3/4)/2, N^(3/4), 2 N^(3/4): EDGE_L and EDGE_R must each be >= the derived bound (a failure breaks the lemma).
# Reports the smallest ratio wall/bound and the bound's size as a fraction of u and of sqrt(N).
import sys, math, json
import numpy as np
sys.path.insert(0, "/home/claude/bb/true_r2")
from r2_lib import *
from r2_eyes import edge_lr
viol = 0; n = 0; worst = 1e9; fr_u = []; fr_s = []
for name, kind, A in datasets():
    k = len(A); N = A[-1] + 1
    for x in (0.5, 1, 2):
        u = max(2, min(N - 1, int(round(x * N ** 0.75))))
        EL, ER = edge_lr(A, u); b = sidon_end_bound(k, N, u); n += 1
        if min(EL, ER) < b - 1e-9:
            viol += 1; print("VIOLATION", name, u, EL, ER, b)
        if b > 0:
            worst = min(worst, min(EL, ER) / b); fr_u.append(2 * b / u); fr_s.append(2 * b / math.sqrt(N))
print("Sidon end lemma on all Sidon data: %d readings, %d violations, smallest wall/bound %.2f; 2*bound/u max %.3f; 2*bound/sqrtN range %.2f..%.2f"
      % (n, viol, worst, max(fr_u), min(fr_s), max(fr_s)))
