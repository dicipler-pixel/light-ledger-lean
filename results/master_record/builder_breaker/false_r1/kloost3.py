# SCRIPT: KLOOST3_THIRD_ORDER_SUM
# Third-order eye for prime v = q^2+q+1.
# (1) Exact identity check: the dilate-and-translate average of the third factorial moment of the
#     window count, E[(N_L)_3], equals (1/((v-1)v)) * sum_rho T(rho) R_L(rho), where
#     T(rho) = #{distinct d1,d2,d3 in D : d3-d1 = rho (d2-d1)} and
#     R_L(rho) = sum over (x,y) with y = rho x of w_L(x,y) = #{i in [0,L): i, i+x, i+y in [0,L)}.
#     Checked against a direct sweep over all (u,a).
# (2) The Kloosterman-fraction sum S(h) = sum over rho of T(rho) e(h rho / v) for every h != 0,
#     read against the Gauss bound k^2 sqrt(q) and against the target size q^2.
# (3) sum_h |R_L^(h)| / (L^2 v) for t = L k / v in {1,2,4}.
import numpy as np, subprocess, sys, json, math
def singer(q, p, m):
    out = subprocess.run(['./singer_bubble_eye_d', str(q), str(p), str(m), '3', '0', 'dump'], capture_output=True, text=True).stdout
    return [int(z) for z in out.split()]
PP = {2:(2,1),3:(3,1),5:(5,1),8:(2,3),17:(17,1),27:(3,3),41:(41,1),59:(59,1),71:(71,1),89:(89,1),101:(101,1),131:(131,1)}
res = []
for q in [int(a) for a in sys.argv[1:]]:
    p, m = PP[q]; D = singer(q, p, m); v = q*q+q+1; k = q+1
    Dset = np.zeros(v, bool); Dset[D] = True
    inv = np.array([0]+[pow(i, v-2, v) for i in range(1, v)], dtype=np.int64)
    # T(rho)
    T = np.zeros(v, np.int64)
    Da = np.array(D, dtype=np.int64)
    for d1 in D:
        e = (Da - d1) % v; e = e[e != 0]
        rho = (e[None, :] * inv[e][:, None]) % v   # rho = e3 / e2, rows e2, cols e3
        mask = ~np.eye(len(e), dtype=bool)
        np.add.at(T, rho[mask], 1)
    assert T.sum() == k*(k-1)*(k-2)
    # S(h) = sum_rho T(rho) e(h rho / v) -> FFT
    Sh = np.fft.fft(T)  # sum_rho T(rho) exp(-2 pi i h rho / v): same moduli as e(+h rho/v)
    Sabs = np.abs(Sh[1:])
    row = dict(q=q, v=v, k=k, maxS=float(Sabs.max()), rmsS=float(np.sqrt((Sabs**2).mean())),
               gauss_bound=k*k*math.sqrt(q), maxS_over_q2=float(Sabs.max()/q**2),
               maxS_over_gauss=float(Sabs.max()/(k*k*math.sqrt(q))), rms_over_q15=float(np.sqrt((Sabs**2).mean())/q**1.5))
    # R_L and identity check
    for t in [1, 2, 4]:
        L = int(round(t*v/k))
        xs = np.arange(-(L-1), L)
        X, Y = np.meshgrid(xs, xs, indexing='ij')
        w = L - (np.maximum(np.maximum(0, X), Y) - np.minimum(np.minimum(0, X), Y))
        w = np.clip(w, 0, None)
        ok = (X != 0) & (Y != 0) & (X != Y) & (w > 0)
        rho = (Y[ok] % v) * inv[X[ok] % v] % v
        R = np.bincount(rho, weights=w[ok], minlength=v)
        E3 = float((T*R).sum()) / ((v-1)*v)
        hyp = L*(L-1)*(L-2)*k*(k-1)*(k-2)/(v*(v-1)*(v-2))
        Rh = np.abs(np.fft.fft(R))
        row['t%d' % t] = dict(L=L, E3=E3, hypergeometric=hyp, ratio=(E3/hyp if hyp else None),
                              sumRhat_over_L2v=float(Rh[1:].sum()/(L*L*v)))
        if q <= 17 and t <= 2:   # direct sweep over all (u, a) for the identity check
            tot = 0
            for u in range(1, v):
                img = np.zeros(v, np.int64); img[(u*Da) % v] = 1
                c = np.convolve(np.concatenate([img, img[:L-1]]), np.ones(L, np.int64), 'valid')[:v]
                tot += int((c*(c-1)*(c-2)).sum())
            row['t%d' % t]['direct_E3'] = tot/((v-1)*v)
    res.append(row); print(json.dumps(row)); sys.stdout.flush()
