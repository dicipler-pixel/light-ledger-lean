#!/usr/bin/env python3
"""Independent checks of the shipped C1 computation (no large eigensolves)."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';os.environ['MKL_NUM_THREADS']='1'
import json
from fractions import Fraction
from pathlib import Path
import numpy as np
from c1_coefficient import first_row,hermitian_spectrum

# 1. Full versus reflection-split Hermitian eigensolves.
for L in (12,40,200,400):
    r=first_row(L);a=hermitian_spectrum(r,False);b=hermitian_spectrum(r,True)
    err=float(np.max(np.abs(a-b)))
    assert err<2e-13, (L,err)
    print(f'L={L}: full/split max eigenvalue difference={err:.3e}')

# 2. Exact rapidity/window identity on every cached spectrum.
for p in sorted(Path('run_slope/spectra').glob('L_*.npy')):
    nu=np.load(p);L=int(p.stem[2:])
    for lam in (1.,5.,15.,25.):
        e=1/(1+np.exp(lam));one=(nu>=e)&(nu<=1-e)
        two=np.zeros(len(nu),dtype=bool);physical=(nu>0)&(nu<1)
        two[physical]=np.abs(np.log((1-nu[physical])/nu[physical]))<=lam
        assert np.array_equal(one,two),(L,lam,np.count_nonzero(one!=two))
print('window equivalence eps<=nu<=1-eps iff |log((1-nu)/nu)|<=Lambda: all cached spectra PASS')

# 3. Closed-form slope denominator and check against stored canonical slopes.
m=641
D=Fraction(m*(m*m-1),12*32*32)
assert D==Fraction(342935,16)
print('mean(Lambda)=15; sum((Lambda-15)^2)=',D,'=',float(D))
rows=[]
for p in sorted(Path('run_slope/spectra').glob('L_*.npy'),key=lambda p:int(p.stem[2:])):
    L=int(p.stem[2:]);nu=np.load(p);grid=5+np.arange(641)/32
    N=np.array([np.count_nonzero((nu>=1/(1+np.exp(x)))&(nu<=1-1/(1+np.exp(x)))) for x in grid])
    slope=float(np.sum((grid-15)*N)/float(D));rows.append(dict(L=L,Ahat=slope/np.log(L)))
import csv
with open('run_safe/c1_dense_table.csv') as f:
    saved=[r for r in csv.DictReader(f) if r['window']=='canonical_5_25']
assert len(rows)==len(saved)
for a,b in zip(rows,saved):
    assert a['L']==int(b['L']);err=abs(a['Ahat']-float(b['Ahat']));assert err<2e-15,(a,b,err)
print('closed-form slope independently matches all canonical table rows')

# 4. Independent polyfit and covariance for canonical requested extrapolation.
sel=[r for r in rows if r['L']>=800];x=1/np.log([r['L'] for r in sel]);y=np.array([r['Ahat'] for r in sel])
beta,cov=np.polyfit(x,y,2,cov=True)
fit=json.load(open('run_safe/c1_dense_fits.json'))['fits']['canonical_5_25']
assert abs(beta[-1]-fit['A_inf'])<1e-12,(beta[-1],fit['A_inf'])
se=float(np.sqrt(cov[-1,-1]));assert abs(se-fit['fit_standard_error'])<1e-12,(se,fit['fit_standard_error'])
print(f'independent polyfit: A_inf={beta[-1]:.15f}; fitSE={se:.15f}')

quoted=0.202692;target=2/np.pi**2;center=fit['A_inf']
print(f'target 2/pi^2={target:.15f}')
print(f'quoted-target={quoted-target:.15e}; relative={(quoted/target-1)*100:.9f}%')
print(f'center-quoted={center-quoted:.15e}; center relative to quoted={(center/quoted-1)*100:.9f}%')
print(f'quoted discrepancy in fit standard errors={(center-quoted)/fit["fit_standard_error"]:.9f}')
print('all validation checks PASS')
