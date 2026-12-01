# SCRIPT: BOOKS_CHECK
# Re-derivation check of the two books on the weighted next-mark shift H e_i = g_i e_{i+1} (cyclic, k marks):
# E_minus = (1/8)||[H,H*]||_F^2, E_plus = (1/8)||H^2 - H*^2||_F^2, claim E_minus + E_plus = (1/4) sum g^4 exactly (k >= 3).
# Built from the matrices themselves (not from the closed forms), on random gap vectors, k = 2..7.
import numpy as np
rng=np.random.default_rng(0)
for k in range(2,8):
    worst=0
    for _ in range(200):
        g=rng.integers(1,50,k).astype(float); H=np.zeros((k,k))
        for i in range(k): H[(i+1)%k,i]+=g[i]
        Em=np.linalg.norm(H@H.T-H.T@H)**2/8; Ep=np.linalg.norm(H@H-H.T@H.T)**2/8
        worst=max(worst,abs(Em+Ep-(g**4).sum()/4)/((g**4).sum()/4))
    print("k=%d  max relative error of E_minus+E_plus = (1/4) sum g^4 : %.2e"%(k,worst))
