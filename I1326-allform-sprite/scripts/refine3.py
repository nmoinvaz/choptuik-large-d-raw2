from ev2 import *
import multiprocessing as mp,pickle,os,sys
from scipy.optimize import minimize,linprog
S=Set(4,150)
def lpfit(P,t):
    m,nv=P.shape; cvec=np.zeros(nv+1); cvec[-1]=1
    A=np.vstack([np.hstack([P,-np.ones((m,1))]),np.hstack([-P,-np.ones((m,1))])]); b=np.concatenate([t,-t])
    r=linprog(cvec,A_ub=A,b_ub=b,bounds=[(None,None)]*nv+[(0,None)],method="highs")
    if r.x is None: return None,1e3
    return r.x[:nv],100*r.x[-1]
def obj(p,args,mode):
    base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args
    c,c3,c2,pv=p[:4]
    if c<=0.05 or c3<=0.05 or c2<0 or pv<=0.2 or pv>1.5: return 1e3
    tm=tset(I,J,L,st,sl); t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs)
    try:
        P=T(u,v,e,tm)
        if mode=="lp": return lpfit(P,t)[1]
        co=lawson(P,t,60); return 100*abs(P@co-t).max()
    except Exception: return 1e3
def go(item):
    mode=os.environ.get("MODE","lp")
    f0,nt,args,p0,_=item
    r=minimize(obj,p0,args=(args,mode),method="Nelder-Mead",options=dict(xatol=2e-3,fatol=1e-7,maxiter=int(os.environ.get("MAXIT","120"))))
    return (obj(r.x,args,"lp"),nt,args,list(r.x),f0)
if __name__=="__main__":
    res=pickle.load(open('~/outallform/scratch/refine2.pkl','rb'))
    nmax=int(os.environ.get("NCAND","12"))
    cand=res[:nmax]
    print(len(cand),flush=True)
    with mp.Pool(4) as pool: out=pool.map(go,cand,chunksize=1)
    out.sort(key=lambda r:r[0]); pickle.dump(out,open('~/outallform/scratch/refine3.pkl','wb'))
    for r in out: print(f"LP {r[0]:.4f} nt {r[1]}",r[2],np.round(r[3],3))
