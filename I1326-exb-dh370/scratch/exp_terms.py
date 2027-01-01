import sys, numpy as np
sys.path.insert(0,"/home/nathan/Worktrees/choptuik-large-d/exb/solver/rt")
import cone_tail as ct, exb_split as es
d=np.load("bbar_split_prof.npz"); fl=d["fl"]; I='/home/nathan/Source/out-exrig/in/'
xi=np.load(I+"prof_a.npz")["xi"]
dl,sbar,infl=es.grid(1.3044723718,560)
es.CHAIN=sys.argv[2]
B=ct.Bbar(fl*infl,xi,sbar); B.grid(dl); j=int(sys.argv[1]); B.at(j)
I_=lambda f: B.sbar*np.cumsum(B.w[0]*f,axis=0)
one=np.ones((len(dl),1))
r=es.terms_rec(B.c,one,one,B.A,B.volterra,I_,1)
c={k:v[-1].max() for k,v in B.c.items()}; g=lambda k:float(r[k][-1].max())
q=1;W=1
t=dict(
 Psi_dbp=c["Psi"]*g("dbp"), bp_dPsi=c["bp"]*.5, q2P_dbh=c["q2P"]*g("dbh"), bh_q=c["bh"]*(q+1), Z_dcp=c["Z"]*g("dcp"), cp_dZ=c["cp"]*g("dZ"),
 bPcZ_dch=c["bPcZ"]*g("dch"), ch_y=c["ch"]*g("y"), ch_c1_dZ=c["ch"]*c["c1"]*g("dZ"))
print("nq",g("nq"),{k:round(v) for k,v in t.items()})
dbp=dict(dchih=g("dchih"),dbh=g("dbh"),two_db=2*c["ch"]*g("db"),two_dch=2*c["beta"]*g("dch"))
print("dbp",g("dbp"),{k:round(v) for k,v in dbp.items()})
y=dict(Psi_db=c["Psi"]*g("db"),beta_dPsi=c["beta"]*.5,sZ_dch=c["sZ"]*g("dch"))
print("y",g("y"),{k:round(v) for k,v in y.items()})
print("dZ=V(0,y,c):",g("dZ"),"vs y",g("y"))
nw=dict(Psi_dZ=2*c["Psi"]*g("dZ"),Z_dPsi=2*c["Z"]*.5,M_dchi=2*c["M"]*g("dchi"),chi_dM=2*c["chi"]*g("dM"))
print("nw",g("nw"),{k:round(v) for k,v in nw.items()})
