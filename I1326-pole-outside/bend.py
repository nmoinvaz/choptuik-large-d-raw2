"""start: a state with a smooth source; its rate on the cone is bent to that of solution k in Fig. 2 (same solver cone.py), then the full problem is solved"""
from cone import *; from cone2 import fig_rate; import scipy.optimize as so
f,k2,nh,K,N,b,out=sys.argv[1:8]; nh,K,N,b=int(nh),int(K),int(N),float(b); q0=pickle.load(open(f,'rb')); n=q0[0]; o=BVP(*q0[:5]); B=Cone(n,K,N,b); U,u=B.regrid(o,*q0[5][:3]); D=q0[5][2]; H1=D/2; w=2*np.arctanh(1/np.sqrt(n+1))
ob=B.obs(U,u,D); tc=H1*B.tn-np.log(U[:,-1]); kk=np.arange(1,2*nh,2); A=np.hstack([np.cos(np.pi*np.outer(tc,kk)/H1),np.sin(np.pi*np.outer(tc,kk)/H1)]); c=np.linalg.lstsq(A,ob['g'],rcond=None)[0]; r1=Rate(lambda t:0*t,H1,nh); r1.c=c[:nh]-1j*c[nh:]; print('fit of the start',np.abs(r1(tc)-ob['g']).max())
def zero(r,H): tt=np.linspace(0,2*H,1600); v=r(tt); i=np.where((v[:-1]<0)&(v[1:]>=0))[0][0]; return so.brentq(lambda t:r(np.array([t]))[0],tt[i],tt[i+1])
z1=zero(r1,H1); r2=fig_rate(int(k2),nh); z2=zero(r2,r2.H); H2=r2.H; a1=r1.c*np.exp(1j*np.pi*kk*z1/H1); a2=r2.c*np.exp(1j*np.pi*kk*z2/H2)
tt=np.linspace(-2,2,401); g1=np.real(np.exp(1j*np.pi*np.outer(tt,kk)/H1)@a1); g2=np.real(np.exp(1j*np.pi*np.outer(tt,kk)/H2)@a2); print('max difference of the two rates',np.abs(g1-g2).max())
def rate(l): H=H1+l*(H2-H1); r=Rate(lambda t:0*t,H,nh); r.c=((1-l)*a1+l*a2)*np.exp(-1j*np.pi*kk*z1/H1); return r,H
l=0.;dl=.1;t0=time.time(); r,H=rate(0.); q=B.solvec(U,u,H,r,maxit=20); print('start cone ok',q[2],'sigma %.1e'%np.abs(q[3]).max()); U,u=q[:2]
while l<1:
    l2=min(1,l+dl); r,H=rate(l2); q=B.solvec(U,u,H,r)
    if q[2]: U,u=q[:2]; l=l2; F=center_F(B,U,u,H); print('l %.3f H %.4f sigma max %.2e R %.3f maxF %.3f'%(l,H,np.abs(q[3]).max(),U[:,-1].max(),np.abs(F).max()),flush=True); dl*=1.5
    else: dl/=2
    if dl<1e-3: print('stuck'); break
pickle.dump((n,K,N,b,5,(U,u,2*H),0.,0.),open(out+'_cone.pkl','wb'))
# shift in time so that phi(center)=0 at tau=0
t=np.linspace(0,1,400,endpoint=False); v=B.eval(U,u,2*H,t)[:,0]; i=np.where(v[:-1]*v[1:]<=0)[0]
if len(i):
    i=i[0]; t1=t[i]+(t[i+1]-t[i])*v[i]/(v[i]-v[i+1]); E=np.ones(N+2);E[:-1]=-1
    def at(x): y=x+t1; m=y>=1; X=B.eval(U,u,2*H,np.where(m,y-1,y)); X[m]*=E; return X
    U,u=at(B.tn),at(B.kn[:-1])
for dm in (.3,.05):
    z=BVP.solve(B,U.copy(),u.copy(),2*H,damp=dm,maxit=25); ob=B.obs(*z[:3]); print('full problem damp',dm,'Delta %.7f'%z[2],z[4],['%.0e'%x for x in z[5]][:14],'W/w-1 %+.6f maxF %.4f'%(ob['W']/w-1,np.abs(ob['F']).max()))
    if z[4]: pickle.dump((n,K,N,b,5,z[:3]),open(out+'.pkl','wb')); break
