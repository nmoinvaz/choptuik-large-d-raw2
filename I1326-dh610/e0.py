import sys
sys.argv=["x"]+sys.argv[1:]
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/reaction/solver/newmath')
import numpy as np, mode_reaction as R
rx=R.RX('/home/nathan/Source/out-fintones/states_inf/n2.txt',24,33,D="inf")
lt=0.3+0.5j
P1=rx.parts(lt,1.0); P0=rx.parts(lt,0.0)
n=rx.Jn*rx.no
rng=np.random.default_rng(1)
chi=np.zeros((rx.Jn,rx.no),complex)
chi[:4,:]=rng.standard_normal((4,rx.no))*(np.abs(rx.mo)<=5)
chi=chi.reshape(-1)
Q=rx.Dop(rx.mo,lt)@chi
x=np.concatenate([chi,Q])
d=((P1["N"]-P0["N"])@x)[n:].reshape(rx.Jn,rx.no); r=(P0["N"]@x)[n:].reshape(rx.Jn,rx.no)
print([f"{np.linalg.norm(d[k])/np.linalg.norm(r[k]):.1e}" for k in range(0,14,1)])
