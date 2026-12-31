import sys, time, csv
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
import mode_rule as R
import flint
from flint import acb, arb
flint.ctx.prec = 600
def zero(lam, c, N, tol=1e-12, steps=40):
    z0 = lam; z1 = lam + acb("0.001","0.001")
    f0 = R.stokes(z0, c, N)[0]; f1 = R.stokes(z1, c, N)[0]
    for i in range(steps):
        z2 = z1 - f1 * (z1 - z0) / (f1 - f0)
        z2 = acb(z2.real.mid(), z2.imag.mid())
        d = float(abs(z2 - z1).mid())
        z0, f0 = z1, f1
        z1 = z2; f1 = R.stokes(z1, c, N)[0]
        if d < tol: return z1, i
    return z1, -1
k = int(sys.argv[1]); N = int(sys.argv[2])
c = R.c_series(k, N)
for r in csv.DictReader(open(sys.argv[3])):
    z = acb(r["lam_re"], r["lam_im"])
    if float(r["lam_im"]) < 0: continue
    t = time.time()
    zz, i = zero(z, c, N)
    print(f"start {float(r['lam_re']):9.5f} {float(r['lam_im']):9.5f}  zero {float(zz.real.mid()):.9f} {float(zz.imag.mid()):.9f}  its {i} {time.time()-t:.0f} s", flush=True)
