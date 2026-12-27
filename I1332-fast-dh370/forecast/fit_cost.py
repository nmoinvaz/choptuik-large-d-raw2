"""work model of one run from the profile: step 4.04 M J^2 + M^2 J mults, cone 3.5 M Jc^2 + M^3 Jc/3; seconds per work against bits"""
import csv, math, statistics as st
rows = list(csv.DictReader(open("/home/nathan/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy/data/cauchy_horizon.csv")))
def work(M, J, Jc, steps):
    return steps * (4.04 * M * J * J + M * M * J) + 3.5 * M * Jc * Jc + M ** 3 * Jc / 3
pts = []
for r in rows:
    M, J, Jc, steps, bits, sec = int(r["M"]), int(r["J"]), int(r["Jc"]), int(r["steps"]), int(r["bits"]), float(r["seconds"])
    if sec < 60: continue
    pts.append((bits, sec / work(M, J, Jc, steps) * 1e9, r))
print(len(pts), "runs of 60 s or more")
for lo, hi in ((0, 200), (200, 320), (320, 450), (450, 600), (600, 800), (800, 2000)):
    v = [p[1] for p in pts if lo <= p[0] < hi]
    if v: print(f"bits {lo}-{hi}: {len(v)} runs, ns per work unit: median {st.median(v):.0f}, min {min(v):.0f}, max {max(v):.0f}")
