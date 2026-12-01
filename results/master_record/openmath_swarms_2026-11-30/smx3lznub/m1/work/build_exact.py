import pickle,json,math
from fractions import Fraction
p=pickle.load(open('work/random_full_R8_m64_21.pkl','rb'))['parts']
a0,b0,kernels,lam,ws,y=p
m=64;L=4;R=8;n=m*L;DL=10**12;DW=10**9
lint=[int(round(float(x)*DL)) for x in lam]
lint[-1]+=DL-sum(lint);assert sum(lint)==DL and min(lint)>0
halves=[]
for k in kernels:
 h=[int(round(float(x)*10**12)) for x in k[:m//2]]
 assert min(h)>0
 halves.append(h)
wints=[[int(round(float(x)*DW)) for x in w] for w in ws]
lams=[Fraction(x,DL) for x in lint]
ps=[]
for h in halves:
 den=2*sum(h)
 ps.append([Fraction(x,den) for x in h]+[Fraction(x,den) for x in h[::-1]])
bows=[[Fraction(x,DW) for x in row] for row in wints]
rhos=[];needed=Fraction(0);rawmin=Fraction(10)
for q in range(n+1):
 M=Fraction(0);rho=Fraction(0)
 for r in range(R):
  for i in range(m):
   j=q+i
   if j<n:
    M+=lams[r]*ps[r][i]*bows[r][j]
    rho+=lams[r]*ps[r][i]
   else:M+=lams[r]*ps[r][i]
 rawmin=min(rawmin,M-1);rhos.append(rho)
 if q<n and rho>0:needed=max(needed,(1-M)/rho)
eta=max(Fraction(0),needed)
print('raw min slack',float(rawmin),'eta',eta,float(eta),flush=True)
weights=[[x+eta for x in row] for row in bows]
slacks=[]
for q in range(n+1):
 M=Fraction(0)
 for r in range(R):
  for i in range(m):
   j=q+i;M+=lams[r]*ps[r][i]*(weights[r][j] if j<n else Fraction(1))
 slacks.append(M-1)
assert min(slacks)>=0 and slacks[-1]==0
with open('certificate_data.json','w') as f:json.dump({'m':m,'L':L,'R':R,'DL':DL,'DW':DW,'lambda_ints':lint,'half_ints':halves,'w_ints':wints,'eta_num':eta.numerator,'eta_den':eta.denominator},f,separators=(',',':'))
a=Fraction(m)*sum(lams[r]*sum(x*x for x in ps[r]) for r in range(R))
b=1+2*(sum(lams[r]*sum(x*x for x in weights[r]) for r in range(R))/m-L)
print('a',a,float(a));print('b',b,float(b));print('ab',a*b,float(a*b));print('target diff',Fraction(943,1000)**2-a*b,float(Fraction(943,1000)**2-a*b));print('min slack',min(slacks));assert b>0 and a*b<Fraction(943,1000)**2
