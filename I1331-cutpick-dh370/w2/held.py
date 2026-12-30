import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
from concurrent.futures import ProcessPoolExecutor
E1, P1 = 2.38919, 0.05451
def held(r, tp=.02, te=.01):
    k = 0
    for x in r['pk']:
        if abs(x/P1-1) < tp: k += 1
        else: break
    e = 0
    for x in r['per']:
        if abs(x/E1-1) < te: e += 1
        else: break
    return k, e
if __name__=="__main__":
    kw,A=O.args(sys.argv[1:]); cfg=O.configure(kw); cone=O.load_cone(kw['cone']); name=A[0]
    ps=[float(x) for x in A[1].split(',')]
    with ProcessPoolExecutor(4) as ex:
        for p,r in ex.map(O.job,[(name,p,cfg,cone,False) for p in ps]):
            print(f"{p:+.3e} held(peaks,echo) {held(r)} side {O.side(r,cfg)} | {O.say(r)[:150]}", flush=True)
