# for the D = 12 runs that differ with the wiggle limit at 0.002: the first zero that differs, against the zeros the border's two ends share
import json, sys
import numpy as np
exec(open('d12soon.py').read().split("refs, bad, seen")[0])
R = np.load(root + '/refs/refs_J80.npz')
for line in open('d12soon.log'):
    if 'DIFFERS' not in line:
        continue
    name, tag = line.split()[:2]
    d = f'{root}/g1/{name}'
    j, z = json.load(open(d + '/border.json')), np.load(f'{d}/{tag}.npz')
    f, number = (A.DDFlow(j['J'], cache='d12soon/cache'), gmpy2.mpfr) if j['dd'] else (A._flow(j['J']), float)
    F0 = A.start(R, f, j['sol'], j['mode'], j['eps'], j['margin'])
    r = A.evolve(f, f.load(F0, number(str(z['p_text']))), j['cut'], bh=j['bh'], aim=j['aim'], turned=j.get('mutate') == 'horizon')
    u = [q['u'] for q in r['zeros']]
    first = next((i for i, (a, b) in enumerate(zip(u, z['u'])) if a != b), min(len(u), len(z['u'])))
    shared = j['bracket'][-1]['shared']
    print(f"{name} {tag}: first differs at zero {first + 1}, ends share {shared}; {len(u)} zeros against {len(z['u'])}", flush=True)
