import numpy as np
h=2.211867405921906e-3
# radius (3x variation) at right end, top; left end assumed equal to top (not piloted)
R={3:(2.369e-5,5.031e-5),2:(3.064e-5,5.711e-5)}
for rho,(rr,rt) in R.items():
    a=h*(rho+1/rho)/2; b=h*(rho-1/rho)/2
    t=np.linspace(0,np.pi,20001); x=a*np.cos(t); y=b*np.sin(t)
    ds=np.hypot(np.diff(x),np.diff(y)); tm=(t[1:]+t[:-1])/2
    # radius: right end at t=0, top at t=pi/2, left end assumed top radius
    r=np.where(tm<np.pi/2, rr+(rt-rr)*np.sin(tm), rt)
    n=(ds/(2*r*0.9)).sum()
    print(f"rho {rho}: half boundary {ds.sum():.4e}, discs {n:.0f}, hours at 14.8 min {n*14.8/60:.1f} (4 at once: {n*14.8/60/4:.1f} wall)")
