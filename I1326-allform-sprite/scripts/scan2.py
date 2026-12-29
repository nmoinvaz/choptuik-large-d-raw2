from ev2 import *
import multiprocessing as mp,pickle
import os; S=Set(4,int(os.environ.get("NTH","70")))
def one(args):
    base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl=args
    tm=tset(I,J,L,st,sl)
    if not (20<=len(tm)<=47): return None
    t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs,vs)
    try:
        P=T(u,v,e,tm); co=np.linalg.lstsq(P,t,rcond=1e-13)[0]
    except Exception: return None
    r=100*(P@co-t); return (abs(r).max(),len(tm),args)
if __name__=="__main__":
    grid=[]
    for base in ("own","sq1"):
      for xs,vs,k0 in (("k","k",0.),("k","k",1.),("w","k",0.),("w","w",0.),("k","w",0.)):
        for c in (0.5,1.,2.,4.):
          for c3 in (1.,2.,4.):
            for c2 in (0.,1.,3.):
              for pv in (0.5,1.):
                for I,J,L,st,sl in itertools.product((5,6,7,8),(3,4,5,6),(1,2,3,4),(0.5,1.),(1.,2.)):
                    grid.append((base,xs,vs,k0,c,c3,c2,pv,I,J,L,st,sl))
    print(len(grid),flush=True)
    with mp.Pool(4) as p: res=[r for r in p.imap_unordered(one,grid,chunksize=64) if r]
    res.sort(key=lambda r:r[0])
    pickle.dump(res[:3000],open('~/outallform/scratch/scan2_'+os.environ.get('NTH','70')+'.pkl','wb'))
    print(len(res))
    for nmax in (25,30,35,40,45):
        b=[r for r in res if r[1]<=nmax][:3]
        for r in b: print(nmax,f"{r[0]:.4f}",r[1],r[2])
