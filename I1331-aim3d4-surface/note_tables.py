"""note_tables.py: the markdown tables of notes/AIM_THREE_D4.md from aim_three_d4_runs.csv."""
import csv
import sys

runs = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
good = set(tuple(v.split(':')) for v in sys.argv[2:])
GROW = 100.1541
W = {'0.55': '1', '1.65': '3', '2.475': '4.5', '3.3': '6', '4.4': '8'}
SUP = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def sci(v):
    m, e = f'{float(v):.4e}'.split('e')
    return f'{m.replace("-", "−")}×10{str(int(e)).translate(SUP)}'


def start(r):
    return 'solution 3 itself' if float(r['eps']) == 0 else f"mode {r['mode']}, ε {'+' if float(r['eps']) > 0 else '−'}10⁻³"


def passes(r):
    return int(r['held']) >= 2 and abs(float(r['parting']) / GROW - 1) < 0.05


mine = [r for r in runs if r['sol'] == '3' and float(r['eps']) != 0]
judged = [r for r in mine if r['parted'] == '1' and (r['J'], r['cut']) in good]
judged.sort(key=lambda r: (int(r['mode']), -float(r['eps']), int(r['dd']), int(r['J']), float(r['cut']), float(r['margin'])))
print('| start | w | J | precision | margin | zeros shared | on solution 1 from zero, for | growth of the difference | closest to solution 2, at zero | p* |')
print('| :-- | --: | --: | :-- | --: | --: | :-- | --: | :-- | --: |')
for r in judged:
    on = f"{r['first_on_solution1']}, {r['held']}" if int(r['held']) else '—'
    grow = '—' if r['parting'] == 'nan' else f"{float(r['parting']):.1f}" + ('' if passes(r) else ' (misses)')
    print(f"| {start(r)} | {W[r['cut']]} | {r['J']} | {'double-double' if r['dd'] == '1' else 'float64'} | {r['margin']} | {r['zeros_shared']} | {on} | {grow} | "
          f"{float(r['nearest_solution2']):.2f}, {r['at_zero']} | {sci(r['p_lo'])} |")
print()
flat = [r for r in mine if r['parted'] != '1']
print('counts: searches', len(mine), 'judged', len(judged), 'pass', sum(map(passes, judged)), 'never part', len(flat),
      'parted on a grid not judged', len([r for r in mine if r['parted'] == '1' and (r['J'], r['cut']) not in good]),
      'no change of side', len([r for r in mine if r['parted'] == '']))
for key in sorted({(r['mode'], r['eps']) for r in mine}):
    here = [r for r in judged if (r['mode'], r['eps']) == key]
    print(' ', key, 'judged', len(here), 'pass', sum(map(passes, here)))
print()
print('| start on solution 1 | w | J | p* | zeros on solution 1 | growth of the difference | judged |')
print('| :-- | --: | --: | --: | --: | --: | :-- |')
for r in sorted([r for r in runs if r['sol'] == '1' and r['parted'] != ''], key=lambda r: (abs(float(r['eps'])), float(r['cut']), int(r['J']))):
    what = 'its own state' if float(r['eps']) == 0 else 'plus 10⁻³ of its mode'
    ok = int(r['held']) >= 3 and abs(float(r['parting']) / GROW - 1) < 0.05
    grow = '—' if r['parting'] == 'nan' else f"{float(r['parting']):.2f}"
    verdict = 'not judged: J under 240' if int(r['J']) < 240 else 'no border: its ends never part' if r['parted'] != '1' else 'passes' if ok else 'fails'
    print(f"| {what} | {W[r['cut']]} | {r['J']} | {sci(r['p_lo'])} | {r['held']} | {grow} | {verdict} |")
