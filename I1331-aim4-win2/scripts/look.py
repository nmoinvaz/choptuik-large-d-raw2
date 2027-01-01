"""zeros of both ends of border runs: gap ratio, peak 2m/r, distances to solutions 1 and 2, difference of the ends"""
import sys, json, numpy as np
sys.path.insert(0, 'D:/Worktrees/choptuik-large-d/aim4/solver/matter')
import aim_tune_d4 as T, aim_tune as A
T.setup()
refs = dict(np.load(sys.argv[1]))
for d in sys.argv[2:]:
    E = {t: A.load_end(d.rsplit('/', 1)[0], d.rsplit('/', 1)[1], t) for t in ('lo', 'hi')}
    print(d, 'p lo', E['lo']['p_text'], 'hi', E['hi']['p_text'], E['lo']['why'], E['hi']['why'])
    n = max(len(E['lo']['u']), len(E['hi']['u']))
    for i in range(n):
        line = f'  zero {i + 1:2d}'
        for t, e in E.items():
            if i < len(e['u']):
                v = (e['S'][i], e['s'][i], e['gap'][i])
                d1, c1 = A.aligned(refs, 1, v)
                d2 = A.aligned(refs, 2, v)[0] if 'S2' in refs else np.nan
                line += f" | {t} ratio {e['gap'][i] / e['gap'][i - 1] if i else 0:.4f} 2m/r {e['peak'][i]:.3f} d1 {d1:.1e} d2 {d2:.1e}"
            else:
                line += f' | {t} -' + ' ' * 44
        if i < min(len(E['lo']['u']), len(E['hi']['u'])):
            line += f" | lo-hi {np.abs(E['lo']['S'][i] - E['hi']['S'][i]).max():.1e}"
        print(line)
