"the linear model with the r-derivatives integrated by parts (n = 2 only)"
import sys, numpy as np
import lin
from lin import consts, lag, Scheme

def A_psi(sc, r, l):
    n = sc.n; assert n == 2; lam = l*(l+n-1); m = len(r)
    I, rq, W = sc.points(r, 0.0)
    A = np.zeros((m, m))
    A[1:] = -(W[1:] @ (np.diag(lam/(2*rq**2)) @ I)*rq.mean()**0) / r[1:, None]
    I1, rq1, W1 = sc.points(r, 0.0)
    A[1:] = -(W1[1:] @ np.diag(lam/(2*rq1)) @ I1) / r[1:, None]
    A[1:] += np.diag(1/(2*r[1:])) @ np.eye(m)[1:]
    if l == 0: A[0] = 0.5*sc.deriv(r)[0]
    return A + sc.diss(r)

def A_f(sc, r, l):
    n = sc.n; assert n == 2; m = len(r)
    c1, c2, c3 = consts(n, l)
    I, rq, W = sc.points(r, 0.0)
    # Q_b = c1 (r^2 f - 2 int r f), b_r = Q_b / r^4
    Q = np.diag(r**2) - 2*W @ np.diag(rq) @ I
    br = c1*Q; br[1:] /= r[1:, None]**4
    k = sc.st
    br[0] = lag(r[1:k+1], 0.0) @ br[1:k+1]
    b = W @ I @ br
    # Q_f = f/2 + c2 (r b / 4 + int b / 4)
    A = 0.5*np.eye(m) + c2*(np.diag(r/4) @ b + W @ I @ b/4)
    A[1:] /= r[1:, None]
    A[0] = 0
    return A + sc.diss(r)

lin.A_psi = A_psi; lin.A_f = A_f
if __name__ == '__main__':
    kw = dict(a.split('=') for a in sys.argv[1:])
    kw = {k: float(v) if k in ('n', 'ko') else int(v) for k, v in kw.items()}
    print(lin.table(Scheme(**kw)))
