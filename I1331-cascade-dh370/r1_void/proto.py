import sys,math,time,numpy as np
sys.path.insert(0,'/home/nathan/Source/out-cascade/in/flow')
from ext import *
import dsf
C_=dc.C
def rhs_aug(f,y,s,M):
    out0,p0,G,gb=f.rhs(y[:M],True); R=math.exp(-s); g1=gb[-1]; return np.r_[out0,2*R/g1,G[0]*R/g1],(gb/G).min()
def evolve_aug(f,H,s0,S,rtol=1e-9,h0=None):
    """H after S more of the clock, with u and the center's proper time (G(0)/2 du) accumulated"""
    M=f.M; atol=rtol/100; y=np.r_[H,0.,0.]; t=0.; dt=min(S,.01) if h0 is None else h0; K=np.empty((13,M+2)); K[0]=rhs_aug(f,y,s0,M)[0]; tries=0; ns=0
    while t<S*(1-1e-13):
        dt=min(dt,S-t); sn=s0+t
        for i in range(1,12): K[i]=rhs_aug(f,y+dt*(AA[i,:i]@K[:i]),sn+C_[i]*dt,M)[0]
        yn=y+dt*(BB@K[:12]); K[12]=rhs_aug(f,yn,sn+dt,M)[0]
        if not (np.isfinite(yn).all() and np.isfinite(K[1:]).all()):
            dt*=.2; tries+=1
            if dt<1e-12 or tries>20000: raise RuntimeError('flow')
            continue
        sc=atol+rtol*np.maximum(abs(y),abs(yn)); e5=(E5@K)[:M]/sc[:M]; e3=(E3@K)[:M]/sc[:M]; a=(e5**2).sum(); b=(e3**2).sum(); er=dt*a/math.sqrt((a+.01*b)*M) if a+b>0 else 0.; tries+=1
        if tries>20000 or not np.isfinite(er) and dt<1e-9: raise RuntimeError('flow')
        if not np.isfinite(er): dt*=.2; continue
        if er<1: t+=dt; y=yn; K[0]=K[12]; dt*=min(4,.9*er**(-1/8)) if er>0 else 4; ns+=1
        else: dt*=max(.2,.9*er**(-1/8))
        if abs(y[:M]).max()>1e3: raise RuntimeError('flow')
    return y[:M],y[M],y[M+1],ns

def modes(b,nphys=3):
    """half-period map at clock 0: eigenvalues, eigenvectors (sup norm 1) sorted by size"""
    S=b.S; q=b.h/S; Zs=[]
    for j in range(S):
        f=b.f[j]; y,st=f.evolve(b.H[j],q,1e-9); Z=f.evolve(b.H[j],0,steps=st,tangent=True); k=(j+1)%S; I=imat(f,b.f[k]); Zs.append(I@Z[:,1:]*(1 if k else -1))
    M=np.eye(b.f[0].M)
    for Z in Zs: M=Z@M
    w,V=np.linalg.eig(M); o=np.argsort(-abs(w)); w=w[o]; V=V[:,o]
    V=V/np.abs(V).max(0); return w,V
class Evo:
    thr=.05; fine=.45; ratio=1.5; NN=16
    def __init__(e,n,f,H,s=0.,rtol=1e-9,sign=1.):
        e.n,e.f,e.H,e.s,e.u,e.tau,e.rtol,e.sign=n,f,H.copy(),s,0.,0.,rtol,sign; e.rec=[]; e.out=None; e.quiet=0.; e.log(); 
    def log(e):
        o,p,G,gb=e.f.rhs(e.H,True); g=(gb/G).min(); e.g=g; c=min(e.f.core(e.H),1.)
        e.rec.append((e.s,e.u,e.tau,e.H[0],g,c,e.f.M))
    def regrid(e):
        c=min(e.f.core(e.H),1.); f2=flow(e.n,c*e.fine,e.ratio,e.NN)
        if f2 is not e.f: e.H=imat(e.f,f2)@e.H; e.f=f2
    def run(e,smax,ds=.02,verbose=False):
        try:
            while e.s<smax-1e-12:
                e.regrid(); H,du,dt,ns=evolve_aug(e.f,e.H,e.s,ds,e.rtol); e.H=H; e.s+=ds; e.u+=du; e.tau+=dt; e.log()
                if e.g<e.thr*e.sign**0: e.out='horizon'; return e.out
                q=e.rec[-1]; e.quiet=e.quiet+ds if q[5]>=1. and q[4]>.8 else 0.
                if e.quiet>.3: e.out='dispersal'; return e.out
        except RuntimeError: e.out='fail'; return e.out
        e.out='open'; return e.out
if __name__=='__main__':
    b=Sol(sys.argv[1]); eps=float(sys.argv[2]); a=float(sys.argv[3]); w,V=modes(b)
    print('rates',np.round(np.log(abs(w[:6]))/b.h,4))
    f0,H0=b.at(0.); v1=V[:,0].real; v2=V[:,1].real
    H=H0+eps*(math.cos(a)*v1+math.sin(a)*v2); t=time.time()
    e=Evo(b.n,f0,H); r=e.run(float(sys.argv[4])); print(r,'s %.2f'%e.s,'%.1f s'%(time.time()-t))
    for x in e.rec[::int(sys.argv[5]) if len(sys.argv)>5 else 25]: print('s %.2f u %.3e tau %.3e H0 %.4f g %.3f core %.3f M %d'%x)
    print(e.rec[-1])
