from ev2 import *
S=Set(4)
def omp(P,t,nmax,names):
    sel=[];r=t.copy();Pn=P/np.linalg.norm(P,axis=0)
    out={}
    for s in range(nmax):
        c=abs(Pn.T@r); c[sel]=0; j=int(np.argmax(c)); sel.append(j)
        co=np.linalg.lstsq(P[:,sel],t,rcond=1e-13)[0]; r=t-P[:,sel]@co
        out[s+1]=(100*abs(r).max(),list(sel))
    return out
for base in ("own","sq1"):
  for xs,k0 in (("k",0.),("w",0.)):
    for c,c3,c2,pv in itertools.product((0.8,2.),(2.,6.),(0.,1.),(0.5,1.)):
        u,v,e=basis_vars(S,c,c2,pv,c3,k0,xs); t=basetarget(S,base)
        tm=[(i,j,l) for l in range(6) for j in range(8) for i in range(11) if i+l>=1]
        P=T(u,v,e,tm)
        o=omp(P,t,45,tm)
        print(base,xs,c,c3,c2,pv," ".join(f"{n}:{o[n][0]:.4f}" for n in (20,30,35,40,45)),flush=True)
