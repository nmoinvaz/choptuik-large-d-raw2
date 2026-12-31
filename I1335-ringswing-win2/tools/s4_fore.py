"""n and delta_m of the averaged ring at each stored state, and fits in ln(D - 3); run: s4_fore.py"""
import sys, glob, os, math, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R

def values(f, ms=(1, 2, 3)):
    z = np.load(f); F = z['F']; mh = F.shape[2] // 2; a = F[2][:, :mh]
    g = np.fft.rfft(a, axis=1) / mh; G = np.zeros((a.shape[0], R.NH), complex); n = min(R.NH, mh // 2); G[:, :n] = g[:, :n]
    D = float(z['n']) + 2; full = R.Ham(float(z['mu']), G, 'ham'); r = R.center(full)
    d = []
    if not r:
        return D, float('nan'), [float('nan')] * len(ms)
    for m in ms:
        nf = R.normal_form(r['A'], r['K'], full.harmonics(r['x'], r['p'], 2 * m + 2), m); d.append(R.shift(nf['kappa'], nf['F']))
    return D, r['omega'], d

for k, bg in ((3, 'bg/r2'), (4, 'bg/s4low')):
    got = {}
    for f in glob.glob(bg + f'/s{k}_*.npz'):
        D = float(np.load(f)['n']) + 2
        if D <= 4.05 and (k == 4 or D >= 3.19):
            v = values(f); got.setdefault(round(v[0], 4), []).append(v)
    print(f'solution {k}')
    for D in sorted(got):
        for D_, n, d in got[D]:
            print(f'  D {D_:.4f}: n {n:.4f}  delta_1..3 ' + ' '.join(f'{x:.4f}' for x in d) + f'   n-1-d {n - 1 - d[0]:+.4f}  n-2-d {n - 2 - d[1]:+.4f}  n-3-d {n - 3 - d[2]:+.4f}', flush=True)
