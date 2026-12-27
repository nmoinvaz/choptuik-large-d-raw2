import sys,time
sys.path.insert(0,'~/wwinding/solver/inner_conv')
import numpy as np, conv
t0=time.time()
s=conv.Conv(3,30,0.06); M,A,w,H=conv.ZEROS["first"]; x=s.newton(s.forward(A,w*conv.W0,H))[0]
print("M3",time.time()-t0,flush=True)
for M,J,e in ((7,32,0.0),(9,34,1/998)):
    t=conv.Conv(M,J,0.05,e); x,r,st=t.newton(t.lift(s,x)); s=t; print(M,J,e,r,2*np.pi/x[s.n],time.time()-t0,flush=True)
np.savez('~/scratch_w/st.npz',M=s.M,J=s.J,rho=s.rho,e=s.e,x=x)
