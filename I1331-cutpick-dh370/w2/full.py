"""full.py BASE P0 CONE [--deltas=...] [--dd=1 ...]: full runs (no early stop) at P0 + delta, one line each"""
import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import one_strength as O, gmpy2
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cone=None if A[2]=="none" else O.load_cone(A[2]); name=A[0]
    gmpy2.get_context().precision=O.PREC
    M=gmpy2.mpfr if cfg.get("dd") else float; p0=M(A[1]); ds=[M(x) for x in kw["deltas"].split(",")]
    with ProcessPoolExecutor(int(kw.get('procs',4))) as ex:
        for (p,r),d in zip(ex.map(O.job,[(name,p0+d,cfg,cone,False) for d in ds]),ds):
            print(f"d {float(d):+.1e} side {O.side(r,cfg):+d} n {r['n']}", O.say(r), flush=True)
