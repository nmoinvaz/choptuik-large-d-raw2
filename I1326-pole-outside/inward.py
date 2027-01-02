"""interior of a DSS solution from its rate g(tau) on the past light cone: read backwards in time the cone is a future cone,
the data evolve by the characteristic method, and the grid lines are the slices u=const of dss.py"""
import numpy as np,pickle,sys
from evol import aux,rhs,center
def cone_data(k,nh):
    t,g=pickle.load(open('fig2.pkl','rb'))[k].T; H=t[-1]-t[0]; om=np.pi/H; kk=np.arange(1,2*nh,2)
    A=np.hstack([np.cos(om*np.outer(t-t[0],kk)),np.sin(om*np.outer(t-t[0],kk))]); wt=np.sqrt(np.gradient(t))[:,None]
    c=np.linalg.lstsq(np.vstack([A*wt,1e-4*np.diag(np.r_[kk,kk]/nh)]),np.r_[g*wt[:,0],np.zeros(2*nh)],rcond=None)[0]; print('fit of g: max err %.1e'%np.abs(A@c-g).max(),'H',H)
    a,b=c[:nh],c[nh:]
    gf=lambda s:np.cos(om*np.outer(s,kk))@a+np.sin(om*np.outer(s,kk))@b                     # s=tau-t0
    ph=lambda s:-(np.sin(om*np.outer(s,kk))@(a/(om*kk))-np.cos(om*np.outer(s,kk))@(b/(om*kk)))/np.sqrt(2)
    return gf,ph,H
def interior(gf,pf,H,per=120,span=None,M=48,frac=1.0):
    """rays starting on the cone at tau_i; returns for M rays over half a period (phi(x),x,T)"""
    span=span or 3.2*H; L=np.arange(0,span,1./per); tau=span-L          # tau from span (small r) to 0
    r=np.exp(-tau); h=pf(tau)+gf(tau)/np.sqrt(2); r=np.concatenate([[0],r]); h=np.concatenate([[pf([span])[0]],h]); ident=np.concatenate([[-1],np.arange(len(tau))])
    # rays followed: every ray with tau in [0.15H,1.15H+]
    hist={i:[] for i in range(len(tau)) if 0.1*H<tau[i]<1.25*H}; u=0.; hit={}
    while len(r)>30 and len(hit)<len(hist):
        ph,g,gb=aux(r,h); 
        for j,i in enumerate(ident):
            if i in hist: hist[i].append((r[j],ph[j]))
        du=frac*0.8*(np.diff(r[1:])/gb[2:]).min()
        h1=h+du/2*rhs(g,gb,ph,h,r); r1=r-du/4*gb; r1[0]=0; k=np.concatenate([[True],r1[1:]>0.05*(r[2]-r[1])]); rk,hk=r1[k],h1[k]; hk[0]=center(rk,hk); p1,g1,b1=aux(rk,hk)
        h2=h[k]+du*rhs(g1,b1,p1,hk,rk); r2=r[k]-du*b1/2; r2[0]=0; id2=ident[k]; k2=np.concatenate([[True],r2[1:]>0.05*(rk[2]-rk[1])])
        lost=set(ident)-set(id2[k2]); 
        for i in lost:
            if i in hist: j=list(ident).index(i); hit[i]=(u+r[j]/(gb[j]/2)*1.0,ph[0])     # arrival by the last speed
        r,h,ident=r2[k2],h2[k2],id2[k2]; h[0]=center(r,h); u+=du
    out=[]
    for i in sorted(hit):
        T,p0=hit[i]; a=np.array(hist[i]+[(0.,p0)]); out.append((-np.log(T),tau[i],a[::-1,0]/np.exp(-tau[i]),a[::-1,1],np.exp(-tau[i])/T))
    out.sort(key=lambda q:q[0]); return out
def seed(B,out,H):
    """put on the grid of a BVP solver, start where phi(center)=0"""
    s=np.array([q[0] for q in out]); pc=np.array([q[3][0] for q in out]); R=np.array([q[4] for q in out]); V=np.array([np.interp(B.x,q[2],q[3]) for q in out])
    i=np.where(pc[:-1]*pc[1:]<=0)[0]; i=i[0]; s0=s[i]+(s[i+1]-s[i])*pc[i]/(pc[i]-pc[i+1]); 
    def at(t):
        q=s0+H*np.asarray(t); m=q>s[-1]; q=np.where(m,q-H,q); sg=np.where(m,-1.,1.)
        return np.hstack([np.array([np.interp(q,s,V[:,j])*sg for j in range(V.shape[1])]).T,np.interp(q,s,R)[:,None]])
    return at(B.tn),at(B.kn[:-1]),s0,(s[0],s[-1])
if __name__=='__main__':
    from bvp import BVP
    k=int(sys.argv[1]); nh=int(sys.argv[2]); K,N,b=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); per=int(sys.argv[6])
    gf,pf,H=cone_data(k,nh); out=interior(gf,pf,H,per); print('rays',len(out),'tau range',out[0][0],out[-1][0],'H',H)
    s=np.array([q[0] for q in out]); pc=np.array([q[3][0] for q in out]); R=np.array([q[4] for q in out])
    for q in range(0,len(s),max(1,len(s)//20)): print('%.3f phi0 %.4f R %.4f'%(s[q],pc[q],R[q]))
    B=BVP(2,K,N,b); U,u,s0,rg=seed(B,out,H); w=2*np.arctanh(1/np.sqrt(3)); pickle.dump((2,K,N,b,5,(U,u,2*H)),open('seed%d.pkl'%k,'wb'))
    q=B.solve(U,u,2*H,verbose=True,damp=0.2,maxit=25); ob=B.obs(*q[:3]); print('solution',k,'Delta %.9f ok %s W/w-1 %+.6f maxF %.4f maxg %.5f R %.3f..%.3f'%(q[2],q[4],ob['W']/w-1,np.abs(ob['F']).max(),np.abs(ob['g']).max(),q[0][:,-1].min(),q[0][:,-1].max()))
    if q[4]: pickle.dump((2,K,N,b,5,q[:3]),open('b%d_D4.pkl'%k,'wb'))
