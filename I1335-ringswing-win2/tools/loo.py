import glob, numpy as np, re, itertools
def load(f):
    z=np.load(f); F=z['F']; m=F.shape[2]//2; a=F[2][:,:m]; mu=float(z['mu']); D=float(z['n'])+2
    g=np.fft.rfft(a,axis=1)/m; K=96; G=np.zeros((a.shape[0],K),complex); n=min(K,m//2); G[:,:n]=g[:,:n]; return D,mu,G
for s in (1,2,3):
    st=sorted((load(f) for f in glob.glob(f'bg/r1/s{s}_*.npz')), key=lambda t:t[0]); D=np.array([t[0] for t in st])
    for var,fn in (('D',lambda d:d),('log',lambda d:np.log(d-3.0)),('log29',lambda d:np.log(d-2.9))):
        for npt in (3,4,5,6):
            out=[]
            for i in range(1,len(D)-1):
                if s==1 and npt>=3 and abs(D[i]-3.46)<0.0 : continue
                others=[j for j in range(len(D)) if j!=i]
                near=sorted(others,key=lambda j:abs(D[j]-D[i]))[:npt]
                x=fn(D[near]); x0=fn(D[i])
                w=[np.prod([(x0-x[q])/(x[p]-x[q]) for q in range(npt) if q!=p]) for p in range(npt)]
                G=sum(wi*st[j][2] for wi,j in zip(w,near)); mu=sum(wi*st[j][1] for wi,j in zip(w,near))
                # evaluate on xi <= 0.6 where the rings are
                xi=np.sqrt((1-np.cos(np.pi*np.arange(129)/128))/2); sel=xi<0.6
                out.append((D[i], np.abs(G-st[i][2])[sel].max(), abs(mu-st[i][1])))
            print(s,var,npt,' '.join(f'{d:.4f}:{e:.0e}/{m:.0e}' for d,e,m in out))
