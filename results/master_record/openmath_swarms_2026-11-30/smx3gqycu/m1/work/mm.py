import numpy as np
from scipy.optimize import nnls

def mean_kernel_m4(mu):   # m=4
    return np.array([mu,0.5-mu,0.5-mu,mu])
def mean_kernel_m5(ms,mt):
    return np.array([ms,mt,1-2*ms-2*mt,mt,ms])
def mean_kernel_m6(ms,mt):
    return np.array([ms,mt,0.5-ms-mt,0.5-ms-mt,mt,ms])

def rows_for_kernel(p,m,L):
    # returns N x (N+1) matrix B with (B y)_j = sum_i p_i y_{j-i}, j<N, y index 0..N
    N=L*m
    B=np.zeros((N,N+1))
    for j in range(N):
        for i in range(m):
            q=j-i
            if 0<=q<=N:
                B[j,q]+=p[i]
    return B

def deriv_rows(m,L,which):
    # coefficient vectors B_j (s-direction) or C_j (t-direction): z^sig_j = A_j + s B_j + t C_j
    N=L*m
    B=np.zeros((N,N+1)); C=np.zeros((N,N+1)); A=np.zeros((N,N+1))
    for j in range(N):
        def add(M,i,c):
            q=j-i
            if 0<=q<=N: M[j,q]+=c
        if m==4:
            # p=(s,1/2-s,1/2-s,s): z = s(y_j+y_{j-3}) + (1/2-s)(y_{j-1}+y_{j-2})
            add(A,1,0.5); add(A,2,0.5)
            add(B,0,1.0); add(B,3,1.0); add(B,1,-1.0); add(B,2,-1.0)
        elif m==5:
            # p=(s,t,u,t,s), u=1-2s-2t: z = y_{j-2} + s(y_j+y_{j-4}-2y_{j-2}) + t(y_{j-1}+y_{j-3}-2y_{j-2})
            add(A,2,1.0)
            add(B,0,1.0); add(B,4,1.0); add(B,2,-2.0)
            add(C,1,1.0); add(C,3,1.0); add(C,2,-2.0)
        elif m==6:
            # p=(s,t,u,u,t,s), u=1/2-s-t: z=(1/2)(y_{j-2}+y_{j-3}) + s(y_j+y_{j-5}-y_{j-2}-y_{j-3}) + t(y_{j-1}+y_{j-4}-y_{j-2}-y_{j-3})
            add(A,2,0.5); add(A,3,0.5)
            add(B,0,1.0); add(B,5,1.0); add(B,2,-1.0); add(B,3,-1.0)
            add(C,1,1.0); add(C,4,1.0); add(C,2,-1.0); add(C,3,-1.0)
    return A,B,C

def D_moment(m,L,ms,mt,cov):
    # cov = 2x2 [[css,cst],[cst,ctt]] ; D = min_{y>=0} |1-zA|^2 + sum_j [Bj,Cj] cov [Bj,Cj]'
    N=L*m
    A,B,C=deriv_rows(m,L,None)
    pbar={'4':None}
    if m==4: pb=mean_kernel_m4(ms)
    elif m==5: pb=mean_kernel_m5(ms,mt)
    else: pb=mean_kernel_m6(ms,mt)
    Bm=rows_for_kernel(pb,m,L)
    blocks=[Bm]; rhs=[np.ones(N)]
    cov=np.array(cov,dtype=float)
    ev=np.linalg.eigvalsh(cov)
    scale=max(1e-14,np.max(np.abs(cov)))
    if ev[-1] > 1e-13*max(1,scale):
        # factor cov = G'G via eigendecomposition (PSD)
        w,V=np.linalg.eigh(cov)
        w=np.clip(w,0,None)
        G=(V*np.sqrt(w)).T   # 2x2, G'G=cov
        for k in range(2):
            blocks.append(G[k,0]*B+G[k,1]*C); rhs.append(np.zeros(N))
    M=np.vstack(blocks); r=np.concatenate(rhs)
    y,res=nnls(M,r)
    return res**2, y

def P_of(m,ms,mt,cov):
    css,cst,ctt=cov[0][0],cov[0][1],cov[1][1]
    Es=ms; Et=mt; Es2=css+ms*ms; Est=cst+ms*mt; Et2=ctt+mt*mt
    if m==4: return 4*Es2-2*Es+0.5
    if m==5: return 6*Es2+6*Et2+8*Est-4*Es-4*Et+1
    if m==6: return 4*Es2+4*Et2+4*Est-2*Es-2*Et+0.5

if __name__=="__main__":
    # validation 1: guard rail m=4k, k=1,2 -> D=2k/9, ab=80/81
    for k in [1,2,3]:
        m=4*k; L=1
        p=np.concatenate([np.full(k,1/(6*k)),np.full(2*k,1/(3*k)),np.full(k,1/(6*k))])
        N=m; Bm=rows_for_kernel(p,m,L)
        y,res=nnls(Bm,np.ones(N)); D=res**2
        print("guardrail k=",k,"D=",D,"D/m=",D/m,"P=",sum(p*p),"ab=",sum(p*p)*(m-2*D),"8/9+? ",sum(p*p)*(m-2*D)-8/9)
