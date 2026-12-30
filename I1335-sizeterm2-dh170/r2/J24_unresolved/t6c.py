import sys
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath')
import size_match as sm
S='/home/nathan/Worktrees/choptuik-large-d/sizeterm2/hp/data/lowD_states/d4hm_p1_D4.0000_M128.npz'
J=int(sys.argv[1]); ku=int(sys.argv[2])
ch=sm.Chain(S,J,ku,-0.017386+0.537403j,work=".",procs=5,ncirc=int(sys.argv[3]))
ch.orders(); ch.second((2,4)); ch.order2(xs=(0.2,0.4,0.55,0.84))
print("done")
