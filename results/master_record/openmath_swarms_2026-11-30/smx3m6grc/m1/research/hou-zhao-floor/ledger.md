1. OPEN [goal]: For every admissible symmetric Hou–Zhao system, prove or refute ab >= 8/9 across all m, L, mixtures and real covering-feasible boundaries — problem.md
2. PROVED: Strong duality gives D=N-S*=min over nonnegative multipliers of the weighted squared residual and ab=P(m-2D) for fixed kernels; independently derived — notes.md#4
3. PROVED: For every symmetric mixture, the feasible one-impulse multiplier proves D<=Bbar-(1-P)^2/(4P) and ab>=P(m-2Bbar)+(1-P)^2/2 — notes.md#5
4. CHECK #2 [compute]: PASS: independent scipy primal SLSQP and weighted NNLS dual agree within 2e-6 at m=2..6; exact m=6 one-impulse arithmetic also recomputed — work/verify_dual.py
5. CHECK #3 [compute]: PASS: m=6 box values P=7/36, Bbar=13/8 and D bound=797/1008 recomputed; validity is confirmed but the bound is insufficient for the floor — work/verify_dual.py
6. TRIED #1: One-impulse and alternating-tail dual certificates: exact m=6 box recomputation leaves D above the required H, so these restricted multipliers cannot prove the goal — notes.md#6
- checkpoint after #6: progress
