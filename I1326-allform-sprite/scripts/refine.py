from ev2 import *
import multiprocessing as mp,pickle
from scipy.optimize import minimize
import os; S=Set(4,int(os.environ.get("NTH","70")))
def obj(p,args,final=False):
    base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args
    c,c3,c2,pv=p
    if c<=0.05 or c3<=0.1 or c2<0 or pv<=0.2 or pv>1.5: return 1e3
    tm=tset(I,J,L,st,sl); t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs)
    try:
        P=T(u,v,e,tm); co=lawson(P,t,30 if final else 0)
    except Exception: return 1e3
    r=100*(P@co-t); return abs(r).max()
def go(args):
    p0=[args[4],args[5],args[6],args[7]]
    r=minimize(obj,p0,args=(args,),method="Nelder-Mead",options=dict(xatol=1e-3,fatol=1e-6,maxiter=250))
    f=obj(r.x,args,True)
    return (f,len(tset(*args[8:])),args,list(r.x),r.fun)
if __name__=="__main__":
    res=pickle.load(open('~/outallform/scratch/scan2_'+os.environ.get('NTH','70')+'.pkl','rb'))
    seen=set();cand=[]
    for w,nt,a in res:
        if 36<=nt<=45:
            key=(a[0],a[1],a[2],a[3],a[8],a[9],a[10],a[11],a[12])  # drop continuous
            if (key,nt) in seen: continue
            seen.add((key,nt)); cand.append(a)
        if len(cand)>=48: break
    print(len(cand),flush=True)
    with mp.Pool(4) as p: out=p.map(go,cand,chunksize=1)
    out.sort(key=lambda r:r[0]); pickle.dump(out,open('~/outallform/scratch/refine_'+os.environ.get('NTH','70')+'.pkl','wb'))
    for r in out[:15]: print(f"lawson {r[0]:.4f} L2 {r[4]:.4f} nt {r[1]}",r[2],np.round(r[3],3))
