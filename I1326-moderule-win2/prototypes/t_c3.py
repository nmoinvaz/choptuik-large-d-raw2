# first order in 1/L of the near-branch-point integral: c3 = 16 L Im(dQ)/pi, dQ = -(2/L)[int_{-i}^{X} x ln x (s'(x) - 1) dx - int_0^{-i} x ln x dx], s = sqrt(x^2 + i x)
import mpmath as mp
mp.mp.dps = 30
def sp(x):
    s = mp.sqrt(x*x + 1j*x)
    if abs(s - (x + 0.5j)) > abs(-s - (x + 0.5j)) and abs(x) > 0.3: s = -s
    return (2*x + 1j)/(2*s)
def run(X):
    f = lambda x: x*mp.log(x)*(sp(x) - 1)
    A = mp.quad(lambda t: f(-1j + t*(1 + 1j))*(1 + 1j), [0, 0.5, 1]) + mp.quad(f, mp.linspace(1, X, 12))
    B = mp.quad(lambda t: (-1j*t)*mp.log(-1j*t)*(-1j), [0, 1])
    return A - B
for X in (50, 500, 5000):
    v = run(X)
    print(X, "Im", mp.nstr(v.imag, 12), "c3", mp.nstr(16*(-2)*v.imag/mp.pi, 12))
