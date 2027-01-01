"""parting_look.py ROOT/NAME...: the difference of a border's two ends at every zero, its ratios, and each end's distances."""
import json
import sys

import numpy as np

sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter')
import aim_tune as AT  # noqa: E402

for run in sys.argv[1:]:
    root, name = run.split('/')
    j = json.load(open(f'{run}/border.json'))
    E = {k: AT.load_end(root, name, k) for k in ('lo', 'hi')}
    d = [float(np.abs(a - b).max()) for a, b in zip(E['lo']['S'], E['hi']['S'])]
    R = np.load(f"refs/refs3_J{j['J']}.npz")
    zeros = E['lo']
    near = []
    for i in range(len(d)):
        v = [AT.aligned(R, k, (zeros['S'][i], zeros['s'][i], zeros['gap'][i]))[0] for k in (1, 2, 3)]
        k = int(np.nanargmin(v)) if np.isfinite(v).any() else -1
        near.append(f'{k + 1}:{v[k]:.2g}' if k >= 0 else '-')
    print(f"== {run} p_lo {j['lo']} width {float(j['hi']) - float(j['lo']):.1e} {E['lo']['why']}/{E['hi']['why']}")
    for i, x in enumerate(d):
        ratio = x / d[i - 1] if i and d[i - 1] else float('nan')
        print(f'   zero {i + 1:2d} diff {x:.2e} ratio {ratio:8.2f} nearest {near[i]}')
