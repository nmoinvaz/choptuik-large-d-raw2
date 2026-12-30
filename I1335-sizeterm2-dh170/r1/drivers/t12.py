import sys, time, os, pickle, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm, size_term as st, cone_match as cm
from cone_match_bg import Background
bg=Background('/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz')
J=int(sys.argv[1]); LAM=complex(sys.argv[2]); OJ=sys.argv[3]
t0=time.time()
p=sm.Round(bg,J=J,h=2e-3,ku=36)
PK='round%d.pkl'%J
if os.path.exists(PK):
    p.gc,p.gs=p.grid_centre(),p.grid_cone(); p._pre=pickle.load(open(PK,'rb'))
    theta=2*np.pi*np.arange(p.ncirc)/p.ncirc; p.circle=p.rho*np.exp(1j*theta)
else:
    p.build(); pickle.dump(p._pre,open(PK,'wb'))
print("build",time.time()-t0,len(p._pre),flush=True)
delta=2*LAM.real
for nu in (0.0,delta,-delta,delta+0.3j,2*LAM):
    fixed={}
    M=p.matching(nu,fixed)
    sv=np.linalg.svd(M,compute_uv=False)
    print("nu",nu,"sv",["%.2e"%(v/sv[0]) for v in sv[-4:]],flush=True)
