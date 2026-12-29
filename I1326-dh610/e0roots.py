import sys
Js=[int(v) for v in sys.argv[1:]]; sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import mode_reaction as R
for J in Js:
    rx=R.RX('/home/nathan/Source/out-fintones/states_inf/n2.txt',J,13,D="inf")
    st=0.207+1.187j
    z0=R.root_near(rx,st,scale=0.0,verbose=False); z1=R.root_near(rx,z0,scale=1.0,verbose=False)
    print(J,z0,z1,abs(z1-z0),flush=True)
