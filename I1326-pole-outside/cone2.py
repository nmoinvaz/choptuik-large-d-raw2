"""from solution 1 to the cone rate of Fig. 2 for solution k, then the full problem"""
from cone import *; import scipy.optimize as so
def fig_rate(k,nh):
    t,g=pickle.load(open('fig2.pkl','rb'))[k].T; H=t[-1]-t[0]; kk=np.arange(1,2*nh,2); A=np.hstack([np.cos(np.pi*np.outer(t,kk)/H),np.sin(np.pi*np.outer(t,kk)/H)]); wt=np.sqrt(np.gradient(t))[:,None]
    c=np.linalg.lstsq(np.vstack([A*wt,2e-4*np.diag(np.r_[kk,kk]/nh)]),np.r_[g*wt[:,0],np.zeros(2*nh)],rcond=None)[0]; r=Rate(lambda t:0*t,H,nh); r.c=c[:nh]-1j*c[nh:]; print('fit of Fig. 2: max err %.1e H %.4f'%(np.abs(A@c-g).max(),H)); return r
if __name__=='__main__':
    n=2.; K,N,b=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); k2=int(sys.argv[4]); nh=int(sys.argv[5]); fstart=sys.argv[6]; out=sys.argv[7]
    q0=pickle.load(open(fstart,'rb')); o=BVP(*q0[:5]); B=Cone(n,K,N,b); U,u=B.regrid(o,*q0[5]); q=BVP.solve(B,U,u,q0[5][2]); U,u,D=q[:3]; H1=D/2; print('start',D,q[4])
    ob=B.obs(U,u,D); tc=H1*B.tn-np.log(U[:,-1]); kk=np.arange(1,2*nh,2); A=np.hstack([np.cos(np.pi*np.outer(tc,kk)/H1),np.sin(np.pi*np.outer(tc,kk)/H1)]); c=np.linalg.lstsq(A,ob['g'],rcond=None)[0]; r1=Rate(lambda t:0*t,H1,nh); r1.c=c[:nh]-1j*c[nh:]
    tt=np.linspace(0,2*H1,800); v=r1(tt); i=np.where((v[:-1]<0)&(v[1:]>=0))[0][0]; z0=so.brentq(lambda t:r1(np.array([t]))[0],tt[i],tt[i+1])
    r2=fig_rate(k2,nh); z2=so.brentq(lambda t:r2(np.array([t]))[0],-.1,.1); H2=r2.H
    a1=r1.c*np.exp(1j*np.pi*kk*z0/H1); a2=r2.c*np.exp(1j*np.pi*kk*z2/H2)       # both with the zero at 0
    def rate(l):
        H=H1+l*(H2-H1); r=Rate(lambda t:0*t,H,nh); r.c=((1-l)*a1+l*a2)*np.exp(-1j*np.pi*kk*(z0/H1)); return r,H
    l=0.; dl=0.05; t0=time.time()
    while l<1:
        l2=min(1,l+dl); r,H=rate(l2); q=B.solvec(U,u,H,r)
        if q[2]: U,u=q[:2]; l=l2; F=center_F(B,U,u,H); print('l %.3f H %.3f sigma max %.2e R %.3f..%.3f maxF %.3f t %.0f'%(l,H,np.abs(q[3]).max(),U[:,-1].min(),U[:,-1].max(),np.abs(F).max(),time.time()-t0),flush=True); dl*=1.5
        else: dl/=2
        if dl<5e-4: print('stuck'); break
    pickle.dump((n,K,N,b,5,(U,u,2*H)),open(out+'_cone.pkl','wb'))
