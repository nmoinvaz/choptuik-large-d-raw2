import sys; sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exmat/solver/rt'); sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/exmat/solver/proof')
import numpy as np, cone_matrix as cm, cone_cert_linear as cl
tg=cm.tangent_class()(sys.argv[1],sys.argv[2],0.22,int(sys.argv[3]))
w=tg.T/280; t0=275*w; tg.cut=float(sys.argv[4])
for times in (8,14,20,28):
    u=np.cos((2*np.arange(times)+1)*np.pi/(2*times))
    Bs=np.array([tg.DN(tg.data(t0+w/2*(1+v))) for v in u]); bu=cl.interp_matrix_poly(Bs,u)
    est=0
    for ux in (-0.93,-0.31,0.12,0.77):
        Bx=tg.DN(tg.data(t0+w/2*(1+ux))); est=max(est,np.abs(Bx-np.polynomial.polynomial.polyval(ux,bu)).sum(0).max())
    print(times, 'est',est,'colsum B',np.abs(Bs[0]).sum(0).max(),flush=True)
