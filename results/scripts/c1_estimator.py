#!/usr/bin/env python3
"""Post-process cached C1 spectra with dense, exact-window census slopes.

Canonical convention: use the archived Offset paper's lower rapidity cutoff
Lambda=5, but cap Lambda at 25 so that the deepest occupation threshold is
safe at the largest computed L.  Sample at spacing 1/32.  At every Lambda use
eps=1/(1+exp(Lambda)) and count eps<=nu<=1-eps, equivalently
|log((1-nu)/nu)|<=Lambda, with both endpoint inequalities inclusive.  Fit
N=s*Lambda+b separately for each L and set Ahat=s/log(L).  The c1/log(L) and
c2/log(L)^2 fit is then applied to Ahat, as in c1_slope.py.

Five additional fixed windows are reported as window/finite-range controls;
they are not used to select the canonical answer.  A first pass to Lambda=30
was rejected for the final extrapolation: at L=24000 its epsilon=9.36e-14 is
smaller than the 1.74e-13 spectral pair-symmetry defect.  At Lambda=25,
epsilon=1.39e-11, approximately 80 times that defect.  The diagnostic is
a floating-point safeguard, not proof of a rigorous backward-error bound.
"""
from __future__ import annotations
import argparse,csv,json
from pathlib import Path
import numpy as np
from c1_slope import fit_cc, entropy_fit

WINDOWS = {
    'canonical_5_25':(5.0,25.0),
    'wide_1_25':(1.0,25.0),
    'middle_2_25':(2.0,25.0),
    'canonical_end_5_24':(5.0,24.0),
    'wide_end_1_24':(1.0,24.0),
    'middle_end_2_24':(2.0,24.0),
}
STEP = 1/32

def slope_for(nu,L,lo,hi):
    grid=np.arange(lo,hi+STEP/2,STEP)
    eps=1/(1+np.exp(grid))
    counts=np.empty(len(grid),dtype=np.int64)
    for i,e in enumerate(eps):
        counts[i]=np.count_nonzero((nu>=e)&(nu<=1-e))
    X=np.column_stack((grid,np.ones(len(grid))))
    (s,b),*_=np.linalg.lstsq(X,counts,rcond=None)
    return dict(L=L,Ahat=float(s/np.log(L)),slope_dN_dLambda=float(s),
                intercept=float(b),N_Lambda_5=int(counts[np.argmin(abs(grid-5))]),
                N_Lambda_max=int(counts[-1]),grid_points=len(grid))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--spectra-dir',default='run_slope/spectra')
    ap.add_argument('--outdir',default='run_dense')
    ap.add_argument('--fit-min',type=int,default=800)
    args=ap.parse_args();spec=Path(args.spectra_dir);out=Path(args.outdir);out.mkdir(exist_ok=True)
    paths=sorted(spec.glob('L_*.npy'),key=lambda p:int(p.stem[2:]))
    assert paths
    data=[];numeric=[]
    for p in paths:
        L=int(p.stem[2:]);nu=np.load(p)
        sym=float(np.max(np.abs(nu+nu[::-1]-1)))
        trace=float(abs(np.sum(nu)-L/2))
        emin=float(1/(1+np.exp(25.0)))
        eps30=float(1/(1+np.exp(30.0)))
        numeric.append(dict(L=L,nu_min=float(nu[0]),nu_max=float(nu[-1]),
                            pair_symmetry_error=sym,trace_error=trace,
                            eps_at_Lambda_25=emin,epsilon25_over_pair_error=float(emin/sym) if sym else None,
                            eps_at_Lambda_30=eps30,epsilon30_over_pair_error=float(eps30/sym) if sym else None,
                            entropy=float(np.sum(-np.clip(nu,1e-300,1-1e-16)*np.log(np.clip(nu,1e-300,1-1e-16))-(1-np.clip(nu,1e-300,1-1e-16))*np.log1p(-np.clip(nu,1e-300,1-1e-16))))))
        data.append((L,nu))
    all_rows={}
    fits={}
    for name,(lo,hi) in WINDOWS.items():
        rows=[slope_for(nu,L,lo,hi) for L,nu in data]
        all_rows[name]=rows
        selected=[r for r in rows if r['L']>=args.fit_min]
        full=fit_cc(selected);drop=fit_cc(selected[:-1])
        full['drop_largest']=drop;full['drop_largest_shift']=abs(full['A_inf']-drop['A_inf'])
        fits[name]=full
    # The existing helper needs 'entropy', supplied by the numerical diagnostics.
    ent={str(mn):entropy_fit([r for r in numeric if r['L']>=mn]) for mn in (200,800,1600,3200)}
    payload=dict(canonical='canonical_5_25',step=STEP,fit_min=args.fit_min,
                 exact_window='eps=1/(1+exp(Lambda)); eps<=nu<=1-eps; N=slope*Lambda+intercept; Ahat=slope/log(L)',
                 source_note='Lower cutoff 5 is the archived ISING-CENSUS-01 convention; h=1/32 is the declared dense-grid control; upper cutoff 25 is the shared floating-point-safe cap. Other windows are sensitivity checks only.',
                 fits=fits,entropy_crosscheck=ent,numerical_diagnostics=numeric,
                 target_2_over_pi2=float(2/np.pi**2),quoted=0.202692,
                 caution='No sampling errors exist. Fit SE, drop-largest shifts and window variations are deterministic systematic diagnostics, not rigorous asymptotic bounds.')
    (out/'c1_dense_fits.json').write_text(json.dumps(payload,indent=2)+'\n')
    with (out/'c1_dense_table.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['window','L','Ahat','slope_dN_dLambda','intercept','N_Lambda_5','N_Lambda_max','grid_points'])
        for name,rows in all_rows.items():
            for r in rows:w.writerow([name,r['L'],r['Ahat'],r['slope_dN_dLambda'],r['intercept'],r['N_Lambda_5'],r['N_Lambda_max'],r['grid_points']])
    print('Largest successful L:',max(L for L,_ in data))
    for name,f in fits.items():
        print(f"{name}: A_inf={f['A_inf']:.12f} fitSE={f['fit_standard_error']:.6g} "
              f"drop={f['drop_largest']['A_inf']:.12f} shift={f['drop_largest_shift']:.6g} "
              f"quoted-minus-fit={0.202692-f['A_inf']:+.9f}")
        if name=='canonical_5_25':
            print('canonical Ahat by L:',[(r['L'],round(r['Ahat'],9)) for r in all_rows[name]])
    print('entropy checks:',ent)
    print('worst endpoint numerical diagnostics:',numeric[-1])
    print('wrote',out/'c1_dense_table.csv','and',out/'c1_dense_fits.json')
if __name__=='__main__':main()
