"""probe.py BASE P0 CONE [--J=80 ...]: difference of fields between runs at P0 and P0 + delta against the step, one run each delta"""
import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cfg['snap']=int(kw.get('snap',400)); cone=O.load_cone(A[2]); name=A[0]; p0=float(A[1])
    ds=[0.0]+[float(x) for x in kw.get('deltas','1e-14,1e-12,1e-10,1e-8').split(',')]
    with ProcessPoolExecutor(int(kw.get('procs',3))) as ex:
        rs=[r for _,r in ex.map(O.job,[(name,p0+d,cfg,cone,False) for d in ds])]
    base=rs[0]; print("steps", [r['n'] for r in rs]); print("base", O.say(base))
    nsn=min(len(r['snaps']) for r in rs)
    print("step  u  | " + " | ".join(f"d={d:g}" for d in ds[1:]))
    for i in range(0,nsn,max(1,nsn//40)):
        n,u,s,F=base['snaps'][i]
        print(f"{n:6d} {u:.5f} | "+" | ".join(f"{np.abs(r['snaps'][i][3]-F).max():.2e}" for r in rs[1:]))
