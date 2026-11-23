import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
import mpmath as mp


def block(v,w,u,Lc,N=6000):
    ks=2*np.pi*(np.arange(N)+0.5)/N
    E=np.sqrt(v*v+w*w-u*u+2*v*w*np.cos(ks)+0j)
    q=v+w*np.exp(-1j*ks)
    qt=v+w*np.exp(1j*ks)
    P=np.empty((N,2,2),complex)
    P[:,0,0]=0.5*(1-1j*u/E)
    P[:,1,1]=0.5*(1+1j*u/E)
    P[:,0,1]=-0.5*q/E
    P[:,1,0]=-0.5*qt/E
    d=np.arange(-(Lc-1),Lc)
    G=np.einsum('dk,kab->dab',np.exp(1j*np.outer(d,ks)),P)/N
    C=np.zeros((2*Lc,2*Lc),complex)
    for c in range(Lc):
        for cp in range(Lc):
            C[2*c:2*c+2,2*cp:2*cp+2]=G[c-cp+Lc-1]
    return C


def Tmat(v,w,u,L):
    T=np.zeros((2*L,2*L),complex)
    for c in range(L):
        a,b=2*c,2*c+1
        x=c+0.5
        T[a,a]=1j*u*x
        T[b,b]=-1j*u*x
        T[a,b]=T[b,a]=v*x
        if c<L-1:
            T[b,a+2]=T[a+2,b]=w*(c+1)
    return T


def predict(v,w,u):
    E0=np.sqrt((v+w)**2-u*u)
    Ep=np.sqrt((w-v)**2-u*u)
    wp=(E0+Ep)/2
    vp=(E0-Ep)/2
    k=vp/wp
    K=float(mp.ellipk(k*k))
    Kp=float(mp.ellipk(1-k*k))
    s=u*w/(w*w-vp*vp)
    th=np.pi*float(mp.ellipf(mp.asin(s),k*k))/K
    return 2*np.pi*Kp/K, th, E0*Ep


def measure(v,w,u,L=90,N=6000):
    C=block(v,w,u,L,N)
    T=Tmat(v,w,u,L)
    ev,R=np.linalg.eig(T)
    lv=[]
    for i in np.argsort(abs(ev))[:12]:
        r=R[:,i]/np.linalg.norm(R[:,i])
        if np.abs(r[-30:]).max()>1e-9:
            continue
        nu=r.conj()@C@r
        if abs(nu)<1e-14 or abs(1-nu)<1e-14:
            continue
        res=np.linalg.norm(C@r-nu*r)
        lv.append((ev[i].real,np.log((1-nu)/nu),res))
    lv.sort(key=lambda x:x[0])
    return lv,C,T


def probe(v,u,L=90,N=6000):
    D,th,p=predict(v,1.,u)
    lv,C,T=measure(v,1.,u,L,N)
    cand=[x for x in lv if abs(x[1].real)<1.5*D+1e-9]
    use=[x for x in cand if x[2]<1e-6]
    use_eps=sorted(use,key=lambda x:x[1].real)
    print(f'v={v} u={u} L={L} N={N}: Delta={D:.12g} theta={th:.12g}, count={len(use)}')
    print('  selected (T_eigenvalue.real, epsilon.real, epsilon.imag, residual):')
    for x in use_eps:
        print(f'    {x[0]: .9e} {x[1].real: .9e} {x[1].imag: .12f} {x[2]:.3e}')
    if len(use)==3:
        real=np.array([x[1].real for x in use_eps])
        imag=np.array([x[1].imag for x in use_eps])
        print(f'  central Re(eps)={real[1]:.9e}; affine intercept={(real[0]+real[2])/2:.9e}; max |Im(eps)-theta|={max(abs(imag-th)):.3e}')
        print(f'  spacings={np.diff(real)}, predicted={D}')
    if L<=20:
        comm=C@T-T@C
        print(f'  finite full commutator max={abs(comm).max():.3e}; interior excluding last two rows/cols={abs(comm[:-2,:-2]).max():.3e}')


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true')
    args=ap.parse_args()
    if args.quick:
        for v,u in [(0.3,0.2),(0.2,0.5),(0.5,0.3)]:
            probe(v,u,L=50,N=3000)
    else:
        for v,u in [(0.3,0.2),(0.2,0.5),(0.5,0.3)]:
            probe(v,u)


def seeded_audit(npoints=200):
    """Appendix B.1 protocol, with central real-offset diagnostics added."""
    rng=np.random.default_rng(15)
    pts=[]
    while len(pts)<npoints:
        v=rng.uniform(0.02,0.7)
        u=rng.uniform(0.02,0.9)
        if (1-v)**2-u*u<0.2**2:
            continue
        pts.append((v,u))
    worst={k:0. for k in ('res','phase','spacing','central_real','intercept')}
    counts={}
    pairs_used=pairs_skipped=dropped=agree=outside=0
    bad=[]
    for ip,(v,u) in enumerate(pts):
        D,th,p=predict(v,1.,u)
        lv,_,_=measure(v,1.,u,90,6000)
        j0=min(range(len(lv)),key=lambda i:abs(lv[i][1].real))
        cand=[x for x in lv if abs(x[1].real)<1.5*D+1e-9]
        use=[x for x in cand if x[2]<1e-6]
        dropped+=len(cand)-len(use)
        counts[len(use)]=counts.get(len(use),0)+1
        if len(use)!=3:
            bad.append((ip,v,u,'count',len(use)))
            continue
        use=sorted(use,key=lambda x:x[1].real)
        eps=np.array([x[1] for x in use])
        res=np.array([x[2] for x in use])
        worst['res']=max(worst['res'],*res)
        worst['phase']=max(worst['phase'],*abs(eps.imag-th))
        # These are the two tests missing from the printed diagnostics.
        worst['central_real']=max(worst['central_real'],abs(eps[1].real))
        worst['intercept']=max(worst['intercept'],abs((eps[0].real+eps[2].real)/2))
        for a,b in zip(sorted(eps.real),sorted(eps.real)[1:]):
            if D<40:
                worst['spacing']=max(worst['spacing'],abs((b-a)-D)/D)
                pairs_used+=1
            else:
                pairs_skipped+=1
        meas_in=np.cos(lv[j0][1].imag)>0
        pred_in=p>u*u
        agree+=(meas_in==pred_in)
        outside+=not pred_in
    print(f'seeded points={npoints}, outside={outside}, selected-count histogram={counts}, dropped={dropped}')
    print(f'pairs used={pairs_used}, skipped={pairs_skipped}, inside/outside agree={agree}/{npoints}')
    for k,val in worst.items():
        print(f'max {k} = {val:.12e}')
    print('bad =',bad)



def boundary_probe(v=.3,u=.2,L=8,N=12000):
    """Show that finite principal blocks have only the artificial far-boundary defect."""
    C=block(v,1.,u,L,N)
    T=Tmat(v,1.,u,L)
    D=C@T-T@C
    print(f'boundary probe v={v}, w=1, u={u}, L={L}, N={N}')
    print(f'max |C-C^dagger| = {np.max(abs(C-C.conj().T)):.12e}')
    print(f'max |C-C^T| = {np.max(abs(C-C.T)):.12e}')
    print(f'max |T-T^dagger| = {np.max(abs(T-T.conj().T)):.12e}')
    print(f'max |T-T^T| = {np.max(abs(T-T.T)):.12e}')
    print(f'full finite commutator max = {np.max(abs(D)):.12e}')
    print(f'after deleting last cell, commutator max = {np.max(abs(D[:-2,:-2])):.12e}')
    # Exact support predicted by block multiplication: last cell row or column only.
    mask=np.ones_like(D,dtype=bool)
    mask[:-2,:-2]=False
    assert np.max(abs(D[~mask]))<1e-10
    assert np.max(abs(D))>1e-2


def census_rotation_audit():
    """Appendix B.5 census maxima using an independent direct eigval computation."""
    pts=[(0.3,0.4171),(0.3,0.5562),(0.3,0.6604),
         (0.5,0.2809),(0.5,0.3746),(0.5,0.4448),
         (0.7,0.0492),(0.7,0.0656),(0.7,0.0779)]
    worst=0.; worst_nonherm=0.; worst_nonsym=0.
    print('u v L rotation/pi theta/pi difference nonHermitian(C) transpose(C)')
    for u,v in pts:
        th=predict(v,1.,u)[1]/np.pi
        for L in (40,80):
            C=block(v,1.,u,L)
            nu=np.linalg.eigvals(C)
            nu=nu[(np.abs(nu)>1e-9)&(np.abs(1-nu)>1e-9)]
            rot=np.max(np.abs(np.log((1-nu)/nu).imag))/np.pi
            diff=rot-th
            worst=max(worst,abs(diff))
            nh=np.max(np.abs(C-C.conj().T)); ns=np.max(np.abs(C-C.T))
            worst_nonherm=max(worst_nonherm,nh); worst_nonsym=max(worst_nonsym,ns)
            print(f'{u:.1f} {v:.4f} {L:2d} {rot:.12f} {th:.12f} {diff:+.3e} {nh:.3e} {ns:.3e}')
    print(f'max |rotation-theta| = {worst:.12e}')
    print(f'max |C-C^dagger| = {worst_nonherm:.12e}; max |C-C^T| = {worst_nonsym:.12e}')
