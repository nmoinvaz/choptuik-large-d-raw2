# the held-end controls in tab160, judged by the check's own rule
import csv, math, sys
import numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
runs, zeros = ([*csv.DictReader(open(f'tab160/{n}', encoding='utf-8'))] for n in T.CSV[:2])
q1 = math.exp(-T.DELTA[1] / 2)
for r in runs:
    if '_T' not in r['run']:
        continue
    n = int(r['zeros_shared'])
    z = [v for v in zeros if v['run'] == r['run'] and v['end'] == 'lo'][:n]
    on = [float(v['dist_solution1']) < A.NEAR and v['gap_ratio'] != '' and abs(float(v['gap_ratio']) - q1) < A.NEAR_Q for v in z]
    length, at = A.longest(on)
    print(f"{r['run']}: end held at {r['aim']}, ends share {n} zeros, {length} half periods on solution 1" + (f" (zeros {at + 1} to {at + length})" if length else ''))
