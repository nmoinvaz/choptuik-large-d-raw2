"""A second resolution of one family: res.py OUT name n eps per nl rounds [--only-analysis]

The bracket starts around the threshold that 60 points and degrees to 8 gave (r20), 5e-5 wide on each side, and is
widened until it holds.  The family analysis runs on whatever bracket the bisection reached."""
import os
import subprocess
import sys

M = 'D:/choptuik-axicollapse/solver/matter/'
sys.path.insert(0, M)
from axi_bisect import run
from axi_critical import rows_of

B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
OUT, name, n, eps, per, nl, rounds = sys.argv[1:8]
opts = ['--n', n, '--nl', nl, '--m', str(int(nl) + int(nl) // 2 + 1), '--eps', eps, '--rmax', '64', '--bh', '0.99',
        '--cfl', '0.4', '--per', per, '--local', '1']
if '--only-analysis' not in sys.argv:
    rows = rows_of(f"{OUT}/../r20/{name.rsplit('_per', 1)[0]}_per60_nl9.csv")
    below = max(float(r['p']) for r in rows if r['verdict'] == 'dispersed')
    above = min(float(r['p']) for r in rows if r['verdict'].startswith('black_hole') and float(r['p']) > below)
    mid, half = 0.5 * (below + above), max(0.5 * (above - below), 5e-5)
    lo, hi = mid - half, mid + half
    bh = lambda p: run(B, p, opts)['verdict'].startswith('black_hole')
    for _ in range(6):
        if bh(lo):
            lo, hi = lo - 8 * half, lo
        elif not bh(hi):
            lo, hi = hi, hi + 8 * half
        else:
            break
        print(name, 'widened to', lo, hi, flush=True)
    else:
        sys.exit(f'{name} FAIL no bracket')
with open(f'{OUT}/{name}.log', 'a') as log:
    if '--only-analysis' not in sys.argv:
        code = subprocess.run([sys.executable, M + 'axi_bisect.py', B, f'{OUT}/{name}.csv', repr(lo), repr(hi), '--rounds',
                               rounds, '--points', '1', '--procs', '1', '--', *opts], stdout=log,
                              stderr=subprocess.STDOUT).returncode
        print(name, 'bisection exit', code, flush=True)
    code = subprocess.run([sys.executable, M + 'axi_families.py', B, f'{OUT}/{name}.csv', f'{OUT}/{name}',
                           f'{OUT}/{name}/fits.csv', f'{OUT}/{name}/envelope.csv', '--procs', '1', '--min', '3'],
                          stdout=log, stderr=subprocess.STDOUT).returncode
print(name, 'analysis exit', code, flush=True)
