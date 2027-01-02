"""exponent q of the non-analytic part at the light cone, from the solution itself; and a test by the width of a source"""
import pickle,sys,numpy as np
from bvpx import *
def q_of(B,U,u,D):
    N1=B.N+1; n=B.n; ph=U[:,:N1]; px=ph@B.D.T; g=np.exp((2*B.x*px**2)@B.Q.T); gb=g@B.A.T; g1=g@B.e1; b1=gb@B.e1; R=U[:,N1]; mu=1-b1/g1; wt=(B.h[:,None]*B.w[None,:]).ravel()*D/2; dt=wt*b1/(2*R)
    top=((((n-1)*mu-(1-n/2)*(1-mu))/(1-mu))*dt).sum(); bot=((1-n*mu)/(1-mu)*dt).sum(); return top/bot,bot,mu,dt.sum()
if __name__=='__main__':
    w=2*np.arctanh(1/np.sqrt(3))
    for f in ('b1_D4.pkl','lm2.pkl'):
        q=pickle.load(open(f,'rb')); B=BVP(*q[:5]); x=q_of(B,*q[5][:3]); print(f,'D',q[5][2],'q %.4f'%x[0],'int a/2 = %.5f, w = %.5f'%(x[1],w),'mu range %.4f %.4f'%(x[2].min(),x[2].max()),'n Delta/(4w) %.3f'%(2*q[5][2]/4/w),'half period %.5f'%x[3])
    # width test on solution 1: Delta shifted by 0.01, two source phases
    q=pickle.load(open('b1_D4.pkl','rb')); o=BVP(*q[:5]); K,N,b=20,90,2.; B=BVP(2,K,N,b); U,u=B.regrid(o,*q[5][:3]); z=B.solve(U,u,q[5][2]); D1=z[2]; print('Delta',D1); prev=None
    for wd in (.4,.3,.2,.15,.1,.07,.05,.035,.025):
        L=[]
        for al in (0.,90.):
            src=np.cos(np.pi*B.tn-np.deg2rad(al))[:,None]*np.exp(-((1-B.x)/wd)**2)[None,:]; r=B.solve(z[0],z[1],D1+.002,0.,src,mode='L',maxit=12); L.append(r[3] if r[4] else np.nan)
        m=1/np.hypot(1/L[0],1/L[1]); print('width %.3f lam %+.3e %+.3e  m %.3e'%(wd,*L,m),'' if prev is None else 'local power %.3f'%(np.log(prev[1]/m)/np.log(prev[0]/wd)),flush=True); prev=(wd,m)
