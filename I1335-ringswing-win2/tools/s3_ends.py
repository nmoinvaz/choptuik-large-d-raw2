import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-ringswing/solver/newmath')
import ring_resonance as R
sol = R.Solution(3, 'D:/choptuik-ringswing-out/bg/lowall')
for k, D0, guess, which in R.LOW_ENDS[2:]:
    q, s = R.follow_ring(sol, D0); E = R.End(sol, 'ham'); E.lowest = 3.001
    r = E.solve((q['x'], q['y'], guess), 1.0, quiet=False)
    print(which, s, None if r is None else (r[0][2], R.rotation(r[1], r[2])), flush=True)
