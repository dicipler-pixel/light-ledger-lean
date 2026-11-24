#!/usr/bin/env python3
"""C1: interval census of the critical half-filled complex-fermion chain.

Infinite chain, filled momenta |k|<pi/2.  For an interval of L sites the
one-body correlation matrix is the real symmetric Toeplitz matrix
    C[j,k] = r[abs(j-k)], r[0]=1/2,
    r[d] = sin(pi*d/2)/(pi*d), d>0.
This is the restriction of the half-filled XX/Dirac ground-state projector.

The exact finite-block estimator used here is
    N_L(eps) = #{nu in spec(C_L) : eps <= nu <= 1-eps},
    Lambda(eps) = log((1-eps)/eps),
    A_L(eps) = N_L(eps)/(log(L)*Lambda(eps)).
We also print N/(log(L)*log(1/eps)); the two differ at finite eps.
An interval has two spatial ends already contained in spec(C_L); no extra
factor of two is applied.  The limit A_inf is the total interval coefficient.

For even L=2m, C commutes with site reversal.  Its eigenvalues are the union
of those of Q± = A ± D, where A[j,k]=r[abs(j-k)] and
D[j,k]=r[L-1-j-k] (0<=j,k<m).  Two m-by-m Hermitian solves replace one
L-by-L solve.  quick_check verifies this against a full solve.

The requested fit is A_L=A_inf+c1/log(L)+c2/log(L)^2 by unweighted OLS.
The reported fit standard error is descriptive (the data are deterministic
and have finite-ladder systematics), not a sampling-confidence guarantee.
"""
from __future__ import annotations
import argparse, csv, json, os, time
# Respect the shared four-core VM.  Must precede numpy/scipy imports.
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh, toeplitz, hankel


def first_row(L: int) -> np.ndarray:
    """Exact (in floating point evaluation of the formula) Toeplitz symbol."""
    r = np.zeros(L, dtype=np.float64)
    r[0] = 0.5
    odd = np.arange(1, L, 2, dtype=np.int64)
    r[odd] = np.sin(0.5*np.pi*odd)/(np.pi*odd)
    return r


def hermitian_spectrum(r: np.ndarray, split: bool = True) -> np.ndarray:
    """All eigenvalues, using the exact reflection split for even L."""
    L = len(r)
    if not split or L % 2:
        return eigvalsh(toeplitz(r), lower=True, overwrite_a=True,
                        check_finite=False, driver="ev")
    m = L//2
    # B = C[:m,m:], so B J has entries r[L-1-j-k].
    # scipy.linalg.hankel(c, tail)[j,k] is c[j+k] if j+k<m,
    # else tail[j+k-m+1], exactly the desired Hankel matrix D=B J.
    c = r[L-1:L-m-1:-1].copy()       # r[L-1],...,r[m]
    tail = r[m:0:-1].copy()          # r[m],r[m-1],...,r[1]
    D = hankel(c, tail)
    out = []
    for sign in (1.0, -1.0):
        Q = toeplitz(r[:m])
        if sign == 1.0:
            Q += D
        else:
            Q -= D
        out.append(eigvalsh(Q, lower=True, overwrite_a=True,
                            check_finite=False, driver="ev"))
    return np.sort(np.concatenate(out))


def binary_entropy(nu: np.ndarray) -> float:
    # Do not clip a census eigenvalue; clipping is only for the separate
    # entropy cross-check at roundoff-distance from 0 or 1.
    p = np.clip(nu, 1e-300, 1.0-1e-16)
    return float(np.sum(-p*np.log(p) - (1.0-p)*np.log1p(-p)))


def fit_quadratic(rows: list[dict], eps: float, cutoff: str) -> dict:
    sel = [r for r in rows if r[f"eps_{cutoff}"] == eps]
    L = np.array([r["L"] for r in sel], dtype=float)
    y = np.array([r[f"A_exact_{cutoff}"] for r in sel], dtype=float)
    x = 1.0/np.log(L)
    X = np.column_stack((np.ones(len(L)), x, x*x))
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    resid = y-X@beta
    dof = len(L)-3
    ssr = float(resid@resid)
    if dof > 0:
        s2 = ssr/dof
        cov = s2*np.linalg.inv(X.T@X)
        se = float(np.sqrt(max(0.0, cov[0, 0])))
    else:
        se = float("nan")
    return {"cutoff": cutoff, "epsilon": eps, "n_points": len(L),
            "L_min": int(L.min()), "L_max": int(L.max()),
            "A_inf": float(beta[0]), "c1": float(beta[1]),
            "c2": float(beta[2]), "fit_standard_error": se,
            "residual_rmse": float(np.sqrt(ssr/len(L))),
            "max_abs_residual": float(np.max(np.abs(resid)))}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sizes", default="200,400,800,1200,1600,2400,3200,4800,6400,8000,10000,12000,16000")
    ap.add_argument("--eps", default="0.01,0.001,0.0001,1e-5,1e-6,1e-8")
    ap.add_argument("--fit-min", type=int, default=800)
    ap.add_argument("--primary-eps", type=float, default=0.001)
    ap.add_argument("--quick-check", action="store_true")
    ap.add_argument("--no-split", action="store_true")
    ap.add_argument("--outdir", default=str(Path(__file__).resolve().parent))
    args = ap.parse_args()
    sizes = [int(s) for s in args.sizes.split(",")]
    epss = [float(s) for s in args.eps.split(",")]
    outdir = Path(args.outdir); outdir.mkdir(parents=True, exist_ok=True)
    split = not args.no_split

    if args.quick_check:
        r = first_row(12)
        full = hermitian_spectrum(r, split=False)
        blocks = hermitian_spectrum(r, split=True)
        err = float(np.max(np.abs(full-blocks)))
        assert err < 2e-14, err
        print(f"reflection_split_vs_full_max_abs_error={err:.3e}")

    rows = []
    total_start = time.perf_counter()
    for L in sizes:
        t0 = time.perf_counter()
        nu = hermitian_spectrum(first_row(L), split=split)
        row = {"L": L, "entropy": binary_entropy(nu),
               "seconds": time.perf_counter()-t0}
        for eps in epss:
            key = f"{eps:.12g}"
            N = int(np.count_nonzero((nu >= eps) & (nu <= 1.0-eps)))
            Lam = np.log((1.0-eps)/eps)
            row[f"N_{key}"] = N
            row[f"A_exact_{key}"] = N/(np.log(L)*Lam)
            row[f"A_loginv_{key}"] = N/(np.log(L)*np.log(1.0/eps))
            row[f"eps_{key}"] = eps
        rows.append(row)
        print("L=%6d N(eps=1e-3)=%4s entropy=%.12f seconds=%.3f" %
              (L, row.get("N_0.001", "-"), row["entropy"], row["seconds"]), flush=True)
        del nu

    table_csv = outdir/"c1_table.csv"
    fields = ["L"] + [k for k in rows[0] if k != "L"]
    with table_csv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

    fitrows = [r for r in rows if r["L"] >= args.fit_min]
    fits = []
    for eps in epss:
        key = f"{eps:.12g}"
        full = fit_quadratic(fitrows, eps, key)
        drop = fit_quadratic(fitrows[:-1], eps, key)
        full["drop_largest"] = drop
        full["drop_largest_shift"] = abs(full["A_inf"]-drop["A_inf"])
        full["A_loginv_inf_instead_of_exact_Lambda"] = None
        # Repeat with the historical, approximate log(1/eps) normalisation.
        yy = [dict(r) for r in fitrows]
        for r in yy:
            r[f"A_exact_{key}"] = r[f"A_loginv_{key}"]
        full["A_loginv_inf_instead_of_exact_Lambda"] = fit_quadratic(yy, eps, key)["A_inf"]
        fits.append(full)

    payload = {
        "model": "infinite half-filled XX/Dirac chain; contiguous L-site interval; C[j,k]=sin(pi(j-k)/2)/(pi(j-k)), C[j,j]=1/2",
        "estimator": "N=#{eps<=nu<=1-eps}; A_exact=N/(log(L)*log((1-eps)/eps)); A_loginv=N/(log(L)*log(1/eps)); no extra factor of two",
        "sizes": sizes, "epsilons": epss, "fit_min": args.fit_min,
        "primary_epsilon": args.primary_eps,
        "fit": "A_L=A_inf+c1/log(L)+c2/log(L)^2, unweighted OLS",
        "fits": fits,
        "wall_seconds": time.perf_counter()-total_start,
        "threads": 1, "reflection_split": split,
        "caution": "OLS standard errors and drop-largest shifts are deterministic fit diagnostics, not rigorous asymptotic confidence bounds."
    }
    (outdir/"c1_fits.json").write_text(json.dumps(payload, indent=2)+"\n")
    (outdir/"c1_table.json").write_text(json.dumps(rows, indent=2)+"\n")

    print("\nFITS (full range / dropping largest)")
    for f in fits:
        mark = " PRIMARY" if f["epsilon"] == args.primary_eps else ""
        print(f"eps={f['epsilon']:.1e}{mark}: A_inf={f['A_inf']:.12f} "
              f"fitSE={f['fit_standard_error']:.3e} "
              f"drop={f['drop_largest']['A_inf']:.12f} "
              f"shift={f['drop_largest_shift']:.3e} "
              f"c1={f['c1']:.6f} c2={f['c2']:.6f}")
    print(f"2/pi^2={2/np.pi**2:.12f}; quoted=0.202692; "
          f"quoted-minus-2/pi^2={0.202692-2/np.pi**2:.12e}")
    print(f"wrote {table_csv} and {outdir/'c1_fits.json'}; total seconds={payload['wall_seconds']:.3f}")

if __name__ == "__main__":
    main()
