"""For each of the 47 rows, the lines of the quoting file that hold the command."""
import csv, re, sys, os
rows = {(r['command'], r['cwd']): r for r in csv.DictReader(open('data/check_commands.csv')) if not r['left_out']}
n = 0
for line in open('~/Source/out-checks/r1/triage.tsv').read().split('\n')[1:]:
    p = line.split('\t')
    if len(p) < 6 or not p[5].startswith('quoted without') or p[0] != 'cannot run as written':
        continue
    r = rows[(p[3], p[2])]
    n += 1
    script = re.search(r'([\w-]+\.py)', p[3]).group(1)
    tail = p[3].split(script, 1)[1].strip()
    mode = tail.split()[0] if tail else ''
    files = [f for f in [r['file']] + r['also_named_in'].split(';') if f.strip()]
    print(f"### {n}. {p[2]} $ {p[3]}   [{r['source']}]")
    for f in files:
        f = f.strip()
        if not f.endswith('.md'):
            continue
        L = open(f).read().split('\n')
        hits = [i for i, l in enumerate(L) if script in l and mode in l]
        for i in hits[:3]:
            print(f"   {f}:{i+1}: {L[i].strip()[:230]}")
print(n)
