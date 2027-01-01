"""scan.py J LO HI STEP OUT MODE:EPS ... (STEP log: p = 0 and +-10^(-k/4), LO <= k <= HI): one float64 run of the start of solution 3 for every p from LO to HI: how it ends"""
import os
import sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT
import aim_three as T
START = T.series_start('C:/Users/nathan/Source/out-aim3/cone/s3_zero14.txt', int(os.environ.get('DEG', T.DEG)))
MARGIN = float(os.environ.get('MARGIN', T.MARGIN3))


def one(args):
    J, mode, eps, p = args
    R = np.load(f'C:/Users/nathan/Source/out-aim3/refs/refs3_J{J}.npz')
    f = AT._flow(J)
    r = AT.evolve(f, f.load(START(R, f, 3, mode, eps, MARGIN), p), AT.CUT)
    z = r['zeros']
    return f'{mode},{eps},{J},{p:.12e},{r["why"]},{r["top"]:.4f},{len(z)},{r["end"]:.6f},' + ';'.join(f'{np.exp(v["ls"]) / v["gap"]:.3f}' for v in z[:3])


if __name__ == '__main__':
    J, lo, hi, out = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), sys.argv[5]
    if sys.argv[4] == 'log':
        a = 10.0 ** (-np.arange(int(lo), int(hi) + 1) / 4)
        ps = np.concatenate([-a, [0.0], a[::-1]])
    else:
        step = float(sys.argv[4])
        ps = np.arange(lo, hi + step / 2, step)
    with ProcessPoolExecutor(4) as ex, open(out, 'w', newline='\n') as h:
        h.write('mode,eps,J,p,why,mu_max,zeros,end,s_over_gap\n')
        for spec in sys.argv[6:]:
            mode, eps = spec.split(':')
            for line in ex.map(one, [(J, int(mode), float(eps), float(p)) for p in ps]):
                h.write(line + '\n')
            h.flush()
            print(spec, 'done', flush=True)
