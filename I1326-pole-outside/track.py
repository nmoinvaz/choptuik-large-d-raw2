"""from a state near the origin of the (lc,ls) plane: source phase al fixed (normal to the curve), follow (Delta, lam) by arclength until lam=0"""
import pickle,sys,numpy as np,time
from curve2 import *
f,al,out,sgn,tmax=sys.argv[1:6]; al=np.deg2rad(float(al)); sgn=float(sgn); tmax=float(tmax); q=pickle.load(open(f,'rb')); n,K,N,b=q[:4]; 
if len(sys.argv)>6: K2,N2,b2=sys.argv[6].split(','); K2,N2,b2=int(K2),int(N2),float(b2)
else: K2,N2,b2=K,N,b
o=BVP(n,K,N,b); B=B2(n,K2,N2,b2); K,N,b=K2,N2,b2; U,u=B.regrid(o,*q[5][:3]); p=np.array([q[5][2],q[6],q[7]]); srcs=sources(B,0.1); w=2*np.arctanh(1/np.sqrt(n+1)); zero=np.zeros((K,N+2)); ca,sa=np.cos(al),np.sin(al); nu=K*(N+2)
perp=lambda:(zero,(0,-sa,ca),lambda u,p:-sa*p[1]+ca*p[2])
U,u,p,ok,h=B.newton(U,u,p,(1,2),srcs,[perp()],maxit=20); lam=ca*p[1]+sa*p[2]; print('on the line:',p,ok,'lam %+.4e'%lam,flush=True)
if not ok: sys.exit()
LW=1e4; e=sgn*1e-3; fixD=(zero,(1,0,0),lambda uu,pp,D=p[0]+e:pp[0]-D); q=B.newton(U,u,p,(0,1,2),srcs,[perp(),fixD]); print('step',q[2],q[3]); tU,tu,tp=q[0]-U,q[1]-u,q[2]-p
nm=lambda tu,tp:np.sqrt((tu**2).sum()/nu+tp[0]**2+LW*(tp[1:]**2).sum()); c=nm(tu,tp); tU,tu,tp=tU/c,tu/c,tp/c; h=.01; t0=time.time(); W_=np.array([1,LW,LW])
while time.time()-t0<tmax:
    row=(tu/nu,W_*tp,lambda uu,pp:((uu-u)*tu).sum()/nu+(W_*(pp-p)*tp).sum()-h); q=B.newton(U+h*tU,u+h*tu,p+h*tp,(0,1,2),srcs,[perp(),row],maxit=7); ok=q[3]
    if ok:
        a=q[0]-U,q[1]-u,q[2]-p; c=nm(a[1],a[2]); a=[x/c for x in a]; 
        if (a[1]*tu).sum()/nu+(W_*a[2]*tp).sum()<.95 and h>1e-3: ok=False
    if not ok:
        h/=2
        if h<1e-6: print('stuck'); break
        continue
    l2=ca*q[2][1]+sa*q[2][2]; ob=B.obs(q[0],q[1],q[2][0]); print('D %.5f lam %+.4e W/w-1 %+.6f maxF %.4f R %.4f amp %.4f h %.4f t %.0f'%(q[2][0],l2,ob['W']/w-1,np.abs(ob['F']).max(),q[0][:,-1].max(),np.abs(q[0][:,0]).max(),h,time.time()-t0),flush=True)
    if lam*l2<0:
        fr=lam/(lam-l2); z=B.newton(U+fr*(q[0]-U),u+fr*(q[1]-u),p+fr*(q[2]-p),(0,),[0*srcs[0],0*srcs[1]],[],maxit=15); ob=B.obs(z[0],z[1],z[2][0]); print('*** full problem: Delta %.8f %s %.0e W/w-1 %+.7f maxF %.5f'%(z[2][0],z[3],z[4][-1],ob['W']/w-1,np.abs(ob['F']).max()),flush=True)
        if z[3]: pickle.dump((n,K,N,b,5,(z[0],z[1],z[2][0])),open(out,'wb')); break
    U,u,p=q[:3]; lam=l2; tU,tu,tp=a
    if len(q[4])<=5: h=min(h*1.4,.1)
