"""The table's rule for the known case's ellipses: each count is that of the table's zeros and gauge zeros inside, less poles.

usage: knownrings.py WORKTREE RINGS CSV. Exit 1 if an ellipse fails.
"""
import sys

sys.path.insert(0, f"{sys.argv[1]}/solver/rt")
import rt_shoot_modes as m  # noqa: E402

sys.exit(1 if m.check_rings(m.load(sys.argv[3]), m.load(sys.argv[2])) else 0)
