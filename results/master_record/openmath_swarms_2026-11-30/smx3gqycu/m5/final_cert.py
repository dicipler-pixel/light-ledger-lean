"""Certify the chosen rational admissible systems exactly and dump certificates."""
import json
from fractions import Fraction as F
import numpy as np
from qp import build as fbuild, solve_S_ref
from exact import certify, matvec_build, Kmat, solve_linear, w_from_z, covering_slack, primal_value, dual_value


def make(m, L, pairs, lam, verbose=True):
    R = len(pairs)
    ks = []
    for (a, b) in pairs:
        c = 1 - a - b
        if m == 4:
            ks.append([a / 2, (1 - a) / 2, (1 - a) / 2, a / 2])
        elif m == 5:
            ks.append([a / 2, b / 2, c, b / 2, a / 2])
        elif m == 6:
            ks.append([a / 2, b / 2, c / 2, c / 2, b / 2, a / 2])
    N = L * m
    Af, df = fbuild(m, [[float(x) for x in k] for k in ks], [float(l) for l in lam], L)
    S, z = solve_S_ref(Af, df, nstart=3)
    res = certify(m, ks, lam, L, z_float=z, verbose=verbose)
    return ks, lam, res


CASES = {
    'm4_L2': (4, 2, [(F(83, 500), F(0)), (F(53, 100), F(1, 500))], [F(27, 100), F(73, 100)]),
    'm5_L3': (5, 3, [(F(673, 2000), F(907, 2000)), (F(51, 400), F(127, 400))],
              [F(1497, 2000), F(503, 2000)]),
    'm5_L4': (5, 4, [(F(673, 2000), F(907, 2000)), (F(51, 400), F(127, 400))],
              [F(1497, 2000), F(503, 2000)]),
    'm6_L3': (6, 3, [(F(241, 2000), F(241, 2000)), (F(317, 1000), F(317, 1000))], [F(1, 5), F(4, 5)]),
    'm6_L4': (6, 4, [(F(241, 2000), F(241, 2000)), (F(317, 1000), F(317, 1000))], [F(1, 5), F(4, 5)]),
}

if __name__ == '__main__':
    out = {}
    for name, (m, L, pairs, lam) in CASES.items():
        print("==", name)
        ks, lam, res = make(m, L, pairs, lam)
        if res is None:
            print("   CERTIFY FAILED")
            continue
        out[name] = dict(
            m=m, L=L, R=len(ks),
            kernels=[[str(x) for x in k] for k in ks],
            lam=[str(l) for l in lam],
            S=str(res['S']), P=str(res['P']), a=str(res['a']), b=str(res['b']),
            ab=str(res['ab']), abf=float(res['ab']),
            w=[str(x) for x in res['w']], z=[str(x) for x in res['z']],
            min_slack=str(res['slack'][0]), min_slack_row=res['slack'][1],
            z_nonneg=all(v >= 0 for v in res['z']),
            dual_eq_primal=(primal_value(ks, lam, res['w'], L * m)
                            == dual_value(m, ks, lam, L, res['d'], res['z'], L * m)),
        )
    json.dump({k: {kk: (str(vv) if not isinstance(vv, (int, float, bool, list)) else vv)
                   for kk, vv in v.items()} for k, v in out.items()},
              open('certs.json', 'w'), indent=1)
    print("wrote certs.json with", list(out))
