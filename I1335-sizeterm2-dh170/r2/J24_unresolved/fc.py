import sys
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm
S='/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_p1_D4.0000_M128.npz'
J=int(sys.argv[1]); ku=int(sys.argv[2])
bg=sm.Background(S)
m=sm.Mode(bg,2,J,ku=ku,guess=-0.017386+0.537403j)
print("J",J,"lam",m.lam)
for x,w in sm.first_check(m,(0.2,0.45,0.8),lam_off=0.0).items():
    print(x,{k:"%.1e"%a for k,a in w.items()},flush=True)
