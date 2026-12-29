import sys,itertools,math,numpy as np,collections
sys.path.insert(0,'~/outallform/scratch')
from ev import *
import warnings; warnings.filterwarnings("ignore")
W_INF={k:2*math.pi/v for k,v in ST.items()}
class Set:
    def __init__(s,Dmin=4,n_th=70,Dmax=1e9):
        B=data(Dmin,n_th); m=B[:,1]<=Dmax; B=B[m]
        s.k,s.D,s.d=B.T; s.n=s.D-2; s.d8=np.array([ST[int(q)] for q in s.k]); s.w=np.array([W_INF[int(q)] for q in s.k])
        s.kk=s.k.astype(int)
def basis_vars(S,c,c2,pv,c3,k0=0.,xs="k",vs="k"):
    k=S.k; n=S.n
    kw=S.w**2/1.89506
    kx=k+k0 if xs=="k" else kw
    kv=k if vs=="k" else kw
    x=kx/n; u=x/(x+c); v=(1/kv+c2/n)**pv; e=1/(1+n/c3)
    return u,v,e
def T(u,v,e,tm,cheb=True):
    um=u.max(); v0,v1=v.min(),v.max(); e1=e.max()
    cols=[]
    for i,j,l in tm:
        col=np.ones_like(u)
        if i: col=col*(u/um)*ch(2*u/um-1,[0]*(i-1)+[1]) if cheb else col*u**i
        if j: col=col*ch(2*(v-v0)/(v1-v0)-1,[0]*j+[1])
        if l: col=col*(e/e1)*ch(2*e/e1-1,[0]*(l-1)+[1])
        cols.append(col)
    return np.array(cols).T
def tset(I,J,L,st,sl):
    out=[]
    for l in range(L+1):
        for j in range(J+1):
            for i in range(I+1):
                if i+l==0: continue
                if i+st*j+sl*l<=I+1e-9: out.append((i,j,l))
    return out
def basetarget(S,base,C=15.,a1=7.):
    x=S.k/S.n
    if base=="own": bs=S.d8
    elif base=="sq1": bs=np.sqrt(S.d8**2*(1+a1*x)+(C*S.k/S.n**1.5)**2)
    elif base=="sq": bs=np.sqrt(S.d8**2+(C*S.k/S.n**1.5)**2)
    return np.log(S.d/bs)
def lawson(P,t,it=0):
    w=np.ones(len(t))
    co=np.linalg.lstsq(P,t,rcond=1e-13)[0]
    for _ in range(it):
        r=abs(P@co-t); w=w*(r+1e-12); w/=w.sum()
        sw=np.sqrt(w*len(t)); co=np.linalg.lstsq(P*sw[:,None],t*sw,rcond=1e-13)[0]
    return co
