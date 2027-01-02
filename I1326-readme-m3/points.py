"""points.py K M OUT [--pieces=N]: march_start.py with M points in the march"""
import sys
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath")
import march_start as ms

k, M, out = int(ms.m.ARGS[0]), int(ms.m.ARGS[1]), ms.m.ARGS[2]
ms.m.POINTS[k] = M
data = ms.Data(k)
ms.fp.Saved = lambda path: data
ms.fp.start("march", out)
