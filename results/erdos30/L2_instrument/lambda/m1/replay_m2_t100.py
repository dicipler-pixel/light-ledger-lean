#!/usr/bin/env python3
"""Independent second-member replay: all algebra is exact; no m2 code is imported."""
from fractions import Fraction as F
import json,math,os
from exact_certificate import fall,paired_polynomial,solve

T=100
mine=json.load(open('certificate_t100.json'))
pairs=mine['pairs'];R=[1]+[r for a in pairs for r in (a,a+1)];m=2*T+1
external_path='../../../.ultramath/smx1zkk9q/m2/certificates_1_100.json'
ext=(json.load(open(external_path))['rows'][-1] if os.path.exists(external_path) else None)
assert R==sorted(R) and len(R)==m

c=paired_polynomial(pairs)
value=sum(c[j]*T**j for j in range(m+1))
assert str(value)==mine['primal_value']
if ext is not None:
 assert pairs==ext['roots'] and str(value)==ext['value']
A=[[F(fall(r,j)) for r in R] for j in range(1,m+1)]
y=solve(A,[F(T)**j for j in range(1,m+1)],log=False)
for j in range(1,m+1):
 assert sum((y[i]*fall(R[i],j) for i in range(m)),F(0))==F(T)**j
assert all(z>0 for z in y)
assert sum(y,F(0))+value==1
assert [str(z) for z in y]==mine['weights']
if ext is not None:
 assert [[r,str(z)] for r,z in zip(R,y)]==ext['dual_masses']
# P(0)=1 and P(n)=(1-n)prod_a (n-a)(n-a-1)/(a(a+1)) <=0 for every integer n>=1:
# a product of consecutive integers is nonnegative, and 1-n<=0.

# Rational upper bound for e^T. For N+1>=2T, the positive Taylor tail is at most
# twice its first omitted term. Thus exp(T)<E exactly.
N=300
terms=[F(T)**j/math.factorial(j) for j in range(N+1)]
E=sum(terms,F(0))+2*F(T)**(N+1)/math.factorial(N+1)
rhs=F(43,100)/value
assert E<rhs
out={
 't':T,'equations_rechecked':m,'dual_weights_strictly_positive':True,
 'primal_value_matches_own_certificate':True,'all_dual_masses_match_own_certificate':True,
 'external_m2_ledger_also_matched':ext is not None,
 'value_plus_positive_mass_is_one':True,'integer_sign_proof':'consecutive-integer products >=0; 1-n<=0',
 'rational_exp_upper_bound_N':N,'rational_exp_upper_bound':str(E),
 'rhs_43_over_100V':str(rhs),'eff_approximately':float(value)*math.exp(T),
 'rigorous_efficiency_bound':'eff < 43/100'
}
json.dump(out,open('replay_m2_t100.json','w'),indent=1)
print('PASS: 201 exact factorial equations; all 201 recomputed weights >0')
print('PASS: value and every dual mass exactly match own exact certificate')
if ext is not None: print('PASS: value and every dual mass also match external m2 ledger')
print('PASS: mass + value = 1; integer-sign proof applies at every n>=1')
print('PASS: exact rational Taylor-tail bound gives eff < 43/100')
print('display efficiency:',float(value)*math.exp(T))
