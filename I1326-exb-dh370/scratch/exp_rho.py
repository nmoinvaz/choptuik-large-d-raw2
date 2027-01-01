import sys, numpy as np
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/exb/solver/rt")
import cone_tail as ct, exb_split as es, cone_majorant as cm
I='/home/nathan/Source/out-exrig/in/'
orbit=I+"s2_n100_h2.npz"
d=np.load("bbar_split_prof.npz"); fl=d["fl"]
xi=np.load(I+"prof_a.npz")["xi"]; T=1.3044723718
dl,sbar,infl=es.grid(T,560)
j=int(sys.argv[1]); es.CHAIN="u"
dd,C,Cm,V,xi2=es.float_setup(orbit)
# profile of rho = beta/chi at part center, and at the ends (max)
def prof_of(t,fn):
    y=es.float_prof(orbit,t)[1]; f=cm.coefficients(C,y)
    nod=fn(lambda k:f[cm.NAMES.index(k)])
    co=Cm@nod; co[np.abs(co)<1e-11]=0
    return np.maximum.accumulate(np.abs(np.tensordot(co,V,axes=(0,0))).max(axis=1))
ts=[(j+a)/560*T for a in (0,.5,1)]
rho=np.max([prof_of(t,lambda g:g("beta")*g("ichi")) for t in ts],axis=0)
print("rho profile",rho[[0,9,19,29,39]])
B=ct.Bbar(fl*infl,xi,sbar); B.grid(dl); B.at(j)
ri=B.i; rho_c=(rho*infl)[ri][:,None]
I_=lambda f: B.sbar*np.cumsum(B.w[0]*f,axis=0)
one=np.ones((len(dl),1))
orig=es.terms_rec
def run(use_rho):
    c=B.c
    if use_rho:
        import types
        # monkeypatch V wrapper: replace db
        pass
    return None
# manual copy of terms_rec with db = u + rho*dchi
c=B.c; A=B.A; V_=B.volterra; q=W=one; sg=1
dPsi=A(1,q); dch=V_(1,c["c1"]*W+sg*2*c["sPsi"]*dPsi,c["skap"]); dchi=c["chi"]*I_(W+sg*2*dch)
u=V_(0,sg*c["sbeta"]*W,sg*2*c["c"]); db_old=V_(0,dchi+sg*2*c["sbeta"]*dch,sg*2*c["c"])
db=u+rho_c*dchi
print("db old",db_old[-1].max(),"db new",db[-1].max(),"u",u[-1].max(),"dchi",dchi[-1].max())
