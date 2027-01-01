"""CI's coverage rule (lean/review/ci_review.py) on a theorem list read from the sources instead of from Lean: do the
four names break or print anything CI would reject?  Run from lean/.  --mutate=ns looks them up in a wrong namespace."""
import glob, os, sys
sys.path.insert(0, "review")
import ci_review as C
ns = "DSS.Wrong" if "--mutate=ns" in sys.argv else "DSS.NKCenterData"
names = ["floor5", "omega_gap45", "control_gap45_not", "yBudget45_pos"]
cov, bad = C.load_coverage(C.COVERAGE)
breaks = C.break_targets(sorted(glob.glob("review/MustFail*.lean")), cov["target"])
printed = set()
for f in sorted(glob.glob("review/Axioms*.lean")):
    printed |= {l.split()[2] for l in open(f) if l.startswith("#print axioms ")}
fail = 0
for n in names:
    full = f"{ns}.{n}"
    mine = [f for f, _, t in breaks if f.endswith("MustFail_leanreal_3.lean") and t == full]
    listed = [k for k in ("unbroken", "unprinted") if full in cov.get(k, {})]
    ok = len(mine) == 1 and not listed
    fail += not ok
    print(f"{full}: broken in MustFail_leanreal_3 {len(mine)}, listed in coverage.txt {listed or 'no'}: {'ok' if ok else 'FAIL'}")
sys.exit(1 if fail or bad else 0)
