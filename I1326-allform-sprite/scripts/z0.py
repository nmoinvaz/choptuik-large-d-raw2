import sys,os
sys.argv=['x']
sys.path.insert(0,'~/wallform/solver/newmath')
import period_every as E, numpy as np, itertools, math
from scipy.optimize import minimize
R,m=E.thin_rows(4.0)
def build(q,item):
    base,xs,vs,I,J,L,st,sl=item
    c,c3,pv,C,a1=q
    S=E.base_struct(base,xs,vs,c,c3,0.0,pv,I,J,L,st,sl,C,a1)
    return S
def objz(q,item,final=False):
    c,c3,pv,C,a1=q
    if min(c,c3,pv)<=0.05 or pv>1.5 or C<=1 or a1<-0.9: return 1e3
    S=build(q,item); tm=E.tset(*item[3:]); w,d=E.rows_view(S,R)
    P=E.design(S,R.k[m],R.n[m],w[m],tm,cheb=True); t=E.target(S,R,m,d)
    try:
        if final: return E.lp_minimax(P,t)[1]
        return 100*abs(P@E.lawson(P,t,60,exact=False)-t).max()
    except Exception: return 1e3
def go(args):
    item,q0=args
    r=minimize(objz,q0,args=(item,),method="Nelder-Mead",options=dict(xatol=2e-3,fatol=1e-7,maxiter=150))
    return (objz(r.x,item,True),len(E.tset(*item[3:])),item,list(r.x))
if __name__=="__main__":
    from multiprocessing import Pool
    items=[]
    for xs,vs in (("w","k"),("k","w"),("k","k"),("w","w")):
        for I,J,L,st,sl in ((7,4,1,1.0,2.0),(5,6,2,0.5,1.0),(6,5,1,1.0,1.0),(8,4,1,0.5,1.0),(5,5,3,0.5,1.0),(7,3,2,0.5,2.0),(4,6,4,0.5,1.0),(6,6,1,0.5,1.0)):
            nc=len(E.tset(I,J,L,st,sl))
            if 36<=nc<=47: items.append((("sq1",xs,vs,I,J,L,st,sl),[2.0,2.0,1.0,15.0,7.0]))
    print(len(items),flush=True)
    with Pool(4) as p: res=p.map(go,items)
    res.sort(key=lambda r:r[0])
    for r in res[:10]: print(f"{r[0]:.5f} {r[1]}",r[2],np.round(r[3],3))
