"""rate_rule.py: each parted border's rate with every step above 1e-12 (old) and only once the difference has passed all earlier ones (new)."""
import csv
import numpy as np

runs = list(csv.DictReader(open('tmp_tables/aim_three_d4_runs.csv', encoding='utf-8')))
zeros = list(csv.DictReader(open('tmp_tables/aim_three_d4_zeros.csv', encoding='utf-8')))
q1 = np.exp(-3.4454524022 / 2)
for r in runs:
    if r['parted'] != '1':
        continue
    z = [v for v in zeros if v['run'] == r['run'] and v['end'] == 'lo']
    on = [float(v['dist_solution1']) < 0.05 and v['gap_ratio'] != '' and abs(float(v['gap_ratio']) - q1) < 0.01 for v in z]
    d = [float(v['lo_hi_difference']) for v in z]
    old = [d[i] / d[i - 1] for i in range(1, len(d)) if on[i] and 1e-12 < d[i - 1] and d[i] < 1e-2]
    floor = 1e-12 if r["dd"] == "1" else 1e-8
    new = [d[i] / d[i - 1] for i in range(1, len(d)) if on[i] and floor < d[i - 1] and d[i] < 1e-2]
    o, n = (float(np.median(s)) if s else np.nan for s in (old, new))
    if not (o == n or (np.isnan(o) and np.isnan(n))):
        print(f"{r['run']:28s} {o:7.2f} ({len(old)}) -> {n:7.2f} ({len(new)})")
