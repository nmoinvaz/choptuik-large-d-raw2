import sys; sys.path[:0]=["/Users/nathan/Source/out-1326math/tool16"]
import numpy as np, log_chain as ch, log_colloc as lc, log_inputs as li, time
s,q,x=li.system(sys.argv[1]); g=np.random.default_rng(7); z=li.smooth(s,g); r0=lc.quad(g.normal(size=s.size+1))
for weak in (1e-2,0.1,0.5):
    ch.WEAK=weak; t=time.time(); F,f,Jq=li.factor(s,q,x)
    for name,v in (("smooth",z),("random",r0)):
        b=(Jq@v[:,None])[:,0]; y=F.once(b); print(len(F.Z[1][0]), "columns", f"WEAK {weak:.0e} {name}: |J z| {b.max():.0e}; error after 0, 1, 2.. sweeps", end=" ")
        for n in range(6): e=y-v; r=b-(Jq@y[:,None])[:,0]; d=F.once(r); print(f"{e.max():.0e} (told {d.max():.0e}, residual {r.max():.0e})", end="  "); y=y+d
        print(flush=True)
