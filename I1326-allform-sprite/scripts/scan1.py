from ev2 import *
import multiprocessing as mp
S=Set(4)
def one(args):
    base,xs,k0,c,c3,c2,pv,I,J,L,st,sl=args
    tm=tset(I,J,L,st,sl)
    if not (12<=len(tm)<=45): return None
    t=basetarget(S,base); u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs)
    try:
        P=T(u,v,e,tm); co=np.linalg.lstsq(P,t,rcond=1e-13)[0]
    except Exception: return None
    r=100*(P@co-t); return (abs(r).max(),len(tm),args)
if __name__=="__main__":
    grid=[]
    for base in ("own","sq1"):
      for xs,k0 in (("k",0.),("k",1.),("w",0.)):
        for c in (0.35,0.8,2.):
          for c3 in (2.,6.,20.):
            for c2 in (0.,1.):
              for pv in (0.5,1.):
                for I,J,L,st,sl in itertools.product((5,6,7,8),(2,3,4,5),(0,1,2,3),(0.5,1.),(1.,2.)):
                    if L==0 and sl==2.: continue
                    grid.append((base,xs,k0,c,c3,c2,pv,I,J,L,st,sl))
    print(len(grid),flush=True)
    with mp.Pool(4) as p: res=[r for r in p.imap_unordered(one,grid,chunksize=64) if r]
    res.sort(key=lambda r:r[0])
    import pickle; pickle.dump(res,open('~/outallform/scratch/scan1.pkl','wb'))
    print(len(res))
    for nmax in (20,25,30,35,40,45):
        b=[r for r in res if r[1]<=nmax][:3]
        for r in b: print(nmax,f"{r[0]:.4f}",r[1],r[2])
