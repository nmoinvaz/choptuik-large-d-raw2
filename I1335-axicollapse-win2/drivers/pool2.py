"""Workers that bisect and analyze the jobs listed in jobs.txt: "name n eps per nl" on each line."""
import os
import subprocess
import sys
import threading
import time

sys.path.insert(0, 'D:/choptuik-axicollapse/solver/matter')
from axi_bisect import run
from axi_critical import rows_of

M = 'D:/choptuik-axicollapse/solver/matter/'
B = 'D:/choptuik-axicollapse-out/bin/axi_v5.exe'
OUT, JOBS, workers = sys.argv[1], sys.argv[2], int(sys.argv[3])
lock, claimed = threading.Lock(), set()


def claim():
    with lock:
        with open(JOBS, encoding='utf-8') as fh:
            for line in fh.read().split('\n'):
                if line.strip() and line not in claimed:
                    claimed.add(line)
                    # one claim file per job, shared by every instance of this script
                    try:
                        os.close(os.open(f'{OUT}/{line.split()[0]}.claim', os.O_CREAT | os.O_EXCL))
                    except FileExistsError:
                        continue
                    return line.split()
    return None


P40 = {'prolate_n1.8': 0.2894, 'prolate_n1.9': 0.2700, 'prolate_n2.0': 0.2530,
       'oblate_n1.8': 0.2811, 'oblate_n1.9': 0.2599, 'oblate_n2.0': 0.2416}


def one(name, n, eps, per, nl, rmax="64"):
    nl = int(nl)
    base = f'--n {n} --nl {nl} --m {nl + nl // 2 + 1} --eps {eps} --rmax {rmax} --bh 0.99 --cfl 0.4'.split()
    opts = [*base, '--per', per, '--local', '1']
    start = time.time()
    rounds = '20'
    # start from the bracket found at radius 32, or at 40 points, widened; axi_bisect checks both ends
    old = f"{OUT}/{name.rsplit('_per', 1)[0]}_per60_nl9.csv"
    rows = rows_of(old)
    below = max(float(r['p']) for r in rows if r['verdict'] == 'dispersed')
    above = min(float(r['p']) for r in rows if r['verdict'].startswith('black_hole'))
    mid, half = 0.5 * (below + above), max(0.5 * (above - below), 0.0002)
    lo, hi = round(mid - half, 5), round(mid + half, 5)
    bh = lambda p: run(B, p, opts)['verdict'].startswith('black_hole')
    for _ in range(6):
        if bh(lo):
            lo, hi = round(lo - 0.004, 5), lo
        elif not bh(hi):
            lo, hi = hi, round(hi + 0.004, 5)
        else:
            break
    else:
        print(name, 'FAIL no bracket', lo, hi, flush=True)
        return
    with open(f'{OUT}/{name}.log', 'a') as log:
        code = subprocess.run([sys.executable, M + 'axi_bisect.py', B, f'{OUT}/{name}.csv', str(lo), str(hi), '--rounds',
                               rounds, '--points', '1', '--procs', '1', '--', *opts], stdout=log,
                              stderr=subprocess.STDOUT).returncode
        print(name, 'bisection exit', code, f'{(time.time() - start) / 60:.0f} min', flush=True)
        if code == 0:
            code = subprocess.run([sys.executable, M + 'axi_families.py', B, f'{OUT}/{name}.csv', f'{OUT}/{name}',
                                   f'{OUT}/{name}/fits.csv', f'{OUT}/{name}/envelope.csv', '--procs', '1'],
                                  stdout=log, stderr=subprocess.STDOUT).returncode
    print(name, 'exit', code, f'{(time.time() - start) / 60:.0f} min', flush=True)


def worker():
    while True:
        job = claim()
        if job is None:
            return
        try:
            one(*job)
        except Exception as error:
            print(job[0], 'FAIL', error, flush=True)


threads = [threading.Thread(target=worker) for _ in range(workers)]
for t in threads:
    t.start()
for t in threads:
    t.join()
print('pool done', flush=True)
