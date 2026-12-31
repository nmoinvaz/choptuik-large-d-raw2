import glob, numpy as np, re
for f in sorted(glob.glob('bg/r1/*.npz'), key=lambda f:(f.split('s')[1][0] if 's' in f else '', float(re.search(r'_(\d\.\d+)_nq',f)[1]))):
    z=np.load(f); F=z['F']; m=F.shape[2]//2; a=F[2][:,:m]; mu=float(z['mu'])
    g=np.fft.rfft(a,axis=1)/m; amp=np.abs(g).max(0)
    u=np.cos(np.pi*np.arange(a.shape[0])/(a.shape[0]-1)); C=np.polynomial.chebyshev.chebvander(u,a.shape[0]-1); cf=np.linalg.solve(C,a)
    tail=np.abs(cf).max(1); nc=max(np.flatnonzero(tail>1e-11*tail.max()))+1
    print(f'{f:42s} M {m:3d} mu {mu:.8f} ncheb(1e-11) {nc:3d}  harmonics ' + ' '.join(f'{v:.1e}' for v in amp[:9]) + f'  last {amp[-5:].max():.1e}  phase k1 {np.angle(g[0,1]):+.3f} k2 {np.angle(g[0,2]):+.3f} at cone {np.angle(g[-1,1]):+.3f}')
