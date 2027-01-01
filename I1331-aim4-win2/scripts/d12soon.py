# reruns the two ends of every D = 12 border of out-aim12/g1 with the wiggle limit at 0.002 in place of 0.08 and compares the zeros
import glob, json, os, sys
import numpy as np

sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune as A, one_strength as OS
import gmpy2

root = 'C:/Users/nathan/Source/out-aim12'
gmpy2.get_context().precision = OS.PREC
A.SOON = 0.002
refs, bad, seen = {}, 0, 0
for path in sorted(glob.glob(root + '/g1/*/border.json')):
    j = json.load(open(path, encoding='utf-8'))
    if 'failed' in j:
        continue
    J = j['J']
    R = refs.setdefault('R', np.load(root + '/refs/refs_J80.npz'))
    if j['dd']:
        f = A.DDFlow(J, cache='C:/Users/nathan/Source/out-aim4/d12soon/cache')
        number = gmpy2.mpfr
    else:
        f, number = A._flow(J), float
    F0 = A.start(R, f, j['sol'], j['mode'], j['eps'], j['margin'])
    for tag in ('lo', 'hi'):
        z = np.load(os.path.join(os.path.dirname(path), tag + '.npz'))
        same_start = np.array_equal(F0, z['F0'])
        r = A.evolve(f, f.load(F0, number(str(z['p_text']))), j['cut'], bh=j['bh'], aim=j['aim'], turned=j.get('mutate') == 'horizon')
        u = np.array([q['u'] for q in r['zeros']])
        same = same_start and r['why'] == str(z['why']) and np.array_equal(u, z['u'])
        seen += 1
        bad += not same
        print(j['name'], tag, 'dd' if j['dd'] else 'float', 'same' if same else f"DIFFERS: {len(u)} zeros against {len(z['u'])}, {r['why']} against {z['why']}, start {same_start}", flush=True)
print(f'{seen} runs, {bad} differ')
sys.exit(bool(bad))
