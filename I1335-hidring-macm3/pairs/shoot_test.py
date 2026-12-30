import sys,time; sys.argv=["ring_map.py","x"]; sys.path.insert(0,".")
import numpy as np, ring_map as R, light_rays as lr, light_rays_higher as H
S=H.rt_state_class(lr); bg=S("/Users/nathan/Source/out-hidring/pairs/s/s2_3.1975_nq200.npz"); hi=S("/Users/nathan/Source/out-hidring/pairs/s/s2_3.2975_nq200.npz")
t=time.time(); Z=R.orbit(bg,0.381574168,-3.97664732,16); g=R.shoot(bg,Z); print("same state", None if g is None else (round(g[1],6),round(g[3],4),round(g[4],3),g[5]), round(time.time()-t,1),"s")
t=time.time(); Z=R.orbit(hi,0.383341694,-2.91613603,16); g=R.shoot(bg,Z); print("from 3.2975", None if g is None else (round(g[1],6),round(g[3],4),round(g[4],3),g[5]), round(time.time()-t,1),"s")
