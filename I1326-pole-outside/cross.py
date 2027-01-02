"""where the area W of solution 1 equals w although it never rests; pointwise distance from the exact reversal; W by identity"""
import pickle,numpy as np,scipy.optimize as so
from ext import extend
from bvpx import *
from cone import exact_E
def dist(B,U,u,D,n):
    ob=B.obs(U,u,D); w=2*np.arctanh(1/np.sqrt(n+1)); tc=D/2*B.tn-np.log(U[:,-1]); g=ob['g']; tc=np.r_[tc,tc+D/2,tc+D]; g=np.r_[g,-g,g]; i=[j for j in range(len(g)-1) if g[j]<0<=g[j+1] and tc[j]>D/8][0]; z=tc[i]-g[i]*(tc[i+1]-tc[i])/(g[i+1]-g[i]); m=abs(tc-z)<D/4; E=exact_E(np.sqrt(n+1)); m2=abs(tc-z)<.5
    return 100*(ob['W']/w-1),np.abs(ob['g']).max(),np.abs(g[m]-E(tc[m]-z)).max(),np.abs(g[m2]-E(tc[m2]-z)).max()
q=pickle.load(open('d1_D6.pkl','rb')); K,N,b,xm=q[1],q[2],q[3],q[6]; B,U,u,D,_=extend(q,K,N,b,xm)
for n in (4.,4.1,4.2,4.28,4.35,4.5):
    B=BVP(n,K,N,b,xm=xm); r=B.solve(U,u,D,damp=.3); U,u,D=r[:3]; print('solution 1 D %.2f ok %s Delta %.5f 100(W/w-1) %+.3f max|g| %.3f  max distance from exact (half period) %.3f, within 0.5 of the zero %.3f'%(n+2,r[4],D,*dist(B,U,u,D,n)))
for f,l in (('x1d.pkl','solution 1 D 4'),('x2e.pkl','solution 2 D 4'),('d2_D5.pkl','solution 2 D 5'),('d2_D6.pkl','solution 2 D 6'),('d2_D7.pkl','solution 2 D 7')):
    q=pickle.load(open(f,'rb')); B=BVP(*q[:5],xm=q[6]); print(l,'100(W/w-1) %+.3f max|g| %.3f max distance (half period) %.3f, within 0.5 of the zero %.3f'%dist(B,*q[5][:3],q[0]))
