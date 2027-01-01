"""Search findings.csv, newest first: fk.py REGEX [REGEX...] (all must match); @F123 prints rows."""
import csv, re, sys
rows = list(csv.DictReader(open('findings.csv')))
args = sys.argv[1:]
if args[0].startswith('@'):
    ids = {a.lstrip('@') for a in args}
    sel = [r for r in rows if r['id'] in ids]
else:
    sel = [r for r in rows if all(re.search(a, r['finding'], re.I) for a in args)]
for r in sorted(sel, key=lambda r: -int(r['id'][1:])):
    sup = ('>' + r['superseded_by']) if r['superseded_by'] else ''
    print(f"{r['id']}{sup} [{r['status']}] {r['finding']}")
print(len(sel), 'rows')
