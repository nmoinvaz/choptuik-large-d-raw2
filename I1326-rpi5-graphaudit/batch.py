"""Print current graph rows of batch N (30 each): batch.py N"""
import csv, sys, pathlib
W = pathlib.Path('/home/nathan/Source/out-graphaudit')
g = [r for r in csv.DictReader(open(W / 'in/graphs/graphs.csv')) if r['status'] == 'current']
f = {r['id']: r for r in csv.DictReader(open('/home/nathan/Worktrees/choptuik-large-d/graphaudit/findings.csv'))}
n = int(sys.argv[1])
for r in g[30 * n:30 * n + 30]:
    fs = ' '.join(i + ('>' + f[i]['superseded_by'] if i in f and f[i]['superseded_by'] else '') for i in r['finding'].replace(';', ' ').replace(',', ' ').split())
    t = (W / 'work/svg' / (r['id'] + '.txt')).read_text().replace('\n', ' | ')
    print(f"## {r['id']} [{fs}] sol={r['solutions']} D={r['D']} {r['made']}\nT: {r['title']}\nSEES: {r['sees']}\nSAYS: {r['says']}\nSVG({len(t)}): {t[:int(sys.argv[2]) if len(sys.argv) > 2 else 600]}")
