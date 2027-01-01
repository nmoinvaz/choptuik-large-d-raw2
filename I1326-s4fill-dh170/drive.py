#!/usr/bin/env python3
"""drive.py OUT SOL D [--ctl=scale:1.05|wrongD:D2] [--exclude=D,D] [--n=6] [--solved=1: solved states only] [--core=N: taskset -c N] [--iter=N: Jacobians, default 16] [--accept=a: keep the last stage converged with Delta's error below a] [--resume=STATE: start from STATE, no prediction] [--auto=1: the start by scan_start.py] [--maxF=X: exit 3 when the best start's max|F| is above X] [--pool=0: keep a solved state out of the pool] [--tag=NAME]

One point of the fill: the start is predicted by rtshoot predict (order n in 1/D, taper 32) from the n states of OUT/pool nearest in 1/D, solved ones
OUT/pool/<SOL>_<D>.rts and mapped log-grid starts OUT/pool/<SOL>_map_<D>.rts, then solved by rtshoot newton with the task's settings, one thread, nice 10.
The solved state goes to OUT/st/<SOL>/<D>.rts (a control to OUT/ctl/), the log beside it.  Exit 0 only when the solve ended SOLVED.
"""
import glob
import os
import re
import shutil
import subprocess
import sys

EXE = os.environ.get("RTSHOOT", "/home/nathan/Source/out-s4fill/target-native/quick/rtshoot")
out, sol, D = sys.argv[1:4]
opt = dict(a[2:].split("=", 1) for a in sys.argv[4:] if a.startswith("--") and "=" in a)
n = int(opt.get("n", 6))
excl = {float(x) for x in opt.get("exclude", "").split(",") if x}
pool = []
for p in glob.glob(f"{out}/pool/{sol}_*.rts"):
    m = re.fullmatch(rf"{sol}_(map_)?([0-9.]+)\.rts", os.path.basename(p))
    if m and float(m[2]) != float(D) and float(m[2]) not in excl and not (m[1] and "solved" in opt): pool.append((float(m[2]), p, bool(m[1])))
near = sorted(pool, key=lambda s: abs(1 / s[0] - 1 / float(D)))[:n]
if len(near) < n and "auto" not in opt: raise SystemExit(f"{len(near)} states: too few")
ctl = opt.get("ctl")
tag = opt.get("tag", D)
d = f"{out}/ctl/{sol}" if ctl else f"{out}/st/{sol}"
os.makedirs(d, exist_ok=True)
env = {**os.environ, "RAYON_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1"}
pre = f"{d}/pre_{tag}.rts"
pin = ["taskset", "-c", opt["core"]] if "core" in opt else []
if "resume" in opt:   # the last iterate of a run that hit its step cap is the start
    near = []
    pre = opt["resume"]
elif "auto" in opt:   # the variant of the start with the smallest max|F|, scored without the answer
    sc = subprocess.run([sys.executable, f"{os.path.dirname(os.path.abspath(__file__))}/scan_start.py", out, sol, D, f"--best={pre}", "--near=1/D", "--top=3"]
                        + ([f"--exclude={opt['exclude']}"] if "exclude" in opt else []) + (["--solved=1"] if "solved" in opt else []), capture_output=True, text=True, env=env)
    open(f"{d}/pre_{tag}.log", "w").write(sc.stdout + sc.stderr)
    print(f"D {D}: " + [l for l in sc.stdout.splitlines() if l.startswith("best")][0], flush=True)
    near = []
    if "maxF" in opt and float(re.search(r"best: max\|F\| ([0-9.e+-]+)", sc.stdout)[1]) > float(opt["maxF"]):
        print(f"D {D}: start above --maxF={opt['maxF']}, not solved", flush=True)
        sys.exit(3)
cmd = [EXE, "predict", pre, *[p for _, p, _ in sorted(near)], f"--to={D}", "--by=1/D", "--taper=32"]
code = 0
if not near:
    pass
else:
  with open(f"{d}/pre_{tag}.log", "w") as f:
    print(" ".join(cmd), file=f, flush=True)
    code = subprocess.run([*pin, "nice", "-n", "10", *cmd], stdout=f, stderr=subprocess.STDOUT, env=env).returncode
  print(f"D {D}: predict from {[(a, 'map' if m else 'solved') for a, _, m in sorted(near)]} exit {code}", flush=True)
if code: sys.exit(code)
start = pre
if ctl:
    kind, v = ctl.split(":")
    if kind == "scale":      # every field times v
        import numpy as np
        sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/s4fill/solver/rt")
        from rt_shoot import read, write
        h, z = read(pre)
        start = f"{d}/start_{tag}.rts"
        write(start, float(D), h["M"], h["nodes"], [float(v) * sum(z)])
    elif kind == "wrongD":   # the fields of the state at D v, labelled D
        sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/s4fill/solver/rt")
        from rt_shoot import read, write
        h, z = read(glob.glob(f"{out}/pool/{sol}_{v}.rts")[0])
        start = f"{d}/start_{tag}.rts"
        write(start, float(D), h["M"], h["nodes"], [sum(z)])
log = f"{d}/{tag}.log"
dst = f"{d}/{tag}.rts"
cmd = [EXE, "newton", start, dst + ".new", "--kc=192", "--ks=240", "--weak=224", "--fast=1", f"--iter={opt.get('iter', 16)}", "--noise=1e-12,1e-19,1e-26", "--tau_c=1e-9",
       "--pass=1e-4", "--tol=1e-8", "--full=1"] + ([f"--accept={opt['accept']}"] if "accept" in opt else [])
with open(log, "w") as f:
    print(" ".join(cmd), file=f, flush=True)
    code = subprocess.run([*pin, "nice", "-n", "10", *cmd], stdout=f, stderr=subprocess.STDOUT, env=env).returncode
text = open(log).read()
m = re.search(r"^SOLVED.*", text, re.M)
print(f"D {D} {tag}: newton exit {code}: {m[0][:230] if m else 'not SOLVED'}", flush=True)
if code == 0 and m and os.path.exists(dst + ".new"):
    os.replace(dst + ".new", dst)
    if not ctl and "pool" not in opt: shutil.copy(dst, f"{out}/pool/{sol}_{tag}.rts")
sys.exit(0 if code == 0 and m else 1)
