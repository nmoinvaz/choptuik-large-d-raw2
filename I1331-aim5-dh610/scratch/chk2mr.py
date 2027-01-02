import sys, numpy as np
sys.argv=['x']
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/aim5/solver/newmath')
import family_referee as R
o=R.Saved('/home/nathan/Source/out-aim5/in/flow-low-mm5_s1_4_G2.txt')
print('S',o.S,'h',o.h)
g=R.Grid(0.01,2.0,20,0.5,24)
best=0
for j in range(o.S):
    H=o(j,g.X)
    gg=np.exp(2*g.C@(g.X*(g.DB@H)**2)); gm=g.B@gg
    tm=1-gm/gg
    i=np.argmax(tm[1:])+1
    if tm[i]>best: best=tm[i]; bx=g.X[i]
print(best,bx)
