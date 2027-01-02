"""two smooth sources at the light cone, cos and sin in tau, amplitudes (lc,ls). Fixed Delta: a curve in the (lc,ls) plane, followed by arclength.
It passes the origin where Delta is that of a regular DSS solution."""
import numpy as np,pickle,sys,time,scipy.linalg as sl
from bvp import *
class B2(BVP):
    def newton(s,U,u,p,free,srcs,rows,maxit=10,tol=1e-9,damp=0.4):
        """p=(D,lc,ls); free: indices of unknown p; rows: list of (gu (K,d), gp(3), val(u,p)) extra equations, len(free)-1 of them"""
        d=s.N+2;K,st=s.K,s.st;E=np.ones(d);E[:-1]=-1;hist=[];nb=len(free);p=np.array(p,float)
        for it in range(maxit):
            T=p[0]/2; G,J=s.G(U,p[1]*srcs[0]+p[2]*srcs[1],1.); G3=G.reshape(K,st,d);J4=J.reshape(K,st,d,d);U3=U.reshape(K,st,d)
            r1=u[:,None,:]+T*s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,G3)-U3;un=np.vstack([u[1:],(E*u[0])[None]]);r2=u+T*s.h[:,None]*np.einsum('j,kjd->kd',s.w,G3)-un
            rv=[r[2](u,p) for r in rows]; nr=max(np.abs(r1).max(),np.abs(r2).max(),abs(u[0,0]),*[abs(x) for x in rv],0);hist.append(nr)
            if not np.isfinite(nr) or nr>1e4: return U,u,p,False,hist
            if nr<tol or(it>3 and nr<1e-8 and nr>.3*hist[-2]): return U,u,p,True,hist
            M=-np.einsum('k,ij,kjab->kiajb',T*s.h,s.a,J4,optimize=True).reshape(K,st*d,st*d);M[:,np.arange(st*d),np.arange(st*d)]+=1
            cols=[]
            for q in free:
                if q==0: cols.append(.5*G3)
                else: g=np.zeros_like(G3);g[:,:,:d-1]=(srcs[q-1]@s.Li.T).reshape(K,st,d-1)*T;cols.append(g)
            rhs=np.zeros((K,st*d,d+nb+1));rhs[:,:,:d]=np.tile(np.eye(d),(st,1))
            for q,cg in enumerate(cols):rhs[:,:,d+q]=(s.h[:,None,None]*np.einsum('ij,kjd->kid',s.a,cg)).reshape(K,-1)
            rhs[:,:,-1]=r1.reshape(K,-1);Z=np.linalg.solve(M,rhs);WJ=(T*s.h[:,None,None,None]*s.w[None,:,None,None]*J4).transpose(0,2,1,3).reshape(K,d,st*d);P=WJ@Z
            B=np.zeros((K*d+nb,K*d+nb));f=np.zeros(K*d+nb)
            for k in range(K):
                a=slice(k*d,(k+1)*d);B[a,a]+=np.eye(d)+P[k][:,:d]
                if k<K-1:B[a,(k+1)*d:(k+2)*d]-=np.eye(d)
                else:B[a,0:d]-=np.diag(E)
                for q,cg in enumerate(cols):B[a,K*d+q]=P[k][:,d+q]+s.h[k]*(s.w@cg[k])
                f[a]=-(r2[k]+P[k][:,-1])
            B[K*d,0]=1;f[K*d]=-u[0,0]
            for j,r in enumerate(rows):
                B[K*d+1+j,:K*d]=r[0].ravel(); B[K*d+1+j,K*d:]=[r[1][q] for q in free]; f[K*d+1+j]=-rv[j]
            dz=sl.solve(B,f,overwrite_a=True,overwrite_b=True,check_finite=False);du=dz[:K*d].reshape(K,d);dp=dz[K*d:];dU=(Z[:,:,:d]@du[:,:,None])[:,:,0]+Z[:,:,d:d+nb]@dp+Z[:,:,-1]
            al=min(1.,damp/np.abs(dU).max());u=u+al*du;U=U+al*dU.reshape(U.shape);p[list(free)]+=al*dp
        return U,u,p,False,hist
def sources(B,wd):
    pr=np.exp(-((1-B.x)/wd)**2); return np.cos(np.pi*B.tn)[:,None]*pr[None,:],np.sin(np.pi*B.tn)[:,None]*pr[None,:]
if __name__=='__main__':
    f,al,K,N,b,D,wd,sgn,tmax,tag=sys.argv[1:11]; al=np.deg2rad(float(al)); K,N,b,D,wd,sgn,tmax=int(K),int(N),float(b),float(D),float(wd),float(sgn),float(tmax)
    q0=pickle.load(open(f,'rb')); n=q0[0]; o=BVP(*q0[:5]); B=B2(n,K,N,b); U,u=B.regrid(o,*q0[5][:3]); lam=q0[6]; srcs=sources(B,wd); w=2*np.arctanh(1/np.sqrt(n+1)); t0=time.time(); nu=K*(N+2)
    p=[q0[5][2],lam*np.cos(al),lam*np.sin(al)]; ca,sa=np.cos(al),np.sin(al); zero=np.zeros((K,N+2))
    dirrow=lambda: (zero,(0,-sa,ca),lambda u,p:-sa*p[1]+ca*p[2])
    U,u,p,ok,h=B.newton(U,u,p,(1,2),srcs,[dirrow()]); print('start',p,ok,h[-1])
    while abs(p[0]-D)>1e-12 and ok:
        p[0]+=np.clip(D-p[0],-.08,.08); U,u,p,ok,h=B.newton(U,u,p,(1,2),srcs,[dirrow()])
    print('at D',p,ok,flush=True); LW=1e3   # weight of the amplitudes in the arclength
    e=1e-3*sgn; row=(zero,(0,-sa,ca),lambda u,p:-sa*p[1]+ca*p[2]-e*np.hypot(p[1],p[2])); q=B.newton(U,u,p,(1,2),srcs,[row]); tu,tp=q[1]-u,q[2]-p; tU=q[0]-U
    nm=np.sqrt((tu**2).sum()/nu+LW*(tp**2).sum()); tu,tp,tU=tu/nm,tp/nm,tU/nm; h=.02; best=(9,)
    log=[]
    while time.time()-t0<tmax:
        row=(tu/nu,LW*tp,lambda uu,pp:((uu-u)*tu).sum()/nu+LW*((pp-p)*tp).sum()-h); q=B.newton(U+h*tU,u+h*tu,p+h*tp,(1,2),srcs,[row],maxit=7)
        ok=q[3]
        if ok:
            a=q[0]-U,q[1]-u,q[2]-p; nm=np.sqrt((a[1]**2).sum()/nu+LW*(a[2]**2).sum()); a=[x/nm for x in a]; cs=(a[1]*tu).sum()/nu+LW*(a[2]*tp).sum()
            if cs<.95 and h>1e-3: ok=False
        if not ok:
            h/=2
            if h<1e-5: print('stuck'); break
            continue
        U,u,p=q[:3]; tU,tu,tp=a; m=np.hypot(p[1],p[2]); ob=B.obs(U,u,p[0]); log.append((p[1],p[2]))
        print('lc %+.4e ls %+.4e |l| %.2e al %.1f W/w-1 %+.5f amp %.4f R %.3f maxF %.3f h %.3f t %.0f'%(p[1],p[2],m,np.rad2deg(np.arctan2(p[2],p[1])),ob['W']/w-1,np.abs(U[:,0]).max(),U[:,-1].max(),np.abs(ob['F']).max(),h,time.time()-t0),flush=True)
        pickle.dump((n,K,N,b,5,(U,u,p[0]),p[1],p[2]),open('st/%s_%04d.pkl'%(tag,len(log)),'wb'))
        if m<best[0]: best=(m,); pickle.dump((n,K,N,b,5,(U,u,p[0]),p[1],p[2]),open(tag+'_best.pkl','wb'))
        if len(q[4])<=5: h=min(h*1.3,.15)
