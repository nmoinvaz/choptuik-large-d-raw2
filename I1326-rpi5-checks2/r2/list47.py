"""The rows the first run left as quoted without arguments: where each is quoted and what its script's docstring says."""
import ast, csv, re, sys, os
rows = {(r['command'], r['cwd']): r for r in csv.DictReader(open('data/check_commands.csv')) if not r['left_out']}
for line in open('~/Source/out-checks/r1/triage.tsv').read().split('\n')[1:]:
    p = line.split('\t')
    if len(p) < 6 or not (p[5].startswith('quoted without') or p[0] == 'collector error'):
        continue
    log, cwd, cmd = p[1], p[2], p[3]
    r = rows.get((cmd, cwd))
    if r is None:
        print('NOT IN TABLE', cwd, cmd); continue
    m = re.search(r'([\w/.-]+\.py)', cmd)
    path = os.path.normpath(os.path.join(cwd, m.group(1)))
    doc = ast.get_docstring(ast.parse(open(path).read())) or ''
    use = [l.strip() for l in doc.split('\n') if re.search(r'\b(check|selftest|--check|--selftest)\b', l) and (m.group(1).split('/')[-1] in l or l.strip().startswith(('check', 'python', '--')))]
    print(f"## {r['source']} | {r['file']} | also {r['also_named_in'][:60]} | {r['as_written'] or ''}\n   {cwd} $ {cmd}\n   last: {r['last_line'][:150]}")
    for u in use[:4]:
        print('   doc:', u[:200])
