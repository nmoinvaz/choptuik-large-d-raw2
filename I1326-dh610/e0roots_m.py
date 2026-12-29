import sys
Ms=[int(v) for v in sys.argv[1:]]; sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import mode_reaction as R
for M in Ms:
    rx=R.RX('/home/nathan/Source/out-fintones/states_inf/n2.txt',32,M,D="inf")
    z0=R.root_near(rx,0.207+1.187j,scale=0.0,verbose=False); z1=R.root_near(rx,z0,scale=1.0,verbose=False)
    print(M,z0,z1,abs(z1-z0),flush=True)
