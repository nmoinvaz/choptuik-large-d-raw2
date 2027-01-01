# the D = 12 held-end controls with every zero counted: the longest stretch on solution 1 by aim_tune.py's own bar
import glob, json
import numpy as np
exec(open('d12soon.py').read().split("refs, bad, seen")[0])
R = np.load(root + '/refs/refs_J80.npz')
q1 = np.exp(-A.DELTA[1] / 2)
for limit in (0.08, 0.002):
    A.SOON = limit
    for d in sorted(glob.glob(root + '/g1/*_T*')):
        if d.endswith('.log'):
            continue
        j = json.load(open(d + '/border.json'))
        if 'failed' in j:
            print(limit, j['name'], 'no border')
            continue
        shared = None
        runs = {}
        for tag in ('lo', 'hi'):
            z = np.load(f'{d}/{tag}.npz')
            f = A._flow(j['J'])
            F0 = A.start(R, f, j['sol'], j['mode'], j['eps'], j['margin'])
            runs[tag] = A.evolve(f, f.load(F0, float(str(z['p_text']))), j['cut'], bh=j['bh'], aim=j['aim'], turned=j.get('mutate') == 'horizon')['zeros']
        n = 0
        for a, b in zip(runs['lo'], runs['hi']):
            if not np.abs(a['S'] - b['S']).max() < 0.01:
                break
            n += 1
        out = []
        for tag, zs in runs.items():
            on = []
            for i, v in enumerate(zs[:n]):
                g = A._flow(len(v['S']) - 1)
                m = float(R['C1']) * v['gap'] / np.exp(v['ls'])
                d1 = np.nan
                if m <= 1.0000001:
                    gr = A._flow(len(R['S1']) - 1); d = OS.bary(g.x, g.bw, m * gr.x) @ v['S'] - R['S1']
                    d1 = np.abs(d[gr.x <= float(R['x1'])]).max() / np.abs(R['S1']).max()
                on.append(bool(i and d1 < A.NEAR and abs(v['gap'] / zs[i - 1]['gap'] - q1) < A.NEAR_Q))
            out.append(A.longest(on)[0])
        print(limit, j['name'], f'shared {n} zeros, longest stretch on solution 1: {out}, bar HELD = {A.HELD}', flush=True)
