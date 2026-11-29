#!/usr/bin/env python3
import json
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog


def falling(n,j):
    z=1
    for i in range(j): z*=n-i
    return z


def certify(rec,m):
    q,k=rec['q'],rec['k']
    lam=float(Fraction(rec['lambda']))
    F=list(map(lambda s:float(Fraction(s)),rec['factorial_moments']))
    R=np.array([F[j]/lam**j for j in range(1,m+1)])
    AA=[];bb=[]
    for n in range(1,k+1):
        row=np.array([falling(n,j)/lam**j for j in range(1,m+1)],dtype=float)
        scale=max(1.0,float(np.max(np.abs(row))))
        AA.append(row/scale);bb.append(-1.0/scale)
    sol=linprog(-R,A_ub=np.array(AA),b_ub=np.array(bb),bounds=[(None,None)]*m,method='highs')
    if not sol.success: return None,sol.message
    return 1+float(R@sol.x),sol.x

if __name__=='__main__':
    for fn in ['moments_16_31.json','moments_32_81.json']:
        for rec in json.load(open(fn))['rows']:
            if rec['q'] not in [16,19,31,32,64,67,81]:continue
            vals=[]
            for m in range(3,min(6,len(rec['factorial_moments'])-1)+1):
                val,_=certify(rec,m);vals.append(val)
            print(rec['q'],rec['t'],vals)
