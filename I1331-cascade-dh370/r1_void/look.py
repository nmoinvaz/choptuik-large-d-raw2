from proto import *
b=Sol(sys.argv[1]); eps=float(sys.argv[2]); a=float(sys.argv[3]); smax=float(sys.argv[4]); w,V=modes(b); f0,H0=b.at(0.)
H=H0+eps*(math.cos(a)*V[:,0].real+math.sin(a)*V[:,1].real); e=Evo(b.n,f0,H); t=time.time(); r=e.run(smax); print(r,e.s,'%.1fs'%(time.time()-t))
R=np.array(e.rec); step=int(sys.argv[5])
for x in R[::step]: print('s %.2f u %.6e tau %.6e H0 %.4f g %.3f core %.4f M %d'%tuple(x))
