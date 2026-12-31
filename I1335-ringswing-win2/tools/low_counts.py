import sys, math, glob, os, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

BG = 'D:/choptuik-ringswing-out/bg/low'
for f in sorted(glob.glob(BG + '/s*.npz')):
    k = int(os.path.basename(f)[1])
    m = {1: 1, 2: 2, 3: 3}[k]
    z = np.load(f); F = z['F']; mh = F.shape[2] // 2; a = F[2][:, :mh]
    g = np.fft.rfft(a, axis=1) / mh; G = np.zeros((a.shape[0], R.NH), complex); n = min(R.NH, mh // 2); G[:, :n] = g[:, :n]
    D = float(z['n']) + 2; mu = float(z['mu'])
    out = []
    for fam in ('ham', 'inv2'):
        r = R.center(R.Ham(mu, G, fam))
        out.append((r['omega'], r['x']) if r else (float('nan'), float('nan')))
    full = R.Ham(mu, G, 'ham'); r = R.center(full)
    d = float('nan')
    if r:
        H = full.harmonics(r['x'], r['p'], 2 * m + 2); nf = R.normal_form(r['A'], r['K'], H, m); d = R.shift(nf['kappa'], nf['F'])
        print(f'sol {k} D {D:.6f}: n ham {out[0][0]:.4f} (x {out[0][1]:.4f})  inv2 {out[1][0]:.4f}   m {m}: kappa {nf["kappa"]:.3f} F {nf["F"]:.4g} delta {d:.4f}  n-m-delta {out[0][0] - m - d:+.4f}', flush=True)
    else:
        print(f'sol {k} D {D:.6f}: no ring', flush=True)
