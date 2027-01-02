import sys

sys.path.insert(0, 'C:/Users/nathan/Worktrees/choptuik-large-d/wip-i1331-aim3d4/solver/matter')
import aim_three_d4 as T  # noqa: E402

import gmpy2  # noqa: E402

gmpy2.get_context().precision = T.D4.OS.PREC
T.widen(6.0)
T.A.DDFlow(int(sys.argv[1]), cache='runs/cache')
print('cached')
