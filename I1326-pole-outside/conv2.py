import pickle,sys,numpy as np
from curve2 import *
q=pickle.load(open(sys.argv[1],'rb')); K,N,b=sys.argv[2].split(','); K,N,b=int(K),int(N),float(b); wd=float(sys.argv[3]); n=q[0]; o=BVP(*q[:5]); B=B2(n,K,N,b); U,u=B.regrid(o,*q[5][:3]); D=q[5][2]; srcs=sources(B,wd); w=2*np.arctanh(1/np.sqrt(n+1)); zero=np.zeros((K,N+2))
ob=B.obs(U,u,D); print('state D %.4f W %+.5f R %.3f maxF %.3f amp %.4f'%(D,ob['W']/w-1,U[:,-1].max(),np.abs(ob['F']).max(),np.abs(U[:,0]).max()))
bst=None
for al in range(0,180,20):
    a=np.deg2rad(al); ca,sa=np.cos(a),np.sin(a); r=B.newton(U.copy(),u.copy(),(D,0.,0.),(1,2),srcs,[(zero,(0,-sa,ca),lambda uu,p:-sa*p[1]+ca*p[2])],maxit=10,damp=.3); ob=B.obs(r[0],r[1],D); print(al,r[3],'l %+.3e %+.3e'%(r[2][1],r[2][2]),'W %+.5f R %.3f maxF %.3f'%(ob['W']/w-1,r[0][:,-1].max(),np.abs(ob['F']).max()),['%.0e'%x for x in r[4]],flush=True)
    if r[3]:
        m=np.hypot(*r[2][1:]); 
        if bst is None or m<bst: bst=m; pickle.dump((n,K,N,b,5,(r[0],r[1],D),r[2][1],r[2][2]),open(sys.argv[4],'wb'))
