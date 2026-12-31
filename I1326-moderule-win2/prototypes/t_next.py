# averaged tones with c0 from the D = infinity recursion on closed-form data: t_next.py SOLUTION J M [prec]
import math, sys, time, csv
import numpy as np
sys.argv, ARGS = sys.argv[:1], sys.argv[1:]
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
sys.path.insert(0, 'D:/choptuik-moderule/solver/inner_conv')
import mode_tones as T
import flint
from flint import acb, acb_poly, arb
import limit_center as LC
k, J, M = int(ARGS[0]), int(ARGS[1]), int(ARGS[2])
flint.ctx.prec = int(ARGS[3]) if len(ARGS) > 3 else 600
ST = 'D:/choptuik-moderule-out/in/I1326-tones-dh170/states/'
st = T.State(ST + (f'n{k}_m81.txt' if k == 20 else f'n{k}.txt'))
row = next(r for r in csv.DictReader(open('D:/choptuik-moderule/solver/inner_conv/data/ladder_law_states.csv')) if int(r['solution']) == k)
w, th0 = st.w, arb(row['k']).atanh()
L = M + 1
def mul(p, q):
    return T.mul_slice(p * q, L)
def poly(co):
    return acb_poly(co)
def harm(Y):
    """acb_poly of the odd harmonics {m: value}, m > 0, real field"""
    co = [acb(0)] * (2 * L + 1)
    for m, v in Y.items():
        co[L + m] = v
        co[L - m] = v.conjugate()
    return acb_poly(co)
def coeffs(p):
    c = p.coeffs()
    return c + [acb(0)] * (2 * L + 1 - len(c))
def times_imw(p, om, add):
    c = coeffs(p)
    return acb_poly([c[i] * acb(add, (i - L) * om) for i in range(2 * L + 1)])
def div_imw(p, om, add):
    c = coeffs(p)
    return acb_poly([c[i] / acb(add, (i - L) * om) for i in range(2 * L + 1)])
def evolve(Y0, om, a):
    """c0(v) from y(0, theta) by the recursion of conv_v's equations at e = 0"""
    zero = acb_poly([0])
    one = [acb(0)] * (2 * L + 1); one[L] = acb(1)
    Y, Z, R, E, c = [Y0], [], [], [], [acb_poly(one)]
    for j in range(J + 1):
        Ej = zero
        for i in range(j + 1):
            Ej += mul(Y[i], Y[j - i])
        E.append(Ej * (arb(1) / 2))
        z = times_imw(Y[j], om, 1 + 2 * j)
        if j:
            z -= Y[j - 1] * (2 * (j - 1))
            for i in range(1, j + 1):
                z -= mul(c[i], Z[j - i])
        Z.append(z)
        r = times_imw(z, om, 2 + 2 * j)
        if j:
            r -= Z[j - 1] * (2 * (j - 1))
            for i in range(1, j + 1):
                r -= mul(c[i], R[j - i])
        R.append(r)
        EY = zero
        for i in range(j + 1):
            EY += mul(E[i], Y[j - i])
        y = (r - EY) * (a / 2) + Y[j] * (2 * j)
        if j:
            y -= Y[j - 1] * (j - 1)
        Y.append(y * (arb(1) / (j + 1)))
        g = zero
        for i in range(j + 1):
            g += mul(c[i], E[j - i])
        g = g * (a / 2) + c[j] * (2 * j)
        if j > 1:
            g -= c[j - 1] * (j - 1)
        c.append(g * (arb(1) / (j + 1)))
    return [coeffs(p)[L].real for p in c[:J + 1]]
def pendulum_data(om, N=1024):
    _, _, y0, _ = LC.pendulum(float(th0), N)
    f = np.fft.fft(y0) / N
    return harm({m: acb(om) * acb(float(f[m].real), float(f[m].imag)) for m in range(1, M + 1, 2)})
def closed(a, N=512):
    pi = arb.pi()
    def G(t):
        m = acb(-2 * t).exp(); kk = m.elliptic_k()
        return 4 / (pi * pi) * (1 - m) * kk * kk
    g0 = G(th0).real
    beta = w * w * g0 / 2
    r = arb('0.9')
    f = [(G(th0 + beta * a * r * acb(0, 2 * pi * mm / N).exp() / (1 - r * acb(0, 2 * pi * mm / N).exp())) / g0).sqrt() for mm in range(N)]
    roots = [acb(0, -2 * pi * mm / N).exp() for mm in range(N)]
    return [(sum((f[mm] * roots[(j * mm) % N] for mm in range(N)), acb(0)) / (N * r ** j)).real for j in range(J + 1)]
