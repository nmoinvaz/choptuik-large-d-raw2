import sys, numpy as np
from numpy.polynomial import Polynomial as P

def geg(k, a):
    c = [P([1.0]), P([0, 2*a])]
    for j in range(2, k+1):
        c.append((P([0, 2*(j+a-1)])*c[j-1] - (j+2*a-2)*c[j-2]) / j)
    return c[k]

def consts(n, l):
    a = 0.5*(n-1); C = geg(l, a); C = C / C(1.0)
    y = P([0, 1]); S = 1 - y*y
    h = C.deriv(); h = h / h(1.0)
    g = C.deriv(2); g = g / g(1.0)
    c1 = (2*S*g.deriv() - 2*(n+2)*y*g); c1 = c1(0.3)/h(0.3)
    c2 = h.deriv()(0.3)/g(0.3)
    k = n - 2
    pot = k/(4*n) * (4*(n+1)*g + 2*(n+4)*y*g.deriv() - 2*S*g.deriv(2))
    c3 = pot(0.3)/g(0.3)
    return c1, c2, c3

def lag(x, t):
    w = np.ones(len(x))
    for j in range(len(x)):
        for m in range(len(x)):
            if m != j: w[j] *= (t - x[m])/(x[j] - x[m])
    return w

def dlag(x, i):
    n = len(x); d = np.zeros(n)
    for j in range(n):
        if j == i: d[j] = sum(1/(x[i]-x[m]) for m in range(n) if m != i)
        else:
            num = den = 1.0
            for m in range(n):
                if m != j:
                    den *= x[j]-x[m]
                    if m != i: num *= x[i]-x[m]
            d[j] = num/den
    return d

def legendre01(n):
    x, w = np.polynomial.legendre.leggauss(n); return 0.5*(x+1), 0.5*w

def power_weights(t, a):
    k = len(t)
    V = np.array([[tt**p for tt in t] for p in range(k)])
    m = np.array([1/(a+p+1) for p in range(k)])
    return np.linalg.solve(V, m)

class Scheme:
    def __init__(self, n=2.0, fd=5, fdbias=0, st=6, stbias=0, q=3, q0=5, ko=0.5, koorder=6):
        self.__dict__.update(locals()); del self.__dict__['self']
    def deriv(self, r):
        m = len(r); D = np.zeros((m, m)); w = self.fd
        for i in range(m):
            s = min(max(i - w//2 - self.fdbias, 0), m - w)
            D[i, s:s+w] = dlag(r[s:s+w], i - s)
        return D
    def points(self, r, a):
        "quadrature: interpolation matrix, point radii, cumulative weights with r^a"
        m = len(r); rq = []; rows = []; cell = []; wq = []
        st = self.st
        for c in range(m-1):
            h = r[c+1]-r[c]
            count = self.q0 if c == 0 else self.q
            xg, wg = legendre01(count)
            pw = power_weights(xg, a) if c == 0 else None
            s = min(max(c - (st//2 - 1) - self.stbias, 0), m - st)
            for k in range(count):
                t = r[c] + h*xg[k]
                row = np.zeros(m); row[s:s+st] = lag(r[s:s+st], t)
                rows.append(row); rq.append(t); cell.append(c)
                wq.append(h**(a+1)*pw[k] if c == 0 else h*wg[k]*t**a)
        W = np.zeros((m, len(rq)))
        for j, c in enumerate(cell):
            W[c+1:, j] = wq[j]
        return np.array(rows), np.array(rq), W
    def diss(self, r):
        m = len(r); K = np.zeros((m, m))
        if self.ko == 0: return K
        C = {4: [-1, 4, -6, 4, -1], 6: [1, -6, 15, -20, 15, -6, 1]}[self.koorder]
        w = len(C)
        for i in range(1, m):
            s = min(max(i - w//2, 0), m - w)
            h = 0.5*(r[i+1]-r[i-1]) if i+1 < m else r[i]-r[i-1]
            K[i, s:s+w] = np.array(C)*self.ko/(2**(w-1)*h)
        return K

def A_psi(sc, r, l):
    n = sc.n; lam = l*(l+n-1); m = len(r); D = sc.deriv(r)
    I, rq, W = sc.points(r, 0.5*n)
    src = np.diag(n/(4*rq)) @ I @ D - np.diag(lam/(2*rq**2)) @ I
    A = W @ src
    A[1:] /= r[1:, None]**(0.5*n)
    A[0] = 0.5*D[0] if l == 0 else 0
    return A + sc.diss(r)

def A_f(sc, r, l):
    n = sc.n; m = len(r); D = sc.deriv(r)
    c1, c2, c3 = consts(n, l)
    I, rq, Wn = sc.points(r, n)
    Q = Wn @ (np.diag(1/rq*0+1) @ I @ D) * (n-1)*c1
    br = Q.copy(); br[1:] /= r[1:, None]**(n+2)
    k = sc.st
    br[0] = lag(r[1:k+1], 0.0) @ br[1:k+1]
    I0, _, W0 = sc.points(r, 0.0)
    b = W0 @ I0 @ br
    I2, rq2, W2 = sc.points(r, 0.5*n)
    src = np.diag(n/(4*rq2)) @ I2 @ D + np.diag(c3/rq2**2) @ I2 + c2*(I2 @ br/(2*n) + np.diag(1/(2*rq2)) @ I2 @ b)
    A = W2 @ src
    A[1:] /= r[1:, None]**(0.5*n)
    A[0] = 0
    return A + sc.diss(r)

def period(sc, l, field, N=24, h=0.1, cfl=0.5):
    Aop = A_psi if field == 'psi' else A_f
    M = np.eye(N+1)
    r = h*np.arange(N+1.0)
    t = 0.0
    keep = list(range(N+1))
    while t < 2*h - 1e-12:
        if len(r) > 12 and r[1] < 0.5*(r[2]-r[1]):
            r = np.delete(r, 1); M = np.delete(M, 1, axis=0)
        dt = min(cfl*np.diff(r).min(), 2*h - t)
        A0 = Aop(sc, r, l); r1 = r - 0.25*dt; r1[0] = 0
        A1 = Aop(sc, r1, l); r2 = r - 0.5*dt; r2[0] = 0
        A2 = Aop(sc, r2, l)
        k1 = A0 @ M; k2 = A1 @ (M + dt/2*k1); k3 = A1 @ (M + dt/2*k2); k4 = A2 @ (M + dt*k3)
        M = M + dt/6*(k1 + 2*k2 + 2*k3 + k4)
        r = r2; t += dt
    assert len(r) == N, len(r)
    M = M[:, :N]
    if l > 0:
        M[0] = 0
    return M

def growth(sc, l, field, **kw):
    M = period(sc, l, field, **kw)
    w, v = np.linalg.eig(M)
    i = np.abs(w).argmax()
    return abs(w[i]), int(np.abs(v[:, i]).argmax())

def table(sc, **kw):
    out = []
    for field, ls in (('psi', (0, 2, 4, 6, 8)), ('f', (2, 4, 6, 8))):
        for l in ls:
            g, node = growth(sc, l, field, **kw)
            out.append(f'{field}{l} {g:.3g}@{node}')
    return ' | '.join(out)

if __name__ == '__main__':
    kw = dict(a.split('=') for a in sys.argv[1:])
    kw = {k: float(v) if k in ('n', 'ko') else int(v) for k, v in kw.items()}
    print(table(Scheme(**kw)))
