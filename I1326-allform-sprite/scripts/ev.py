import sys,csv,math,collections,itertools,numpy as np
sys.path.insert(0,'/tmp')
from load import load,ST
ch=np.polynomial.chebyshev.chebval
def thin(B,n=70,Dmin=4):
    out=[]
    for k in sorted(set(B[:,0])):
        s=B[B[:,0]==k]; s=s[np.argsort(s[:,1])]
        if len(s)<=n: out.append(s); continue
        t=np.log(s[:,1]-2); g=np.linspace(t[0],t[-1],n); out.append(s[sorted({int(np.argmin(abs(t-a))) for a in g})])
    return np.vstack(out)
rows,err=load()
BALL=np.array([(k,D,d) for (k,D),d in sorted(rows.items()) if D<1e5])
def data(Dmin=4,n=70):
    B=BALL[BALL[:,1]>=Dmin]
    B=thin(B,n)
    return B
def terms(I,J,stair): return [(i,j) for j in range(J+1) for i in range(1,int(I-stair*j+1e-9)+1)]
def design(u,v,tm):
    um=u.max(); v0,v1=v.min(),v.max()
    return np.array([(u/um)*ch(2*u/um-1,[0]*(i-1)+[1])*ch(2*(v-v0)/(v1-v0)-1,[0]*j+[1]) for i,j in tm]).T
