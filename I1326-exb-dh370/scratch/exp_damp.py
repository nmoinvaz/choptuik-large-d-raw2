import sys, numpy as np
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/exb/solver/rt")
import cone_tail as ct, exb_split as es
d=np.load("bbar_split_prof.npz"); fl=d["fl"]; I='/home/nathan/Source/out-exrig/in/'
xi=np.load(I+"prof_a.npz")["xi"]
dl,sbar,infl=es.grid(1.3044723718,560)
B=ct.Bbar(fl*infl,xi,sbar); B.grid(dl)
j=int(sys.argv[1]) if len(sys.argv)>1 else 531
B.at(j)
def run(drop):
    orig=B.volterra
    def V(k,f,g):
        return orig(k,f,g*0 if (drop and k!=1) else g)
    I_=lambda f: B.sbar*np.cumsum(B.w[0]*f,axis=0)
    one=np.ones((len(dl),1))
    r=es.terms_rec(B.c,one,one,B.A,V,I_,1)
    return {k:float(v[-1].max()) for k,v in r.items()}
es.CHAIN=sys.argv[2] if len(sys.argv)>2 else "old"
a=run(0); b=run(1)
for k in a: print(f"{k:6s} {a[k]:.3e} {b[k]:.3e}")
