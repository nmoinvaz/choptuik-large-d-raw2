import csv

D = 'D:/choptuik-axicollapse/solver/matter/data/'
runs = list(csv.DictReader(open(D + 'axi_growth_runs.csv')))
g = {(r['run'], r['tau']): r for r in csv.DictReader(open(D + 'axi_growth.csv'))}
order = sorted(runs, key=lambda r: (-float(r['D']), r['family'] != 'prolate', r['per'], int(r['nl'])))
print('| D | data | nodes, highest l | p* | bracket | radius at formation | τ reached |')
print('| --- | --- | --- | --- | --- | --- | --- |')
for r in order:
    w = float(r['p_above']) - float(r['p_below'])
    m, e = f'{w:.0e}'.split('e')
    sup = str(int(e)).replace('-', '⁻').translate(str.maketrans('0123456789', '⁰¹²³⁴⁵⁶⁷⁸⁹'))
    print(f"| {r['D']} | {r['family']} | {r['per']}, {2 * (int(r['nl']) - 1)} | "
          f"{float(r['pstar']):.6f} | {m}×10{sup} | {float(r['r_above']):.1e} | {float(r['tau_end']):.1f} |")
print()
print('| D | data | ψ₂/ψ₀ at τ = 1.5 | 2.75 | 4.25 | f₂ at τ = 1.5 | 2.75 | 4.25 |')
print('| --- | --- | --- | --- | --- | --- | --- | --- |')
for r in order:
    if (r['per'], r['nl']) != ('60', '9'):
        continue
    cells = []
    for f in ('psi2', 'f2'):
        for t in ('1.50', '2.75', '4.25'):
            x = g.get((r['run'], t))
            cells.append('' if x is None else f"{float(x['psi2']) / float(x['psi0']):.3f}" if f == 'psi2' else f"{float(x['f2']):.3f}")
    print(f"| {r['D']} | {r['family']} | " + ' | '.join(c or '–' for c in cells) + ' |')
