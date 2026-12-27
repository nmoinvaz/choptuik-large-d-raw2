import numpy as np, time, sys
from proto2 import *
rng=np.random.default_rng(0)
for n,B,rad in [(288,24*600,[8,4,9]),(288,24*600,[16,18]),(288,24*600,[12,24]),(600,24*288,[8,75]),(600,24*288,[6,10,10]),(600,24*288,[24,25]),(600,24*288,[8,5,15]),(640,24*288,[8,8,10]),(576,24*288,[8,8,9]),(576,24*288,[4,16,9]),(512,24*288,[8,8,8]),(512,24*288,[16,32])]:
    Z=rng.standard_normal((2,n,B)); dft_axis(Z,rad,-1)
    t=time.time(); Y=dft_axis(Z,rad,-1); t1=time.time()-t
    x=Z[0]+1j*Z[1]; t=time.time(); R=np.fft.fft(x,axis=0); t2=time.time()-t
    print(n,B,rad,"own %.3f numpy %.3f ratio %.1f"%(t1,t2,t1/t2), "err %.2e"%(np.linalg.norm(Y[0]+1j*Y[1]-R)/np.linalg.norm(R)))
