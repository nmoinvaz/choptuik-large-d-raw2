import sys,time; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
from concurrent.futures import ProcessPoolExecutor
if __name__=="__main__":
    cfg=dict(J=int(sys.argv[2]),floor=1,end=int(sys.argv[1]),dd=1,**{'in':'in/cone','cache':'cache'}); cone=O.load_cone('cone_s1_c_2_ray.json')
    ds=['0','1e-30','1e-24','1e-18','1e-12','1e-8']
    with ProcessPoolExecutor(4) as ex:
        rs=[r for _,r in ex.map(O.job,[('s1_c_2.txt',d,cfg,cone,False) for d in ds])]
    z0=np.array(rs[0]['zs']); k0=np.array(rs[0]['pk'])
    for d,r in zip(ds,rs):
        print(d,'dz',np.array(r['zs'])-z0,'dpk',np.array(r['pk'])-k0)
