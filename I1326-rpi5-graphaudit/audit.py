"""Build graph_audit.csv from the verdict files v*.py beside this script.

usage: audit.py OUT.csv --main=CHECKOUT --graphs=GRAPHS_CLONE [--mutate=badid|badfinding|dup|empty|missing] [--complete]

Each v*.py holds TRUE = "id id ..." and BAD = [(id, verdict, what, shown_by, title, says, status), ...].
An empty title or says means no change.  Exits 1 when a row breaks a rule."""
import csv, pathlib, re, sys
W = pathlib.Path(__file__).resolve().parent
KW = dict(a[2:].split('=', 1) for a in sys.argv if a.startswith('--') and '=' in a)
MAIN = pathlib.Path(KW['main'])
graphs = [r for r in csv.DictReader(open(pathlib.Path(KW['graphs']) / 'graphs.csv'))]
current = [r['id'] for r in graphs if r['status'] == 'current']
known = {r['id'] for f in ('findings.csv', 'relations.csv') for r in csv.DictReader(open(MAIN / f))}
mutate = KW.get('mutate', '')
rows, notes = [], {}
for v in sorted(W.glob('v*.py')):
    ns = {}
    exec(v.read_text(), ns)
    rows += [(i, 'true', '', '', '', '', 'current') for i in ns.get('TRUE', '').split()]
    rows += ns.get('BAD', [])
    notes.update(ns.get('NOTE', {}))
rows = [r if r[0] not in notes or r[1] != 'true' else (r[0], r[1], *notes[r[0]], '', '', r[6]) for r in rows]
if mutate == 'badid':
    rows.append(('Z999', 'true', '', '', '', '', 'current'))
elif mutate == 'badfinding':
    rows[-1] = rows[-1][:1] + ('outdated', 'x', 'F9999', '', '', 'current')
elif mutate == 'dup':
    rows.append(rows[0])
elif mutate == 'empty':
    rows[-1] = rows[-1][:1] + ('outdated', '', '', '', '', 'current')
elif mutate == 'missing':
    rows = rows[:-1]
errors = []
seen = set()
for row in rows:
    i, verdict, what, shown, title, says, status = row
    if i not in current:
        errors.append(f'{i}: not a current graph')
    if i in seen:
        errors.append(f'{i}: twice')
    seen.add(i)
    if verdict not in ('true', 'outdated', 'overclaims', 'finding missing', 'wrong number', 'cannot tell'):
        errors.append(f'{i}: verdict {verdict}')
    if status not in ('current', 'replaced', 'withdrawn'):
        errors.append(f'{i}: status {status}')
    if verdict != 'true' and not (what and shown):
        errors.append(f'{i}: no sentence or no source')
    for ref in re.findall(r'\b[FR]\d{3,4}\b', shown + ' ' + says):
        width = 3 if ref[0] == 'R' else len(ref) - 1
        graph_id = ref in {r['id'] for r in graphs}
        if ref not in known and not (graph_id and ref not in shown):
            errors.append(f'{i}: unknown {ref}')
for i in set(notes) - {r[0] for r in rows if r[1] == 'true'}:
    errors.append(f'{i}: note on a row that is not true')
if ('--complete' in sys.argv) and set(current) - seen:
    errors.append(f'{len(set(current) - seen)} current graphs have no row')
for e in errors:
    print('FAIL', e)
if errors:
    sys.exit(1)
order = {i: n for n, i in enumerate(current)}
with open(sys.argv[1], 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(['id', 'verdict', 'what_is_wrong', 'shown_by', 'new_title', 'new_says', 'new_status'])
    w.writerows(sorted(rows, key=lambda r: order[r[0]]))
count = {}
for r in rows:
    count[r[1]] = count.get(r[1], 0) + 1
print(len(rows), 'of', len(current), 'graphs', count)
