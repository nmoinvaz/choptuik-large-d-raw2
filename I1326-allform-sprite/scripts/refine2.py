from ev2 import *
import multiprocessing as mp,pickle,os
from scipy.optimize import minimize
S=Set(4,150)
def obj(p,args,it=8):
    base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args
    c,c3,c2,pv=p[:4]
    if c<=0.05 or c3<=0.05 or c2<0 or pv<=0.2 or pv>1.5: return 1e3
    tm=tset(I,J,L,st,sl); t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs)
    try:
        P=T(u,v,e,tm); co=lawson(P,t,it)
    except Exception: return 1e3
    return 100*abs(P@co-t).max()
def go(item):
    f0,nt,args,p0,_=item
    r=minimize(obj,p0,args=(args,),method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-6,maxiter=200))
    f=obj(r.x,args,40)
    return (f,nt,args,list(r.x),f0)
if __name__=="__main__":
    out=pickle.load(open('~/outallform/scratch/refine_150.pkl','rb'))
    seen=set();cand=[]
    for it in out:
        key=(it[1],)+tuple(it[2][:3])+tuple(it[2][8:10])+tuple(it[2][11:])  # dedupe identical term sets
        tm=tuple(tset(*it[2][8:])); k2=(it[2][0],it[2][1],it[2][2],round(it[3][0],2),tm)
        if k2 in seen: continue
        seen.add(k2); cand.append(it)
    print(len(cand),flush=True)
    with mp.Pool(4) as pool: res=pool.map(go,cand,chunksize=1)
    res.sort(key=lambda r:r[0]); pickle.dump(res,open('~/outallform/scratch/refine2.pkl','wb'))
    for r in res[:15]: print(f"lawson40 {r[0]:.4f} (was {r[4]:.4f}) nt {r[1]}",r[2],np.round(r[3],3))
