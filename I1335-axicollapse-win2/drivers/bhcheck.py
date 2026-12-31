import csv, sys, subprocess
files = sys.argv[1:]
for f in files:
    rows = list(csv.DictReader(open(f)))
    hi = min((r for r in rows if r['verdict'].startswith('black_hole')), key=lambda r: float(r['p']))
    for bh in ('0.99',):
        out = subprocess.run(['D:/choptuik-axicollapse-out/bin/axi_v5.exe', 'run', '--p', hi['p'], *hi['options'].split(), '--bh', bh], capture_output=True, text=True).stdout
        d = {l.split()[0]: l.split()[1:] for l in out.splitlines() if l.strip()}
        print(f.split('/')[-1], 'p', hi['p'], 'bh', bh, d['verdict'][0], 'u', d['u'][0][:8], 'comp', d['comp'][0], flush=True)
