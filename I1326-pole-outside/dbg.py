import numpy as np,inward as I
from evol import *
gf,pf,H=I.cone_data(1,8); per=100; span=3.2*H; L=np.arange(0,span,1./per); tau=span-L; r=np.exp(-tau); h=pf(tau)+gf(tau)/np.sqrt(2); r=np.r_[0,r]; h=np.r_[pf([span])[0],h]; u=0
for it in range(3000):
    ph,g,gb=aux(r,h); ds=np.diff(r[1:])/gb[2:]; du=0.8*ds.min()
    if it%100==0: print(it,len(r),'u %.3e r1 %.3e dr %.3e du %.3e argmin %d gmax %.2f 2m/r %.3f phi0 %.4f'%(u,r[1],r[2]-r[1],du,ds.argmin(),g.max(),(1-gb/g).max(),ph[0]))
    r,h,_=step(r,h,du); u+=du
    if len(r)<30: break
