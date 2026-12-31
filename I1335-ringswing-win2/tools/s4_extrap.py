"""choose an extrapolation form on solution 3 (known below 3.6), apply it to solution 4; reads r16/s4_fore.txt; run: s4_extrap.py"""
import re, numpy as np
vals = {}
k = None
for line in open('r16/s4_fore.txt'):
    if line.startswith('solution'):
        k = int(line.split()[1]); vals[k] = {}
        continue
    m = re.match(r'\s+D (\S+): n (\S+)\s+delta_1\.\.3 (\S+) (\S+) (\S+)', line)
    if m:
        vals[k][float(m[1])] = [float(x) for x in m.groups()[1:]]

forms = {'ln(D-3)': lambda D: np.log(D - 3), 'ln(D-2)': lambda D: np.log(D - 2), '1/(D-2)': lambda D: 1 / (D - 2), 'D': lambda D: D + 0.0,
         '1/(D-3)^0.5': lambda D: (D - 3) ** -0.5, '(D-3)^0.5': lambda D: np.sqrt(D - 3)}
def fit(k, use, col, form, deg, D):
    x = forms[form](np.array(use)); y = np.array([vals[k][d][col] for d in use])
    return np.polyval(np.polyfit(x, y, deg), forms[form](D))

use = [3.6, 3.7, 3.8]
score = []
for form in forms:
    for deg in (1, 2):
        u = use if deg == 2 else use[:2]
        err = [fit(3, u, col, form, deg, D) - vals[3][D][col] for D in (3.2, 3.3, 3.5) for col in (0, 2, 3) if not (col == 3 and D == 3.5)]
        err_n = [fit(3, u, 0, form, deg, D) - vals[3][D][0] for D in (3.2, 3.3, 3.5)]
        score.append((max(map(abs, err)), form, deg, err_n))
for s, form, deg, err_n in sorted(score):
    print(f'{form:12s} deg {deg}: worst miss on solution 3 (n, delta_2, delta_3 at D 3.2 to 3.5) {s:.3f}; n misses at 3.2, 3.3, 3.5: ' + ' '.join(f'{e:+.3f}' for e in err_n))
best = sorted(score)[0]; form, deg = best[1], best[2]; u = use if deg == 2 else use[:2]
second = sorted(score)[1]
for tag, (form, deg) in (('best', (best[1], best[2])), ('second', (second[1], second[2]))):
    u = use if deg == 2 else use[:2]
    print(f'--- solution 4 by the {tag} form, {form} degree {deg}')
    for D in (3.6, 3.5, 3.4, 3.3, 3.2):
        n = fit(4, u, 0, form, deg, D); d = [fit(4, u, c, form, deg, D) for c in (1, 2, 3)]
        print(f'  D {D}: n {n:.3f}  n-m-delta ' + ' '.join(f'{n - m - d[m - 1]:+.3f}' for m in (1, 2, 3)))
    Ds = np.linspace(3.1, 3.75, 6501)
    for m in (1, 2, 3):
        g = np.array([fit(4, u, 0, form, deg, D) - m - fit(4, u, m, form, deg, D) for D in Ds])
        i = np.flatnonzero((g[:-1] > 0) & (g[1:] <= 0))
        print(f'  pair m={m}: n - m = delta at D ' + (f'{Ds[i[-1]]:.3f}' if len(i) else 'not reached above 3.1'))
