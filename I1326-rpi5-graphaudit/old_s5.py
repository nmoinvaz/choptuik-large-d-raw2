"""Which current graphs draw solution 5 below D 6.25 from a value off from the best one?
usage: old_s5.py CHECKOUT GRAPHS_CLONE [--below=D] [--mutate=shift]   exit 1 when a tracked data file of a graph holds such a value."""
import csv, pathlib, re, sys
M, G = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
best = {float(r['D']): float(r['Delta']) for r in csv.DictReader(open(M / 'hp/data/solutions_all_D.csv')) if r['solution'] == '5' and r['best'] == '1'}
if '--mutate=shift' in sys.argv:
    best = {d: v * (1 + 1e-3) for d, v in best.items()}
hits = {}
BELOW = float(next((a[8:] for a in sys.argv if a.startswith('--below=')), 6.25))
for g in csv.DictReader(open(G / 'graphs.csv')):
    if g['status'] != 'current':
        continue
    for name in re.findall(r'[\w./-]+\.csv', g['data']):
        p = M / name
        if not p.is_file():
            continue
        for r in csv.DictReader(open(p)):
            if r.get('best') == '0' or r.get('solution', r.get('k')) != '5' or 'D' not in r or float(r['D']) >= BELOW or float(r['D']) not in best:
                continue
            b = best[float(r['D'])]
            for col, scale in (('Delta', 1), ('period', 1), ('half_period', 2), ('half', 2), ('h', 2), ('solved', 1)):
                if r.get(col):
                    off = abs(float(r[col]) * scale - b) / b
                    if 2e-6 < off < 1e-2:
                        hits.setdefault((g['id'], name), []).append((float(r['D']), col, off))
# second pass: the old solver's values found as numbers in any column (tables without a solution column)
old = [(float(r['D']), float(r['Delta'])) for r in csv.DictReader(open(M / 'hp/data/solutions_all_D.csv'))
       if r['solution'] == '5' and r['best'] == '0' and float(r['D']) < BELOW]
old = [(d, v) for d, v in old if d in best and abs(v - best[d]) / best[d] > 2e-6]
for g in csv.DictReader(open(G / 'graphs.csv')):
    if g['status'] != 'current':
        continue
    for name in re.findall(r'[\w./-]+\.csv', g['data']):
        p = M / name
        if not p.is_file() or name == 'hp/data/solutions_all_D.csv':
            continue
        for row in csv.reader(open(p)):
            for cell in row:
                try:
                    x = float(cell)
                except ValueError:
                    continue
                for d, v in old:
                    for sc in (1, 2):
                        if abs(x * sc - v) < 2e-7 * v:
                            hits.setdefault((g['id'], name), []).append((d, 'any', abs(v - best[d]) / best[d]))
for (i, name), v in sorted(hits.items()):
    print(i, name, '; '.join('D %g %s off %.1e' % t for t in sorted(set(v))[:3]))
print(len({i for i, _ in hits}), 'graphs')
sys.exit(1 if hits else 0)
