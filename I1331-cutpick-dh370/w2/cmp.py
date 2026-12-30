import sys,time; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter')
import numpy as np, one_strength as O
cfg=dict(J=int(sys.argv[2]),floor=1,end=int(sys.argv[1]),**{'in':'in/cone','cache':'cache'}); cone=O.load_cone('cone_s1_c_2_ray.json')
O.INDIR[0]='in/cone'
out={}
for dd in (0,1):
    cfg['dd']=dd; t=time.time()
    r=O.job(('s1_c_2.txt',0.0 if not dd else '0',cfg,cone,False))[1]; out[dd]=r
    print('dd',dd,'steps',r['n'],'time %.1f'%(time.time()-t),'ms/step %.2f'%(1e3*(time.time()-t)/r['n']))
a,b=out[0],out[1]
print('zs diff',np.array(a['zs'])-np.array(b['zs']))
print('pk diff',np.array(a['pk'])-np.array(b['pk']))
