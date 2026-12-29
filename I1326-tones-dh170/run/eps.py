import sys
sys.argv=['x']
sys.path.insert(0,'~/Worktrees/choptuik-large-d/tones/solver/newmath')
import mode_tones as m
m.flint.ctx.prec=160
import numpy as np
for k in range(2,11):
    f=f'in/n{k}.txt'; st=m.State(f); J=min(st.J,60)
    c0,cd=m.background(st,J)
    out=[]
    for v in (0.3,0.5):
        c00=sum(float(c0[i])*v**i for i in range(J+1))
        e=[abs(sum(complex(m.cx(cd[d][i]))*v**i for i in range(J+1)))/c00 for d in (1,2)]
        out+=e
    print(k,'w %.3f'%st.wf,'eps1,eps2 at v .3: %.4f %.4f  v .5: %.4f %.4f'%tuple(out),'eps1*w^2 %.3f %.3f'%(out[0]*st.wf**2,out[2]*st.wf**2),flush=True)
