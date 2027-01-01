"""pattern.py FILE ...: each start's outcomes along p: - disperse, # collapse, L late, ? nan; then the zeros"""
import csv
import itertools
import sys
sym = {'disperse': '-', 'collapse': '#', 'late': 'L', 'nan': '?'}
for path in sys.argv[1:]:
    for key, g in itertools.groupby(csv.DictReader(open(path)), key=lambda r: (r['mode'], r['eps'])):
        g = list(g)
        pulse = lambda r: 'P' if r['why'] == 'disperse' and float(r['mu_max']) > 0.2 else sym.get(r['why'], '?')
        print(f"mode {key[0]} eps {key[1]:>7s}  {float(g[0]['p']):+.3g} {''.join(map(pulse, g))} {float(g[-1]['p']):+.3g}  zeros {''.join(r['zeros'] for r in g)}")
