#!/usr/bin/env python3
"""scan_start.py OUT SOL D [--exclude=D,D] [--solved=1] [--truth=STATE] [--near=1/D,D,ln] [--best=FILE] [--ns=6,7,8,9] [--tapers=16,32,64]

Variants of the start at D (states by nearness in D, 1/D or ln(D - 2); n states; --by; --taper), each scored by `rtshoot resid` (max|F|, constraint)
without the answer; with --truth the period's distance from the truth's is printed too.  Writes the variants to OUT/scan/<SOL>_<D>/.
"""
import glob, itertools, os, re, subprocess, sys, math
EXE = os.environ.get("RTSHOOT", "/home/nathan/Source/out-s4fill/target-native/quick/rtshoot")
out, sol, D = sys.argv[1:4]
opt = dict(a[2:].split("=", 1) for a in sys.argv[4:] if a.startswith("--") and "=" in a)
excl = {float(x) for x in opt.get("exclude", "").split(",") if x}
D = float(D)
pool = []
for p in glob.glob(f"{out}/pool/{sol}_*.rts"):
    m = re.fullmatch(rf"{sol}_(map_)?([0-9.]+)\.rts", os.path.basename(p))
    if m and float(m[2]) != D and float(m[2]) not in excl and not (m[1] and "solved" in opt): pool.append((float(m[2]), p))
env = {**os.environ, "RAYON_NUM_THREADS": "1"}
d = f"{out}/scan/{sol}_{D:g}"; os.makedirs(d, exist_ok=True)
truth = None
if "truth" in opt:
    r = subprocess.run([EXE, "resid", opt["truth"]], capture_output=True, text=True, env=env).stdout
    truth = float(re.search(r"Delta ([0-9.]+)", r)[1])
dist = {"D": lambda x: abs(x - D), "1/D": lambda x: abs(1 / x - 1 / D), "ln": lambda x: abs(math.log(x - 2) - math.log(D - 2))}
rows = []
for near, n, by, taper in itertools.product(opt.get("near", "1/D,D,ln").split(","), [int(x) for x in opt.get("ns", "6,7,8,9").split(",")], ("1/D", "eps"), [int(x) for x in opt.get("tapers", "16,32,64").split(",")]):
    sel = sorted(pool, key=lambda s: dist[near](s[0]))[:n]
    if len(sel) < n: continue
    f = f"{d}/{near.replace('/', '')}_{n}_{by.replace('/', '')}_{taper}.rts"
    c = subprocess.run([EXE, "predict", f, *[p for _, p in sorted(sel)], f"--to={D}", f"--by={by}", f"--taper={taper}"], capture_output=True, text=True, env=env)
    if c.returncode: continue
    r = subprocess.run([EXE, "resid", f], capture_output=True, text=True, env=env).stdout
    mF, de = re.search(r"max\|F\| ([0-9.e+-]+); Delta ([0-9.]+)", r).groups()
    con = re.search(r"constraint ([0-9.e+-]+),", r)[1]
    rows.append((float(mF), near, n, by, taper, float(con), float(de), [s[0] for s in sorted(sel)]))
rows.sort()
for mF, near, n, by, taper, con, de, st in rows[:int(opt.get("top", 15))]:
    print(f"max|F| {mF:.1e} con {con:.1e} near {near:4s} n {n} by {by:3s} taper {taper:2d}" + (f" dDelta {de - truth:+.1e}" if truth else f" Delta {de:.9f}") + f" {st}")
print(len(rows), "variants")
if "best" in opt and rows:
    import shutil
    mF, near, n, by, taper, con, de, st = rows[0]
    shutil.copy(f"{d}/{near.replace('/', '')}_{n}_{by.replace('/', '')}_{taper}.rts", opt["best"])
    print(f"best: max|F| {mF:.1e} con {con:.1e} n {n} by {by} taper {taper} states {st}")
