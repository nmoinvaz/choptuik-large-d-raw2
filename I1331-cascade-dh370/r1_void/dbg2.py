from proto import *
b=Sol(sys.argv[1]); eps=1e-3; a=float(sys.argv[2]); w,V=modes(b); f0,H0=b.at(0.)
H=H0+eps*(math.cos(a)*V[:,0].real+math.sin(a)*V[:,1].real); e=Evo(b.n,f0,H); e.run(4.08)
print('s',e.s,'M',e.f.M,'X1',e.f.g.X1,'core',e.f.core(e.H),'H0',e.H[0])
H=e.H.copy(); f=e.f
e.regrid(); print('after regrid M',e.f.M,'X1',e.f.g.X1,'H0',e.H[0],'maxH',abs(e.H).max())
for ds in (.02,.01,.005):
    for rt in (1e-9,1e-11):
        try: y,du,dt,ns=evolve_aug(e.f,e.H,e.s,ds,rt); print(ds,rt,'ok',ns,np.isfinite(y).all(),y[0])
        except RuntimeError as x: print(ds,rt,'fail')
