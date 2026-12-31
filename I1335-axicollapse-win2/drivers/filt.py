"growth of the plain scheme when degree l is held at zero at the nodes i < i0"
import numpy as np
import lin
def growth(sc, l, field, i0, N=32, h=0.1, cfl=0.5):
    Aop = lin.A_psi if field == 'psi' else lin.A_f
    M = np.eye(N+1); r = h*np.arange(N+1.0); t = 0.0
    def filt(X):
        if l > 0: X[:i0] = 0
        return X
    M = filt(M)
    while t < 2*h - 1e-12:
        if len(r) > 12 and r[1] < 0.5*(r[2]-r[1]):
            r = np.delete(r, 1); M = filt(np.delete(M, 1, axis=0))
        dt = min(cfl*np.diff(r).min(), 2*h - t)
        A = lambda rr: filt(Aop(sc, rr, l))
        r1 = r - 0.25*dt; r1[0] = 0; r2 = r - 0.5*dt; r2[0] = 0
        k1 = A(r) @ M; A1 = A(r1); k2 = A1 @ (M + dt/2*k1); k3 = A1 @ (M + dt/2*k2); k4 = A(r2) @ (M + dt*k3)
        M = filt(M + dt/6*(k1 + 2*k2 + 2*k3 + k4)); r = r2; t += dt
    w, v = np.linalg.eig(M[:, :N])
    i = np.abs(w).argmax()
    return abs(w[i]), int(np.abs(v[:, i]).argmax())
if __name__ == '__main__':
    import sys
    cfl = float(sys.argv[1])
    sc = lin.Scheme()
    for field, l in (('psi',2),('psi',4),('psi',6),('psi',8),('f',2),('f',4),('f',6),('f',8)):
        out = []
        for i0 in (1,2,3,4,5,6,8,11,15):
            g, node = growth(sc, l, field, i0, cfl=cfl)
            out.append(f'{i0}: {g:.3g}@{node}')
        print(field, l, ' | '.join(out))
