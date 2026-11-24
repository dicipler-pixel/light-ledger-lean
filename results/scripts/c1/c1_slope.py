#!/usr/bin/env python3
"""Slope-based C1 estimator; recomputes and caches every block spectrum.

Uses c1_coefficient.py's exact critical Dirac/XX Toeplitz block and exact
reflection-split eigensolver.  At each even L, N_L(Lambda) counts the closed
occupation window eps<=nu<=1-eps with eps=1/(1+exp(Lambda)), equivalently
|log((1-nu)/nu)|<=Lambda.  Six Lambda values are those in the archived
ISING-CENSUS-01 script: 5,10,15,20,25,30.  For each L, unweighted OLS gives
    N_L(Lambda) = s_L*Lambda + b_L,
    Ahat_L = s_L/log(L).
This estimates the bilogarithmic coefficient without the fixed-epsilon
constant-offset bias B/Lambda of N/(log(L)*Lambda).

Fits Ahat_L=A_inf+c1/log(L)+c2/log(L)^2 and reports both the OLS standard
error and the displacement after dropping the largest L.  Raw spectra are
saved under the output directory so any later threshold audit is reproducible
without repeating the eigensolves.
"""
from __future__ import annotations
import argparse, csv, json, os, time
for _v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
from pathlib import Path
import numpy as np
from c1_coefficient import first_row, hermitian_spectrum, binary_entropy

LAMBDAS = np.array([5.,10.,15.,20.,25.,30.])


def fit_cc(rows, degree=2):
    """Unweighted fit, with intercept standard error and full covariance."""
    L = np.array([r['L'] for r in rows], float)
    y = np.array([r['Ahat'] for r in rows], float)
    x = 1/np.log(L)
    X = np.column_stack([x**j for j in range(degree+1)])
    beta, *_ = np.linalg.lstsq(X,y,rcond=None)
    residual = y-X@beta; dof = len(y)-X.shape[1]
    ssr = float(residual@residual)
    se = float(np.sqrt(ssr/dof*np.linalg.inv(X.T@X)[0,0])) if dof>0 else None
    return dict(n_points=len(y),L_min=int(L.min()),L_max=int(L.max()),
                A_inf=float(beta[0]),coefficients=[float(z) for z in beta],
                fit_standard_error=se,residual_rmse=float(np.sqrt(ssr/len(y))),
                max_abs_residual=float(np.max(np.abs(residual))))


def entropy_fit(rows):
    """Independent calibration: S=a log L+b/log L+s0; expected a=1/3."""
    L=np.array([r['L'] for r in rows],float); S=np.array([r['entropy'] for r in rows])
    x=np.log(L);X=np.column_stack((x,1/x,np.ones(len(L))))
    beta,*_=np.linalg.lstsq(X,S,rcond=None)
    return dict(slope_a=float(beta[0]),inverse_log_coefficient=float(beta[1]),
                constant=float(beta[2]),central_charge_3a=float(3*beta[0]),
                interval_A_6a_over_pi2=float(6*beta[0]/np.pi**2))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--sizes',default='200,400,800,1200,1600,2400,3200,4800,6400,8000,10000,12000,16000')
    ap.add_argument('--fit-min',type=int,default=800)
    ap.add_argument('--outdir',default=str(Path(__file__).resolve().parent/'run_slope'))
    ap.add_argument('--quick-check',action='store_true')
    args=ap.parse_args();sizes=[int(s) for s in args.sizes.split(',')]
    outdir=Path(args.outdir);(outdir/'spectra').mkdir(parents=True,exist_ok=True)
    if args.quick_check:
        r=first_row(12);err=np.max(np.abs(hermitian_spectrum(r,False)-hermitian_spectrum(r,True)))
        assert err<2e-14,err;print(f'reflection_split_check={err:.3e}')
    rows=[];start=time.perf_counter()
    for L in sizes:
        t=time.perf_counter()
        cache = outdir/'spectra'/f'L_{L}.npy'
        if cache.exists():
            nu = np.load(cache)
            seconds = 0.0
        else:
            nu=hermitian_spectrum(first_row(L),True)
            np.save(cache,nu)
            seconds = time.perf_counter()-t
        N=np.array([int(np.count_nonzero((nu>=1/(1+np.exp(lam))) & (nu<=1-1/(1+np.exp(lam))))) for lam in LAMBDAS])
        X=np.column_stack((LAMBDAS,np.ones(len(LAMBDAS))))
        (slope,intercept),*_=np.linalg.lstsq(X,N,rcond=None)
        row=dict(L=L,entropy=binary_entropy(nu),seconds=seconds,
                 N=N.tolist(),slope_dN_dLambda=float(slope),intercept=float(intercept),
                 Ahat=float(slope/np.log(L)),seconds_since_start=time.perf_counter()-start)
        rows.append(row)
        print(f"L={L:6d} N={N.tolist()} slope={slope:.12f} Ahat={row['Ahat']:.12f} seconds={row['seconds']:.3f}",flush=True)
        del nu
    (outdir/'c1_slope_table.json').write_text(json.dumps(rows,indent=2)+'\n')
    with (outdir/'c1_slope_table.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['L','entropy','slope_dN_dLambda','intercept','Ahat','seconds',*[f'N_Lambda_{int(x)}' for x in LAMBDAS]])
        for r in rows:w.writerow([r['L'],r['entropy'],r['slope_dN_dLambda'],r['intercept'],r['Ahat'],r['seconds'],*r['N']])
    selected=[r for r in rows if r['L']>=args.fit_min]
    full=fit_cc(selected);drop=fit_cc(selected[:-1]);full['drop_largest']=drop
    full['drop_largest_shift']=abs(full['A_inf']-drop['A_inf'])
    windows={str(mn):fit_cc([r for r in rows if r['L']>=mn]) for mn in (400,800,1200,1600,2400,3200,4800,6400) if sum(r['L']>=mn for r in rows)>=4}
    ent={str(mn):entropy_fit([r for r in rows if r['L']>=mn]) for mn in (200,800,1600,3200)}
    result=dict(model='infinite half-filled XX/Dirac chain, contiguous interval, exact closed endpoint window',
                Lambda_grid=LAMBDAS.tolist(),Ny_intercepts='slope and intercept are fitted separately at each L',
                estimator='Ahat=(dN/dLambda)/log(L), with unweighted six-point OLS N=slope*Lambda+intercept',
                fit='Ahat=A_inf+c1/log(L)+c2/log(L)^2; unweighted OLS',fit_min=args.fit_min,
                full_fit=full,window_fits=windows,entropy_crosscheck=ent,
                caution='OLS and leave-largest-out quantities are deterministic fit diagnostics, not sampling CIs or a proof of the asymptote.',
                wall_seconds=time.perf_counter()-start,target_2_over_pi2=float(2/np.pi**2),quoted=0.202692)
    (outdir/'c1_slope_fits.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(full,indent=2));print('2/pi^2=',2/np.pi**2,'quoted diff full=',full['A_inf']-0.202692)
    print('entropy tail=',ent[str(max(map(int,ent.keys())))])
    print('total seconds',result['wall_seconds'])
if __name__=='__main__':main()
