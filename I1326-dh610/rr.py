import sys, time
J=int(sys.argv[1]); M=int(sys.argv[2]); scale=float(sys.argv[3]); tgt=[complex(v) for v in sys.argv[4].split(',')]; sys.argv=["x"]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import numpy as np
import mode_reaction as R
rx=R.RX('/home/nathan/Source/out-fintones/states/s2_D18.058_M33_J200_a0.08.txt',J,M,D='18.058')
for t in tgt:
    r=R.root_near(rx,t,scale=scale)
    print('RESULT J',J,'M',M,'scale',scale,'from',t,'mode rate',r+2,flush=True)
