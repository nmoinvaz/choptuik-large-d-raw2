import sys,csv
sys.argv=['x']
sys.path.insert(0,'~/Worktrees/choptuik-large-d/tones/solver/newmath')
import mode_tones as m
m.flint.ctx.prec=120
import numpy as np
for k in range(2,11):
    st=m.State(f'in/n{k}.txt'); J=min(st.J,100)
    c0,cd=m.background(st,J)
    c=np.array([float(x) for x in c0])
    ps=np.cumsum(c)
    print(k,'a %.5f w %.3f'%(st.af,st.wf),'c0 coeffs',np.round(c[:3],4),'partial sums at J/2,J: %.4f %.4f'%(ps[J//2],ps[J]), 'c0(v=.9) %.4f c0(.99) %.4f'%(sum(c*0.9**np.arange(J+1)),sum(c*0.99**np.arange(J+1))),flush=True)
