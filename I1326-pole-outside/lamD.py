"""fixed Delta, source on the cone row with phase al, lam unknown, on finer and finer grids; then secant to lam=0"""
import pickle,sys,numpy as np,time
from bvp import *
f=sys.argv[1]; al=float(sys.argv[2]); out=sys.argv[3]; Ds=[float(x) for x in sys.argv[4].split(',')]; n,K,N,b,st,q=pickle.load(open(f,'rb')); o=BVP(n,K,N,b,st); w=2*np.arctanh(1/np.sqrt(n+1)); t0=time.time(); lam=0.
U,u,D=q[:3]
for a in sys.argv[5:]:
    p=a.split(','); K,N,b=int(p[0]),int(p[1]),float(p[2]); B=BVP(n,K,N,b); U,u=B.regrid(o,U,u,D); src=np.cos(np.pi*B.tn-np.deg2rad(al))[:,None]*((B.x==1)*1.)[None,:]; o=B; res=[]
    for D1 in Ds:
        while abs(D-D1)>1e-12 or not res or res[-1][0]!=D1:
            D2=D+np.clip(D1-D,-.1,.1); q=B.solve(U,u,D2,lam,src,mode='L',maxit=15,damp=0.3)
            if not q[4]: print('fail at',D2,q[5][-3:]); break
            U,u,D,lam=q[:4]; 
            if abs(D-D1)<1e-12: res.append((D,lam)); ob=B.obs(U,u,D); print(K,N,b,'D %.4f lam %+.5e W/w-1 %+.6f maxF %.4f R %.3f..%.3f amp %.4f it %d t %.0f'%(D,lam,ob['W']/w-1,np.abs(ob['F']).max(),U[:,-1].min(),U[:,-1].max(),np.abs(U[:,0]).max(),len(q[5]),time.time()-t0),flush=True); pickle.dump((n,K,N,b,5,(U,u,D)),open(out+'_%.3f.pkl'%D,'wb'))
