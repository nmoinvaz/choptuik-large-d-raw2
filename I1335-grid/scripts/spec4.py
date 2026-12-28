import sys; path=sys.argv[1]; par=sys.argv[2]; cfgs=sys.argv[3]; seed=sys.argv[4]; sys.argv=['x','--beta=0.1','--shifts='+seed,'--nev=12']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
z_seed=complex(seed.split(';')[0])
for cfg in cfgs.split(','):
    Nx,M=map(int,cfg.split(':')); B,S=g.case(path,2,Nx,M,par); cs=g.candidates(S,tol=1e9)
    near=sorted([(abs(x[0]-z_seed),x[0],max(x[1].values())) for x in cs],key=lambda a:a[0])[:5]
    print(cfg,par,'nearest 5 to seed',seed.split(';')[0],':',' | '.join('%+.4f%+.4fi (c %.0e)'%(z.real,z.imag,c) for d,z,c in near),flush=True)
