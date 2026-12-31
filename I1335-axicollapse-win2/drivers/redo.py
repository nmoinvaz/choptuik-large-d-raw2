"""One bisection with a higher black-hole cutoff, then its family analysis: redo.py OUT name n eps per nl lo hi"""
import subprocess
import sys

M = 'D:/choptuik-axicollapse/solver/matter/'
B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
OUT, name, n, eps, per, nl, lo, hi = sys.argv[1:]
opts = ['--n', n, '--nl', nl, '--m', str(int(nl) + int(nl) // 2 + 1), '--eps', eps, '--rmax', '64', '--bh', '0.999',
        '--cfl', '0.4', '--per', per, '--local', '1']
with open(f'{OUT}/{name}.log', 'a') as log:
    code = subprocess.run([sys.executable, M + 'axi_bisect.py', B, f'{OUT}/{name}.csv', lo, hi, '--rounds', '18',
                           '--points', '1', '--procs', '1', '--', *opts], stdout=log, stderr=subprocess.STDOUT).returncode
    print(name, 'bisection exit', code, flush=True)
    if code == 0:
        code = subprocess.run([sys.executable, M + 'axi_families.py', B, f'{OUT}/{name}.csv', f'{OUT}/{name}',
                               f'{OUT}/{name}/fits.csv', f'{OUT}/{name}/envelope.csv', '--procs', '1', '--min', '3'],
                              stdout=log, stderr=subprocess.STDOUT).returncode
print(name, 'exit', code, flush=True)
