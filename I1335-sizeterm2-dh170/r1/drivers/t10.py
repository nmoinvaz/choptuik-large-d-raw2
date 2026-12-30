import sys, numpy as np
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm
from cone_match_bg import Background
bg=Background('/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_D4.0000_M96.npz')
J=int(sys.argv[1]); g=complex(sys.argv[2])
m=sm.Mode(bg,2,J,guess=g)
print("J",J,"lam",m.lam,flush=True)
fc=sm.first_check(m,[0.003,0.01,0.02,0.05,0.1,0.2,0.4,0.84],inband=True)
for x,d in fc.items(): print(" first",x,{k:"%.1e"%v for k,v in d.items() if k!='tl'},flush=True)
