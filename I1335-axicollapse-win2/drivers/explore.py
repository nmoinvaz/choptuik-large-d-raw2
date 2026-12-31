import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'D:/choptuik-axicollapse/solver/matter')
from axi_bisect import run
B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
def one(cfg):
    r0, w, eps = cfg
    opts = f'--data shell --r0 {r0} --w {w} --eps {eps} --n 1.9 --nl 3 --m 5 --rmax 8 --per 30 --local 1'.split()
    lo, hi = 0.005, None
    p = lo
    while p < 3:
        out = run(B, p, opts)
        if out['verdict'] == 'black_hole':
            hi = p
            break
        lo, p = p, p * 1.6
    if hi is None:
        return cfg, 'no black hole'
    for _ in range(18):
        mid = 0.5 * (lo + hi)
        out = run(B, mid, opts)
        if out['verdict'] == 'black_hole':
            hi, above = mid, out
        elif out['verdict'] == 'dispersed':
            lo, below = mid, out
        else:
            return cfg, out['verdict']
    above, below = run(B, hi, opts), run(B, lo, opts)
    z = [round(float(v), 3) for v in below['zeros'].split()]
    return cfg, f"p* {hi:.7g} bh u {float(above['u']):.3f} mass {float(above['mass']):.3g} asph {float(below['aspherical']):.3f} zeros {z[:10]}"
cfgs = [(2.0, 1.0, 0.75), (2.5, 1.5, 0.75), (1.5, 0.8, 0.75), (3.0, 1.0, 0.75), (1.5, 1.5, 0.75), (2.0, 0.7, 0.75), (4.0, 1.5, 0.75), (1.0, 1.0, 0.75)]
with ThreadPoolExecutor(4) as pool:
    for cfg, res in pool.map(one, cfgs):
        print(cfg, res, flush=True)
