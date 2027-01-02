"""show.py DIR [PATTERN]: per run, p, the shared zeros, the distances at each zero of the lower end and the steps of the difference."""
import csv
import re
import sys

d = sys.argv[1]
pat = re.compile(sys.argv[2] if len(sys.argv) > 2 else '')
Z = list(csv.DictReader(open(f'{d}/aim_three_d4_zeros.csv')))
for r in csv.DictReader(open(f'{d}/aim_three_d4_runs.csv')):
    if not pat.search(r['run']):
        continue
    print(f"{r['run']}: p {r['p_lo'][:16]} {r['why_lo']}/{r['why_hi']} shared {r['zeros_shared']}")
    if not r['zeros_shared']:
        continue
    z = [v for v in Z if v['run'] == r['run'] and v['end'] == 'lo'][:max(int(r['zeros_shared']), 1) + 1]
    for k in (1, 2, 3):
        print(f'   d{k} ' + ' '.join(f"{float(v[f'dist_solution{k}']):8.1e}" for v in z))
    print('   gr ' + ' '.join(f"{float(v['gap_ratio']):8.4f}" if v['gap_ratio'] else '       -' for v in z))
    df = [float(v['lo_hi_difference']) for v in z]
    print('   df ' + ' '.join(f'{v:8.1e}' for v in df))
    print('   st ' + '         ' + ' '.join(f'{b / a:8.2f}' if a else '       -' for a, b in zip(df, df[1:])))
