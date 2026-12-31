import mpmath as mp
mp.mp.dps = 30
def G(z):
    q = mp.sqrt(-mp.expm1(-2*z))
    return (q/mp.agm(1, q))**2
I = mp.quad(lambda z: z*(1/G(z)**2 - 1), [0, mp.mpf('1e-30'), mp.mpf('1e-12'), mp.mpf('1e-6'), mp.mpf('1e-3'), 0.1, 1, 3, 10, 40])
print("I3", mp.nstr(I, 12), "8 I3 / 2 pi", mp.nstr(8*I/(2*mp.pi), 12))
for k, w, res in ((20, 7.962646, 0.028), (50, 11.438, 0.023), (100, 15.415, 0.018), (125, 17.028, 0.0166)):
    print(k, "term", mp.nstr(8*I/(2*mp.pi*w), 6), "residual seen", res)
