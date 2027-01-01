import sys, time, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A, gmpy2, one_strength as OS
gmpy2.get_context().precision = OS.PREC
R = np.load('refs/s1_J160.npz')
S = R['S1']
for J in (160,):
    t = time.time()
    fd = A.DDFlow(J, cache='cache_probe')
    print('ddgrid J', J, '%.1fs' % (time.time() - t), 'dt', fd.dt)
    for name, f in (('float', A.Flow(J)), ('dd', fd)):
        t = time.time()
        F = f.load(S, gmpy2.mpfr(0) if name == 'dd' else 0.0)
        r = A.evolve(f, F, 0.55, stop_at=1, always=True)
        print(name, r['why'], 'one half period of solution 1: %.1f s' % (time.time() - t), 'u', r['zeros'][0]['u'], flush=True)
