"""Pilot (nc 150) and full-size (nc 550) sums per c, against the exact ball sum, and the margin of their code."""
import json, glob, csv, math, re, sys
import numpy as np
R = '/home/nathan/Source/choptuik-large-d-raw2-pushkink/I1326-exmat-dh610/sw/exist2_matrix_S.csv'
full = list(csv.DictReader(open(R)))
pil = list(csv.DictReader(open('sw150/S.csv')))
print('pilot columns', list(pil[0].keys()))
def sums(pat, c, dd=False):
    v = []
    for f in sorted(glob.glob(pat)):
        d = json.load(open(f))[c]
        v.append((d[1], d[2]) if dd else d[0])
    return v
cs = ('13', '145', '253')
rows = []
print(f"{'c':>4} {'S exact (ball)':>16} {'ball rad/S':>10} | rel error vs exact: {'theirs f64':>10} {'mine f64':>9} {'mine dd':>9} | {'their margin/S':>14} {'margin/theirs err':>17}")
for c in cs:
    a = [json.load(open(f))[c] for f in sorted(glob.glob('arb150/arb_b*.json'))]
    S = math.fsum(x[0] for x in a); rad = math.fsum(x[1] for x in a)
    th = float(pil[int(c)]['S_float']); mg = float(pil[int(c)]['rounding_margin'])
    mf = math.fsum(sums('f64_150/f64_b*.json', c))
    dd = [json.load(open(f))[c] for f in sorted(glob.glob('dd150/dd_b*.json'))]
    mdd = math.fsum([x[1] for x in dd] + [x[2] for x in dd]) if dd and len(dd[0]) > 2 else float('nan')
    print(f"{c:>4} {S:>16.9f} {rad/S:>10.1e} | {th/S-1:>10.2e} {mf/S-1:>9.2e} {mdd/S-1:>9.2e} | {mg/S:>14.3g} {mg/abs(th-S):>17.2e}")
    rows.append(dict(c=int(c), S=S, rad=rad, theirs=th, mine_f64=mf, mine_dd=mdd, margin=mg))
json.dump(rows, open('ev/analysis150.json', 'w'), indent=1)
print('full size: their S_float, margin, and mine (f64, dd) sums')
for c in cs:
    th = float(full[int(c)]['S_float']); mg = float(full[int(c)]['rounding_margin'])
    mf = math.fsum(sums('f64_550/f64_b*.json', c))
    print(c, f"theirs {th:.6f} margin {mg:.6g} margin/S {mg/th:.4g} mine f64 {mf:.6f} rel {mf/th-1:.2e}")
