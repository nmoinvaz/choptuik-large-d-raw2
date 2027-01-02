"""residue beside a reversal at the center: Fourier coefficients of F(ln T) of my solutions; free poles against the log term"""
import pickle,sys,numpy as np
from bvpx import *
for f in sys.argv[1:]:
    q=pickle.load(open(f,'rb')); n=q[0]; B=BVP(*q[:5],xm=q[6] if len(q)>6 else 1.); U,u,D=q[5][:3]; M=512; t=np.arange(M)/M; N1=B.N+1
    # F = -sqrt2 phi_tau at the center, from the equation itself at the interpolated state
    V=B.eval(U,u,D,t); G,_=B.G(V,jac=False); F=-np.sqrt(2)*G[:,0]; full=np.concatenate([F,-F]); c=np.abs(np.fft.fft(full))/(2*M); K=np.arange(1,M,2); a=c[K]; om=2*np.pi/D; dd=n+2; p=2*n/(n+1)
    print(f,'D=%g'%dd,'Delta %.6f'%D,'max F %.4f'%np.abs(F).max(),'noise %.1e'%(a[-20:].max()/a.max()))
    for fl in (1e-5,1e-6,1e-7):
        hi=K[a>fl*a.max()].max()
        for lo in (5,9,15,25):
            m=(K>=lo)&(K<=hi); k=K[m].astype(float); y=np.log(a[m]); 
            if len(k)<6: continue
            o=[]
            for cols in ([np.ones(len(k)),-k],[np.ones(len(k)),-k,k**-p],[np.ones(len(k)),-k,k**-p,k**-p*np.log(k)]):
                s,*_=np.linalg.lstsq(np.array(cols).T,y,rcond=None); o.append('delta %.5f |q|s %.4f'%(s[1]/om,np.exp(s[0])/(2*om)*np.sqrt(dd-1)))
            print('   k %d..%d '%(lo,hi),' | '.join(o))
