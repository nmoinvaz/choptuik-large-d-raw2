import cProfile,pstats,sys
from log_colloc import *
s=Log("8",41,64,"1.3","0.0148","1"); x=start(s,sys.argv[1]); s.res(x,True)
p=cProfile.Profile(); p.enable(); s.newton(x,1,1e-9,show=True); p.disable()
pstats.Stats(p).sort_stats("tottime").print_stats(22)
