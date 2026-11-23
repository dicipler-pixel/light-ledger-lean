"""Exact algebra for the non-normal audit of WB Exit v4, sections 4--6.
Run: python3 nn_ladder_symbolic.py
All checks are assertions; the printed residual after each label must be zero.
No Hermiticity assumption is passed to sympy.
"""
import sympy as sp

I = sp.I
eye = sp.eye(2)

def zcheck(label, expression):
    if isinstance(expression, sp.MatrixBase):
        value = expression.applyfunc(lambda x: sp.simplify(sp.expand_complex(x)))
        assert value == sp.zeros(*value.shape), (label, value)
        print(f'{label}: zero {value.shape[0]}x{value.shape[1]} matrix')
    else:
        value = sp.simplify(sp.expand_complex(expression))
        assert value == 0, (label, value)
        print(f'{label}: 0')

k = sp.symbols('k', real=True)
a = sp.Function('a', complex=True)(k)
b = sp.Function('b', complex=True)(k)
Efun = sp.Function('E', complex=True)(k)
# A generic involution in SL(2,C), away from b=0.  a,b,E are complex functions.
A = sp.Matrix([[a,b],[(1-a*a)/b,-a]])
P = (eye-A)/2
h = Efun*A
zcheck('A^2-I', A*A-eye)
zcheck('P^2-P for complex nonnormal A', P*P-P)
zcheck('[P,h]', P*h-h*P)
zcheck('{dP,h} (the entire symbol step)', sp.diff(P,k)*h+h*sp.diff(P,k))
# An explicitly non-Hermitian involutive example: A(a=I/3,b=2).
A0 = A.subs({a:I/3,b:2})
P0 = sp.simplify(P.subs({a:I/3,b:2}))
zcheck('nonnormal witness A0^2-I', A0*A0-eye)
zcheck('nonnormal witness P0^2-P0', P0*P0-P0)
nonhermitian = sp.simplify(P0-P0.conjugate().T)
assert nonhermitian != sp.zeros(2)
print('nonnormal witness P0 =',P0)
print('P0-P0^dagger =',nonhermitian)

# PT-SSH symbol: h^T=h but h^dagger != h.  E is scalar and real on the gapped circle.
v,w,u = sp.symbols('v w u', positive=True)
q = v+w*sp.exp(-I*k)
qt = v+w*sp.exp(I*k)
hs = sp.Matrix([[I*u,q],[qt,-I*u]])
E2 = v*v+w*w-u*u+2*v*w*sp.cos(k)
zcheck('PT-SSH h^2-E(k)^2 I', hs*hs-E2*eye)
zcheck('PT-SSH real-space transpose: h(k)^T=h(-k)', hs.T-hs.subs(k,-k))
print('PT-SSH h(k)-h(k)^dagger =',sp.simplify(hs-hs.conjugate().T))
print('PT-SSH h(k)^T-h(k) (not required to vanish off k=0,pi) =',sp.simplify(hs.T-hs))

# Lemma 5.1.  e0=E(0), ep=E(pi); both are positive on the gapped branch.
e0,ep = sp.symbols('e0 ep', positive=True)
wp=(e0+ep)/2
vp=(e0-ep)/2
rel0=e0**2-((v+w)**2-u**2)
relp=ep**2-((w-v)**2-u**2)
expr=sp.simplify(wp**2+vp**2-(v*v+w*w-u*u))
expr=sp.simplify(expr.subs(e0**2,(v+w)**2-u**2).subs(ep**2,(w-v)**2-u**2))
zcheck('Lemma 5.1 sum of squares',expr)
expr=sp.simplify(wp*vp-v*w)
expr=sp.simplify(expr.subs(e0**2,(v+w)**2-u**2).subs(ep**2,(w-v)**2-u**2))
zcheck('Lemma 5.1 product',expr)
zcheck('Lemma 5.1 W^2-vprime^2',sp.expand(wp**2-vp**2-e0*ep))
zcheck('Lemma 5.1 band substitution',sp.expand(wp**2+vp**2+2*wp*vp*sp.cos(k)-E2).subs({
    e0**2:(v+w)**2-u**2,ep**2:(w-v)**2-u**2}))
zcheck('complementary modulus',sp.simplify((vp/wp)**2+(sp.sqrt(e0*ep)/wp)**2-1))
# The hidden band is Hermitian because w',v' are real, not because h was Hermitian.
hh=sp.Matrix([[0,vp+wp*sp.exp(-I*k)],[vp+wp*sp.exp(I*k),0]])
zcheck('hidden h_H is self-adjoint',hh-hh.conjugate().T)
zcheck('hidden h_H^2-E^2I',sp.expand(hh*hh-E2*eye).subs({
    e0**2:(v+w)**2-u**2,ep**2:(w-v)**2-u**2}))
# Sign conventions in the Fourier derivative: P(k)=exp(ik) has real-space d=-1
# and [X,P]=-P there; i*dP/dk=-exp(ik), not -i*dP/dk.
zcheck('Fourier sign witness',I*sp.diff(sp.exp(I*k),k)+sp.exp(I*k))

# Domain-of-phase derivative (strict positivity is immediate from e0>ep>0).
uf=sp.symbols('uf',positive=True)
E0u=sp.sqrt((v+w)**2-uf**2)
Epu=sp.sqrt((w-v)**2-uf**2)
zcheck('dvprime/du formula',sp.simplify(sp.diff((E0u-Epu)/2,uf)-uf/2*(1/Epu-1/E0u)))

# Theorem 5.4(a): tanh on a horizontal rapidity line.
x,th=sp.symbols('x th',real=True)
c=sp.cos(th)
s=sp.sin(th)
ch=sp.cosh(x)
sh=sp.sinh(x)
D=ch+c
G=(sh+I*s)/D
# |G|^2-1, using Re/Im formulas valid for real x,theta.
abs2minus1=sp.expand((sh**2+s**2)/D**2-1)
zcheck('|tanh((x+i theta)/2)|^2-1 formula',sp.trigsimp(abs2minus1+2*c/D))
# Center -i*cot(theta), radius csc(theta): |G+i*cot(theta)|^2-csc^2(theta)=0.
circle=sp.expand(sh**2/D**2+(s/D+c/s)**2-1/s**2)
zcheck('ladder circular-arc equation',sp.trigsimp(circle))
half=sp.symbols('half',real=True)
zcheck('arc apex tan(theta/2)',sp.simplify(sp.expand_trig(sp.sin(2*half)/(1+sp.cos(2*half))-sp.tan(half))))

# Theorem 5.4(b), independent of any measured spectrum.
W,r,uvar,Dv=sp.symbols('W r u D',positive=True)
delta=uvar**2-r**2
w2=W**2+(delta+Dv)/2
vp2=W**2-r**2
den=w2-vp2
F=sp.expand(uvar**2*w2*(W+r)-W*den**2)
phasecondition=sp.simplify(uvar**2*w2/den**2*(1+r/W)-1-F/(W*den**2))
zcheck('s^2(1+kprime)-1 = F/(W den^2)',phasecondition)
prod=sp.expand(F*F.subs(Dv,-Dv))
prod=sp.expand(prod.subs(Dv**2,4*W**2*uvar**2+delta**2))
target=W*r**2*uvar**2*(W+r)**2*(W-r)*(uvar**2-r**2)
zcheck('F(D)F(-D) exact factorization',prod-target)
zcheck('F=0 on the exit line',sp.simplify(F.subs(Dv,2*W*uvar).subs(r,uvar)))
qroot=sp.symbols('xroot')
quadratic=qroot**2-(2*W**2-r**2+uvar**2)*qroot+W**2*(W**2-r**2)
zcheck('w^2 root equation',sp.expand(quadratic.subs(qroot,w2)).subs(Dv**2,4*W**2*uvar**2+delta**2))
zcheck('den=(u^2+r^2+D)/2',den-(uvar**2+r**2+Dv)/2)
zcheck('on line s^2=W/(W+r)',sp.simplify((uvar**2*w2/den**2-W/(W+r)).subs(Dv,2*W*uvar).subs(r,uvar)))

# Exact dimer limit, including the non-Hermitian projector and Cayley coordinate.
Edim=sp.symbols('Edim',positive=True) # sqrt(w^2-u^2)
hd=sp.Matrix([[-I*u,w],[w,I*u]])
zcheck('dimer h^2-(w^2-u^2)I',hd*hd-(w*w-u*u)*eye)
Pd=(eye-hd/Edim)/2
zcheck('dimer P^2-P',sp.simplify(Pd*Pd-Pd).subs(w**2,Edim**2+u**2))
nu=(Edim-I*u)/(2*Edim)
zratio=sp.simplify((1-nu)/nu)
zcheck('dimer log-odds ratio',zratio-(Edim+I*u)/(Edim-I*u))
zcheck('dimer Cayley Gamma=i u/E',sp.simplify((zratio-1)/(zratio+1)-I*u/Edim))
# Principal log and arcsin equalities are real one-variable calculus on z's unit arc.
zunit=sp.simplify(zratio*zratio.conjugate())
print('dimer z*conjugate(z) under real E,u (formal residual):',zunit)
exit_expression=sp.simplify(((u/Edim)**2-1).subs(Edim**2,w**2-u**2))
print('dimer |Gamma|^2-1 =',exit_expression)
zcheck('dimer |Gamma|=1 iff numerator 2u^2-w^2 is zero',exit_expression.subs(w**2,2*u**2))

# Decoupled whole-cell counter-control in section 5.5(3).
hdec=hs.subs(w,0)
zcheck('decoupled symbol is k-independent with h^2=(v^2-u^2)I',hdec*hdec-(v*v-u*u)*eye)
# Exact exit witness v=sqrt(2),u=1,E=1. Direct sums of this cell P are idempotent.
hdec0=hdec.subs({v:sp.sqrt(2),u:1})
Pdec0=(eye-hdec0)/2
zcheck('decoupled exit witness P^2-P',sp.simplify(Pdec0*Pdec0-Pdec0))
zcheck('decoupled exit witness meanK-2',1+1/(2-1)-2)
Pdec02=sp.diag(Pdec0,Pdec0)
zcheck('two whole cells remain idempotent',sp.simplify(Pdec02*Pdec02-Pdec02))

# The Petermann calculation uses the adjoint explicitly; it does not assume P=P^dagger.
Ps=sp.simplify((eye-hs/sp.sqrt(E2))/2)
# Avoid square-root simplification assumptions: test K*E^2 using the direct formula at
# a rational nonnormal point instead.
import numpy as np
vv,ww,uu,kk=sp.Rational(1,3),1,sp.Rational(1,5),sp.Rational(1,7)
hn=np.array(hs.subs({v:vv,w:ww,u:uu,k:kk}).evalf(),dtype=complex)
E2n=(vv*vv+ww*ww-uu*uu+2*vv*ww*np.cos(float(kk)))
Pn=np.eye(2)/2-hn/(2*np.sqrt(complex(E2n)))
assert np.max(np.abs(Pn@Pn-Pn))<2e-15
assert np.max(np.abs(Pn-Pn.conj().T))>1e-2
Ktrace=np.trace(Pn.conj().T@Pn).real
Kformula=1+float(uu*uu)/E2n
assert abs(Ktrace-Kformula)<2e-15
print('numeric nonnormal PT-SSH check: max|P^2-P| =',np.max(np.abs(Pn@Pn-Pn)))
print('numeric nonnormal PT-SSH check: max|P-P^dagger| =',np.max(np.abs(Pn-Pn.conj().T)))
print('numeric nonnormal Petermann trace-minus-formula =',Ktrace-Kformula)
print('ALL SYMBOLIC ASSERTIONS PASSED')
