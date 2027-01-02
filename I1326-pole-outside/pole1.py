"""residue and place of the complex singularities of F in lnT, from the Fourier coefficients: my own fit.
Two opposite poles per period in each half plane: |c_k| = 2 |q| om e^{-k om delta} [1 + k^-p (A + B ln k) + ...], k odd"""
import pickle,numpy as np,sys
from dss import DSS
for f in sys.argv[1:]:
    n,M,N,b,r=pickle.load(open(f,'rb')); S=DSS(n,M,N,b); F=S.center(r[0],r[2]); Del=r[2]
    full=np.concatenate([F,-F]); c=np.fft.fft(full)/(2*M); K=np.arange(1,M,2); om=2*np.pi/Del
    a=np.abs(c[K]); D=n+2; p=2*(D-2)/(D-1); print(f,'Delta',Del,'max F',np.abs(F).max())
    loc=np.log(a[:-1]/a[1:])/(2*om); print(' local slopes',np.round(loc[::max(1,len(loc)//16)],5))
    for floor in (1e-7,1e-8,1e-9):
        hi=K[a>floor*a.max()].max()
        for lo in (7,11,15,21,31,41):
            m=(K>=lo)&(K<=hi); k=K[m].astype(float); y=np.log(a[m])
            if len(k)<6: continue
            out=[]
            for cols in ([np.ones(len(k)),-k],[np.ones(len(k)),-k,k**-p],[np.ones(len(k)),-k,k**-p,k**-p*np.log(k)]):
                A=np.array(cols).T; s,*_=np.linalg.lstsq(A,y,rcond=None); q=np.exp(s[0])/(2*om); out.append('%.6f %.5f'%(s[1]/om,q*np.sqrt(D-1)))
            print('  k %d..%d  delta, |q| sqrt(D-1): '%(lo,hi),' | '.join(out))
