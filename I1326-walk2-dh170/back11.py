"""back11.py STATE --off=1e-5 --points=FILE -- log_inputs.py back with Newton's stop at 1e-11 instead of 1e-14 (the solve of solution 11 at D 25 stops at --tol=1e-11; its floor is 3e-12)"""
import sys
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/wip-i1326-walk2/solver/inner_conv")
import log_colloc as lc, log_inputs as li
old = lc.Log.newton
lc.Log.newton = lambda s, x, it=8, tol=1e-12, *a, **k: old(s, x, it, max(tol, 1e-11), *a, **k)
a = [v for v in sys.argv[1:] if not v.startswith("--")]; kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--"))
sys.exit(not li.back(a[0], float(kw.get("off", 1e-5)), float(kw.get("keep", 1e-29)), "save" in kw, kw.get("points")))
