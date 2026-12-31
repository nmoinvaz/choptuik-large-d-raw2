import sys, math, csv
import numpy as np, mpmath as mp
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
import mode_rule as R
_law = R.law_row
R.law_row = lambda k: {'omega': '17.027586716613129', 'k': '0.032775149585290', 'half_mean_F2': '282.441318'} if k == 125 else _law(k)
ks = [int(x) for x in sys.argv[1].split(",")]
show_nu = sys.argv[2] == "nu"
for k in ks:
    r = R.law_row(k)
    w = float(r["omega"]); th0 = math.atanh(float(r["k"]))
    G = lambda t: R.Closed.G(t).real
    h = 1e-6 * th0
    L2c = w*w*(G(th0+h)-G(th0-h))/(2*h)/4
    Phi = math.pi*L2c + w*math.log(2*th0/w**2) + float(mp.im(mp.loggamma(1+1j*w)))
    a = 8*th0/w
    L = 5.0
    for _ in range(60):
        z = math.pi**2*a/(2*L*L); L = math.log(8/z)
    lead = Phi/(2*math.pi) - 0.125 + 1/(24*math.pi*w)
    pred = lead + math.pi**2/(4*L*L)
    out = f"k {k} omega {w:.3f} L2c {L2c:.4f} L2state {float(r['half_mean_F2']):.4f} k-Phi/2pi {k-Phi/(2*math.pi):.4f} L {L:.3f} leading {k-lead:.4f} with-inner c {k-pred:.4f}"
    if show_nu:
        C = R.Closed(k); ch = R.Chain(C, 1j*C.w); nu = ch.nu(1j*C.w)
        out += f"  true c {k+nu.real:.4f} diff(true -nu - pred) {-nu.real-pred:+.4f}"
    print(out, flush=True)

def far(k):
    """Im of [int_inf^{y1} (F - F1) dy + int_{-i w/8}^{y1} F1 dy] / 2 pi: what the far turning point adds to -nu"""
    C = R.Closed(k); ch = R.Chain(C, 1j*C.w)
    w = C.w; G0 = 1/C.cinf.real**2; y1 = ch.t1*C.beta; lam = 1j*w
    G = lambda y: C.C(y/C.beta)*G0
    x, wt = np.polynomial.legendre.leggauss(600)
    # horizontal ray y = y1 + s^2 (the square-root end at y1 is smooth in s)
    S = math.sqrt(14.0)
    s = (x+1)*S/2; ds = wt*S/2
    y = y1 + s*s; dy = 2*s*ds
    def cont(v, far_value):
        out = np.empty_like(v); prev = far_value
        for i in range(len(v)-1, -1, -1):
            z = v[i]
            if abs(z - prev) > abs(z + prev): z = -z
            out[i] = prev = z
        return out
    r1 = cont(np.sqrt(1 - 8j*y/w), np.sqrt(1 - 8j*y[-1]/w))
    g = G(y)
    r = cont(np.sqrt(g*(g - 8j*y/w)), np.sqrt(g[-1]*(g[-1]-8j*y[-1]/w)))
    I1 = -np.sum(w*w/(4*y*y)*(r - r1)*dy)
    y0 = -1j*w/8
    s = (x+1)/2; ds = wt/2
    y = y0 + (y1-y0)*(1-(1-s)**1)
    v = np.sqrt(1 - 8j*(y0 + (y1-y0)*s*s)/w)
    y = y0 + (y1-y0)*s*s
    rv = np.empty_like(v); prev = r1[0]
    for i in range(len(v)-1, -1, -1):
        z = v[i]
        if abs(z-prev) > abs(z+prev): z = -z
        rv[i] = prev = z
    I2 = np.sum(w*w/(4*y*y)*rv*(y1-y0)*2*s*ds)
    return (I1+I2).imag/(2*math.pi), y1

if len(sys.argv) > 3:
    for k in ks:
        f, y1 = far(k)
        print(f"k {k} far-point term {f:+.4f}  y1 {complex(y1):.3f}")

def near(k):
    """Im int_{y2}^{inf} (F - F1) dy / 2 pi along y2 -> -i theta0 -> theta0 -> large"""
    C = R.Closed(k); ch = R.Chain(C, 1j*C.w)
    w = C.w; G0 = 1/C.cinf.real**2; th0 = C.th0; y2 = ch.t2*C.beta
    G = lambda y: C.C(y/C.beta)*G0
    x, wt = np.polynomial.legendre.leggauss(400)
    pts = [y2, y2 - 0.5j*th0, -1j*th0, th0 - 0.5j*th0, 2*th0, 0.3, 1.0, 3.0, 8.0, 20.0]
    total = 0; prev_r = None; prev_r1 = None; rs = []
    Y, DY = [], []
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        s = (x+1)/2; ds = wt/2
        if i == 0:
            y = p + (q-p)*s*s; dy = (q-p)*2*s*ds
        else:
            y = p + (q-p)*s; dy = (q-p)*ds
        Y.append(y); DY.append(dy)
    y = np.concatenate(Y); dy = np.concatenate(DY)
    g = G(y)
    a = 8j*y/w
    def cont(v, last):
        out = np.empty_like(v); prev = last
        for i in range(len(v)-1, -1, -1):
            z = v[i]
            if abs(z - prev) > abs(z + prev): z = -z
            out[i] = prev = z
        return out
    r = cont(np.sqrt(g*(g - a)), np.sqrt(g[-1]*(g[-1]-a[-1])))
    r1 = cont(np.sqrt(1 - a), np.sqrt(1 - a[-1]))
    J = np.sum(w*w/(4*y*y)*(r - r1 - (g - 1))*dy)
    z2 = y2 + th0
    zs = (x+1)/2*z2
    gz = C.C((zs - th0)/C.beta)*G0
    low = np.sum(gz/(zs - th0)**2*wt/2)*z2
    total = J - w*w/4*low + 1j*w*np.log(1 - z2/th0) - 2*y2
    return float(total.imag/(2*math.pi))

if len(sys.argv) > 4:
    for k in ks:
        r = R.law_row(k); w = float(r["omega"]); th0 = math.atanh(float(r["k"]))
        L = 5.0
        for _ in range(60):
            L = math.log(8/(math.pi**2*8*th0/w/(2*L*L)))
        n = near(k)
        print(f"k {k} near {n:+.4f}  pi^2/4L^2 {math.pi**2/(4*L*L):+.4f}  0.601/omega {0.60099/w:+.4f}  near - both {n - math.pi**2/(4*L*L) - 0.60099/w:+.4f}")
