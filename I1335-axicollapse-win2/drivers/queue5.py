import subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
S = 'D:/choptuik-axicollapse/solver/matter/axi_bisect.py'
B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
OUT = 'D:/choptuik-axicollapse-out/r10'
jobs = []
for per, rounds, nls in ((40, 30, (5, 7)), (60, 40, (5,))):
    for nl in nls:
        for n in (1.9, 1.8):
            for fam, extra, lo, hi in (('pulse', '', 0.27, 0.3), ('shell', '--data shell', 0.04, 0.08)):
                name = f'{fam}_n{n}_per{per}_nl{nl}'
                opts = f'--n {n} --nl {nl} --m {nl + nl // 2 + 1} --eps 0.75 {extra} --rmax 8 --per {per} --local 1'.split()
                jobs.append((name, [sys.executable, S, B, f'{OUT}/{name}.csv', str(lo), str(hi), '--rounds', str(rounds),
                                    '--points', '1', '--procs', '1', '--', *opts]))
# the D = 4 baseline of the shell family
opts = '--n 2.0 --nl 5 --m 8 --eps 0.75 --data shell --rmax 8 --per 40 --local 1'.split()
jobs.insert(4, ('shell_n2.0_per40_nl5', [sys.executable, S, B, f'{OUT}/shell_n2.0_per40_nl5.csv', '0.04', '0.08', '--rounds',
                                        '30', '--points', '1', '--procs', '1', '--', *opts]))
F = 'D:/choptuik-axicollapse/solver/matter/axi_families.py'
def one(job):
    name, cmd = job
    start = time.time()
    with open(f'{OUT}/{name}.log', 'w') as log:
        code = subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT).returncode
        print(name, 'bisection exit', code, f'{(time.time() - start) / 60:.0f} min', flush=True)
        if code == 0:
            code = subprocess.run([sys.executable, F, B, f'{OUT}/{name}.csv', f'{OUT}/{name}', f'{OUT}/{name}/fits.csv',
                                   f'{OUT}/{name}/envelope.csv', '--procs', '1'], stdout=log,
                                  stderr=subprocess.STDOUT).returncode
    print(name, 'exit', code, f'{(time.time() - start) / 60:.0f} min', flush=True)
with ThreadPoolExecutor(4) as pool:
    list(pool.map(one, jobs))
