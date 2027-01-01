import sys,time,numpy as np
sys.path.insert(0,'/home/nathan/Source/out-cascade/in/flow')
from ext import *
import dsf
b=Sol(sys.argv[1]); X1=float(sys.argv[2]); N=int(sys.argv[3]); rt=float(sys.argv[4])
f0,H0=b.at(0.); f=flow(b.n,X1,1.5,N); H=f0.g.interp(H0,f.X); print('M',f.M,'X1',f.g.X1,'init interp err',abs(f.g.interp(H,f0.X)-H0).max())
s=0.
for k in range(int(sys.argv[5])):
    t0=time.time(); H,st=f.evolve(H,0.5,rt); s+=.5
    f_s,Hs=b.at(s); d=abs(f_s.g.interp(Hs,f.X)-H).max()
    print('s %.2f dev %.2e steps %d %.1fs'%(s,d,len(st),time.time()-t0),flush=True)
