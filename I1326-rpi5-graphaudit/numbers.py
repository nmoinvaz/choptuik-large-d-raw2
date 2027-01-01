"""Compare the periods that the SVGs of current graphs carry in their hover titles, and the periods quoted
in graphs.csv rows listed below, with the stored tables.
usage: numbers.py CHECKOUT GRAPHS_CLONE [--mutate=shift]   exit 1 when a value differs."""
import csv, math, pathlib, re, sys
M, G = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
stored = {}          # every stored value of a solution at a D, preliminary rows included
for name, col in (('hp/data/solutions_all_D.csv', 'Delta'), ('solver/newmath/flow_period.csv', 'period')):
    for r in csv.DictReader(open(M / name)):
        stored.setdefault((int(r['solution']), float(r['D'])), []).append(float(r[col]))
if '--mutate=shift' in sys.argv:
    stored = {k: [v * 1.001 for v in vs] for k, vs in stored.items()}
total, bad, per = 0, [], {}
TITLE = re.compile(r'<title>solution (\d+), D ([\d.]+): (\d+\.\d{6,})(?![\d.eE]| %)')   # periods carry 6 or more decimals
for g in csv.DictReader(open(G / 'graphs.csv')):
    if g['status'] != 'current':
        continue
    for k, D, v in TITLE.findall((G / g['file']).read_text()):
        places = len(D.split('.')[1]) if '.' in D else 0
        k, D, x = int(k), float(D), float(v)
        cands = list(stored.get((k, D), []))
        if places >= 4:                               # a long D is shown rounded
            cands += [s for (k2, D2), vs in stored.items() if k2 == k and abs(D2 - D) <= 0.5 * 10**-places for s in vs]
        if not cands:
            continue
        digits = len(v.split('.')[1]) if '.' in v else 0
        near = min(((abs(x * sc - s) / s, abs(x * sc - s), sc, s) for sc in (1, 2) for s in cands))
        if near[0] < 0.01:                        # a period or half a period; anything else is another quantity
            total += 1
            per[g['id']] = per.get(g['id'], 0) + 1
            if near[1] > max(near[2] * 0.6 * 10**-digits, 1e-5 * near[3]):
                bad.append((g['id'], k, D, x * near[2], near[3]))
# growth rates in G046's hover titles, against every stored value of that rank
rates = {}
for r in csv.DictReader(open(M / 'solver/newmath/growth_low_d.csv')):
    rates.setdefault((int(r['solution']), float(r['D'])), [])   # the title's mode number is not the file's rank
    rates[(int(r['solution']), float(r['D']))].append(float(r['rate']))
if '--mutate=shift' in sys.argv:
    rates = {k: [v * 1.001 for v in vs] for k, vs in rates.items()}
file = {g['id']: g['file'] for g in csv.DictReader(open(G / 'graphs.csv'))}
nrates = 0
for k, D, n, v in re.findall(r'<title>solution (\d+), D ([\d.]+), mode (\d+): (\d+\.\d{4})(?!\d)', (G / file['G046']).read_text()):
    have = rates.get((int(k), float(D)))
    if have:
        nrates += 1
        if min(abs(float(v) - h) for h in have) > 0.6 * 10**-len(v.split('.')[1]):
            bad.append(('G046', int(k), float(D), float(v), have[0]))
print(nrates, 'growth rates of G046 compared')
# (graph, solution, D, period quoted, half unit of its last digit)
QUOTED = [('K001', 1, 4, 3.445, 5e-4)]
for g, k, D, v, tol in QUOTED:
    total += 1
    near = min(stored[(k, D)], key=lambda s: abs(v - s))
    if abs(v - near) > tol:
        bad.append((g, k, D, v, near))
print(total, 'values in', len(per), 'graphs;', len(bad), 'differ')
import collections
print('  by graph:', dict(collections.Counter(b[0] for b in bad)))
for b in bad[:20]:
    print('  %s solution %d D %g: drawn %.9g, stored %.9g' % b)
sys.exit(1 if bad else 0)
