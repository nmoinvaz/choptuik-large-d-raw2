import sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, 'D:/choptuik-axicollapse/solver/matter')
from axi_bisect import run
B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
CASES = {'small': '--nl 2 --m 4 --eps 0.01', 'pulse': '--nl 5 --m 8 --eps 0.75 --rmax 8',
         'shell': '--nl 5 --m 8 --data shell --eps 0.75 --rmax 8'}
ps = {'small': [0.16, 0.2, 0.22, 0.24, 0.26, 0.3], 'pulse': [0.18, 0.22, 0.245, 0.27, 0.3],
      'shell': [0.02, 0.04, 0.08, 0.16, 0.32]}
def one(job):
    case, n, p = job
    opts = (CASES[case] + f' --n {n} --per 30 --local 1').split()
    out = run(B, p, opts)
    return job, out
jobs = [(c, n, p) for c in CASES for n in (1.9, 1.8) for p in ps[c]]
with ThreadPoolExecutor(7) as pool:
    for (case, n, p), out in pool.map(one, jobs):
        print(case, n, p, out['verdict'], out['u'], 'mass', out['mass'], 'asph', out['aspherical'], flush=True)
