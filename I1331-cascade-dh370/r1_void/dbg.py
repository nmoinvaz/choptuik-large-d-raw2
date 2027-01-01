from proto import *
b=Sol(sys.argv[1]); eps=1e-3; a=float(sys.argv[2]); w,V=modes(b); f0,H0=b.at(0.)
H=H0+eps*(math.cos(a)*V[:,0].real+math.sin(a)*V[:,1].real); e=Evo(b.n,f0,H); e.run(4.08)
print('s',e.s,'M',e.f.M,'X1',e.f.g.X1,'core',e.f.core(e.H),'max|H|',abs(e.H).max())
f=e.f; H=e.H
for k in range(6):
    e.regrid(); print('regrid M',e.f.M,'X1',e.f.g.X1)
    try:
        y,du,dt,ns=evolve_aug(e.f,e.H,e.s,.005,e.rtol); print('ok',ns,np.isfinite(y).all(),abs(y).max()); e.H=y; e.s+=.005
    except RuntimeError as x: print('fail',x); break
o,p,G,gb=e.f.rhs(e.H,True); print('G max',G.max(),'p max',abs(p).max(),'g1',gb[-1],'min g',(gb/G).min())
print('--- continue')
for k in range(60):
    e.regrid()
    try: y,du,dt,ns=evolve_aug(e.f,e.H,e.s,.02,e.rtol)
    except RuntimeError as x: print('fail',x); break
    e.H=y; e.s+=.02; o,p,G,gb=e.f.rhs(e.H,True)
    print('s %.2f M %d X1 %.3f steps %d H0 %.4f |H|max %.3f pmax %.3f g1 %.4f ming %.3f du %.3e'%(e.s,e.f.M,e.f.g.X1,ns,e.H[0],abs(e.H).max(),abs(p).max(),gb[-1],(gb/G).min(),du))
    if not np.isfinite(e.H).all(): break
