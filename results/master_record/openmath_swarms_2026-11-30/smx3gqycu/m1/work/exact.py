import numpy as np
from fractions import Fraction as F
from scipy.optimize import nnls

def rows(p,m,L):
    # rational B: (N x N+1) with B[j,q]=p[j-q], j<N
    N=L*m
    B=[[F(0)]*(N+1) for _ in range(N)]
    for j in range(N):
        for i in range(m):
            q=j-i
            if 0<=q<=N: B[j][q]+=F(p[i])
    return B

def matmul_AtB(A,B):  # A: list of rows (N+1) weight w ; return Gram etc later
    pass

def D_exact(kernels,weights,m,L,verbose=False):
    # D = min_{y>=0} sum_r w_r |1 - B_r y|^2 ; weighted normal equations G y = h, G=sum w_r B_r^T B_r, h=sum w_r B_r^T 1
    N=L*m
    Bs=[rows(p,m,L) for p in kernels]
    G=[[F(0)]*(N+1) for _ in range(N+1)]; h=[F(0)]*(N+1)
    for (B,w) in zip(Bs,weights):
        w=F(w)
        for j in range(N):
            row=B[j]
            for a in range(N+1):
                if row[a]==0: continue
                h[a]+=w*row[a]
                for b in range(N+1):
                    if row[b]!=0: G[a][b]+=w*row[a]*row[b]
    # numeric support
    M=np.vstack([np.sqrt(float(w))*np.array([[float(x) for x in row] for row in B]) for B,w in zip(Bs,weights)])
    r=np.concatenate([np.sqrt(float(w))*np.ones(N) for w in weights])
    ynum,res=nnls(M,r)
    supp=[i for i in range(N+1) if ynum[i]>1e-11]
    # exact solve on support
    def solve_support(S):
        k=len(S)
        A=[[G[S[i]][S[j]] for j in range(k)] for i in range(k)]
        bb=[h[S[i]] for i in range(k)]
        # gaussian elimination over Fractions
        for c in range(k):
            piv=None
            for rr in range(c,k):
                if A[rr][c]!=0: piv=rr;break
            if piv is None: return None
            A[c],A[piv]=A[piv],A[c]; bb[c],bb[piv]=bb[piv],bb[c]
            pv=A[c][c]
            A[c]=[x/pv for x in A[c]]; bb[c]=bb[c]/pv
            for rr in range(k):
                if rr!=c and A[rr][c]!=0:
                    fac=A[rr][c]
                    A[rr]=[x-fac*y for x,y in zip(A[rr],A[c])]; bb[rr]=bb[rr]-fac*bb[c]
        return bb
    y=[F(0)]*(N+1)
    for i,val in zip(supp,solve_support(supp)): y[i]=val
    # KKT check
    grad=[sum(G[a][b]*y[b] for b in range(N+1))-h[a] for a in range(N+1)]
    ok=all(y[a]>=0 for a in range(N+1)) and all(grad[a]>=0 for a in range(N+1))
    D=F(0)
    ws=[]
    for (B,w) in zip(Bs,weights):
        w=F(w); z=[sum(B[j][q]*y[q] for q in range(N+1)) for j in range(N)]
        ws.append(z)
        D+=w*sum((1-z[j])**2 for j in range(N))
    # check primal: w^r = z^r ; covering rows sum_r w_r (A_r w^r)_q >= 1
    return D,ok,y,ws,G,h

def check_primal(kernels,weights,m,L,ws):
    # covering: for q in [0,N], sum_r lam_r sum_i p^r_i w^r_{q+i} >= 1, w^r_j=1 for j>=N
    N=L*m; bad=0; minval=None
    for q in range(N+1):
        s=F(0)
        for (p,w) in zip(kernels,weights):
            zz=F(0)
            for i in range(m):
                j=q+i
                if j<N: zz+=F(p[i])*ws[kernels.index(p)][j]
                else: zz+=F(p[i])
            s+=F(w)*zz
        if minval is None or s<minval: minval=s
        if s<1: bad+=1
    return bad,minval

def Fval(kernels,weights,m,L,verbose=False):
    D,ok,y,ws,G,h=D_exact(kernels,weights,m,L)
    P=sum(F(w)*sum(F(x)**2 for x in p) for p,w in zip(kernels,weights))
    bad,minval=check_primal(kernels,weights,m,L,ws)
    N=L*m
    S=N-D
    b=1+2*(S-N)/F(m)
    a=F(m)*P
    return dict(P=P,D=D,a=a,b=b,ab=P*(F(m)-2*D),kkt_ok=ok,covering_bad=bad,minrow=minval,S=S)
