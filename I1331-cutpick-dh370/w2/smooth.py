import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cone=O.load_cone(kw['cone']) if 'cone' in kw else None; name=A[0]
    lo,hi,N=float(A[1]),float(A[2]),int(A[3]); ps=np.linspace(lo,hi,N)
    with ProcessPoolExecutor(4) as ex:
        for p,r in ex.map(O.job,[(name,p,cfg,cone,False) for p in ps]):
            k=r['pk']; print(f"{p:+.4e} {r['why'][:4]} n{len(k)} "+" ".join(f"{x:.5f}" for x in k[:6])+f" | z {r['zs'][3]-r['zs'][0] if len(r['zs'])>3 else 0:.8f}", flush=True)
