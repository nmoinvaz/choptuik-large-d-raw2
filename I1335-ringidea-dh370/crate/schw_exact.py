import sys, mpmath as mp
mp.mp.dps=60
def exact(n,r0,rexit,psi):
    g=lambda r:1-r**(1-n)
    b=r0*mp.sin(psi)/mp.sqrt(g(r0))
    f=lambda r:1/b**2-g(r)/r**2
    rt=mp.findroot(f,(2.0*1.0 if True else 1.5), solver='anderson') if False else None
    # turning point: largest root of f below r0
    rr=mp.findroot(f,(1.01+ (r0-1.01)*0.3, r0*0.999)) if False else None
    import numpy as np
    lo=1.0001; 
    # bracket scan
    xs=[lo+(r0-lo)*i/4000 for i in range(4001)]
    rt=None
    for x0,x1 in zip(xs[:-1],xs[1:]):
        if f(x0)*f(x1)<0: rt=mp.findroot(f,(x0,x1),solver='anderson')
    # substitute r = rt/(1-s^2) to remove sqrt singularity: use quad with variable u: r = rt + t^2
    I=lambda ra: mp.quad(lambda t: 2*t/(( (rt+t*t)**2)*mp.sqrt(f(rt+t*t))), [mp.mpf(10)**-25, mp.sqrt(ra-rt)])
    return I(r0)+I(rexit)
for psi in map(float,sys.argv[1:]):
    print(psi, mp.nstr(exact(2,3,100,psi),17))
