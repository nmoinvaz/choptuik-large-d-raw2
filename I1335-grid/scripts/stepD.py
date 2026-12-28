# continue a dss.py state to other D by Newton steps (structured Jacobian): stepD.py STATE OUTDIR D1,D2,...
import sys, json, csv, time, numpy as np
sys.path.insert(0, '~/wgridmodes/solver')
from dss_colloc import load_state, solvers
src, outdir, Ds = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split(',')]
zh, meta = load_state(src)
rows = [r for r in csv.DictReader(open('~/wgridmodes/hp/data/solutions_all_D.csv')) if r['solution'] == '1']
Dd = sorted({float(r['D']): float(r['Delta']) for r in rows if r['best'] == '1'}.items())
for D in Ds:
    t0 = time.time(); m = dict(meta); m['D'] = D; sm, _ = solvers(m)
    z = zh.copy(); z[-1] = np.interp(D, [a for a, b in Dd], [b for a, b in Dd])
    z, nF, ok = sm.newton(z, tol=1e-9, maxit=8, verbose=True)
    Dcsv = [b for a, b in Dd if abs(a - D) < 1e-9]
    print(f'D {D}: |F| {nF:.2e} ok {ok} Delta {z[-1]:.12f}' + (f' csv {Dcsv[0]:.12f}' if Dcsv else ''), f'{time.time()-t0:.0f} s', flush=True)
    if ok:
        np.savez(f'{outdir}/state_D{D:g}.npz', zh=z, zl=np.zeros_like(z), meta=json.dumps(m)); zh, meta = z, m
