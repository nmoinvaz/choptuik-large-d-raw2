"""cone solver at fixed stored rate, more harmonics and a finer [0,1] grid"""
import sys; from cone import *; import bvpx; from get3 import stored
f,K,N,b,nh,out=sys.argv[1:7]; K,N,b,nh=int(K),int(N),float(b),int(nh); q=pickle.load(open(f,'rb')); o=BVP(*q[:5]); B=Cone(2.,K,N,b); U,u=B.regrid(o,*q[5][:3]); D=q[5][2]; r3,H,e,_,_=stored(3,nh); H=H*1.001
import scipy.optimize as so
V=o.eval(*q[5][:2],D,np.linspace(0,.999,400)); ob=B.obs(U,u,D); tc=D/2*B.tn-np.log(U[:,-1]); g=ob['g']; tc=np.r_[tc,tc+D/2,tc+D]; g=np.r_[g,-g,g]; i=[j for j in range(len(g)-1) if g[j]<0<=g[j+1]][0]; z=tc[i]-g[i]*(tc[i+1]-tc[i])/(g[i+1]-g[i])
kk=r3.k; best=None
for dz in (0.,): 
    f_=lambda z_:np.abs(np.real(np.exp(1j*np.pi*np.outer(tc-z_,kk)/H)@r3.c)-g).max(); z=so.minimize_scalar(f_,bounds=(z-.01,z+.01),method='bounded',options=dict(xatol=1e-10)).x
r=Rate(lambda t:0*t,H,nh); r.c=r3.c*np.exp(-1j*np.pi*kk*z/H); print('shift',z,'difference of the rates %.1e'%f_(z)); q=B.solvec(U,u,H,r,maxit=15); print(K,N,b,nh,'ok',q[2],['%.0e'%x for x in q[4]],'sigma %.1e'%np.abs(q[3]).max(),'maxF %.5f R %.4f'%(np.abs(center_F(B,q[0],q[1],H)).max(),q[0][:,-1].max()))
if q[2]: pickle.dump((2.,K,N,b,5,(q[0],q[1],2*H)),open(out,'wb'))
