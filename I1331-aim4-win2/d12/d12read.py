# the D = 12 runs with eps < 0 against solution 1, from their table
import csv, math
q1 = math.exp(-2.3891885536406158 / 2)
print('D 12 solution 1 gap ratio %.4f' % q1)
f = lambda s: float(s) if s not in ('', 'nan') else float('nan')
rows = [v for v in csv.DictReader(open('d12negtab/aim_tune_zeros.csv'))]
for run in sorted({v['run'] for v in rows}):
    z = [v for v in rows if v['run'] == run and v['end'] == 'lo']
    on = [abs(f(v['gap_ratio']) - q1) < 0.005 and f(v['dist_solution1']) < 0.1 for v in z]
    best, at, n = 0, 0, 0
    for i, o in enumerate(on):
        n = n + 1 if o else 0
        if n > best:
            best, at = n, i - n + 1
    m = z[at:at + best]
    print(f"{run}: {len(z)} zeros; on solution 1 at zeros {at + 1} to {at + best}, gap ratio {min(f(v['gap_ratio']) for v in m):.4f} to "
          f"{max(f(v['gap_ratio']) for v in m):.4f}, distance {max(f(v['dist_solution1']) for v in m[1:]):.1e} or less from its second zero on")
