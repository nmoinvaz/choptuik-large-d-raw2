import sys, os, time
sys.path.insert(0, '/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter')
import near_null as nn
N = int(sys.argv[1]); lo = float(sys.argv[2]); hi = float(sys.argv[3]); tol = float(sys.argv[4]); n = float(sys.argv[5])
os.makedirs('tune', exist_ok=True)
def f(A):
    tag = 'g%g_N%d_%.15f' % (n, N, A)
    d = os.path.join('tune', tag + '.txt')
    nn.gauss_data(d, n, A)
    r = nn.run_cone(d, tag, 'tune', adapt=N, theta=0.3, bh=0.9, umax=30.0, nzero=60, every=50, disp=0.1)
    os.remove(d)
    os.remove(r['csv'])
    print('%.15f %s u=%.6f z=%d mbh=%.4e' % (A, r['verdict'], r['u'], len(r['zeros']), r['mbh']), flush=True)
    return nn.SHORT.get(r['verdict'], r['verdict'])
t = time.time()
res = nn.ksect(f, lo, hi, 6, tol, 40, log=lambda a, b: print('bracket', a, b, flush=True))
print('final', res[0], res[1], time.time() - t)
