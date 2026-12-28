import sys; path=sys.argv[1]; l=int(sys.argv[2]); par=sys.argv[3]; cfgs=sys.argv[4]; beta=sys.argv[5]; sys.argv=['x','--beta='+beta,'--shifts=0.5;-0.1+0.5j;-0.3+1.2j;-0.2+2j','--nev=20']
sys.path.insert(0,'~/wgridmodes/solver/inner_conv')
import numpy as np, mode_scalar_grid as g
res={}
for cfg in cfgs.split(','):
    Nx,M=map(int,cfg.split(':')); B,S=g.case(path,l,Nx,M,par); cs=g.candidates(S,tol=3e-3); res[cfg]=[(x[0],max(x[1].values())) for x in cs if x[3] and x[0].real>-1.5 and x[0].imag>=-1e-9]
    print(cfg,'physical with Re>-1.5, Im>=0 (omega=%.4f):'%B.bg_w,' '.join('%+.4f%+.4fi'%(z.real,z.imag) for z,c in res[cfg]),flush=True)
