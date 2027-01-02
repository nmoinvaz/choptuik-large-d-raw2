"""summary.py: one row per solve of queueA.log and queueB.log, from the solver's logs (periods against solution_harmonics.csv)"""
import re, csv
from decimal import Decimal
from datetime import datetime
data = '/Users/nathan/Worktrees/choptuik-large-d/readme/paper/family/anc/solution_harmonics.csv'
file = {}
for q in csv.DictReader(l for l in open(data) if not l.startswith('#')): file[int(q['solution'])] = Decimal(q['period'])
when = {}
for name in ('queueA.log', 'queueB.log'):
    for line in open(name):
        m = re.match(r'== solution (\d) (\w+) (?:dh=\S+ start|exit (\d+) end) (\S+)', line)
        if not m: continue
        k, way, code, t = m.groups(); t = datetime.strptime(t, '%H:%M:%S')
        if code is None: when[k, way] = [t, None, None]
        else: when[k, way][1:] = [t, int(code)]
print('solution moved_by exit newton_steps wall_s period period_minus_file residual')
for (k, way), (a, b, code) in sorted(when.items()):
    if b is None: print(k, way, 'running'); continue
    log = open(f'solve{k}_{way}.log').read()
    end = re.search(r'^(SOLVED|NOT SOLVED) D 4 period (\S+) \S+ (\d+) s', log, re.M)
    res = re.findall(r'residual (\S+)(?: period| \(|$)', log)
    last = re.findall(r'same matrix: residual (\S+)|\) -> (\S+) step', log)
    steps = len(re.findall(r'^\s+it \d+ ', log, re.M)) + log.count('same matrix:')
    P = Decimal(end.group(2)) if end else None
    print(k, {'up': '+0.1%', 'dn': '-0.1%'}[way], code, steps, (b - a).seconds, f'{P:.16f}' if end else '-', f'{float(P - file[int(k)]):+.1e}' if end else '-', next(x for x in last[-1] if x) if last else '-')
