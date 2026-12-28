"""work.py JOBS N THREADS: for each job the state with more harmonics, its data on the light cone, and the run out to the horizon"""
import concurrent.futures, os, subprocess, sys, time
W = os.path.expanduser("~/Worktrees/choptuik-large-d/d370-outer/solver/cauchy"); P = sys.executable; T = sys.argv[3]
for d in ("st2", "cone", "csv", "log"): os.makedirs(d, exist_ok=True)
def one(line):
    s, D, M, p, pts, J, Jc, tol, bits = line.split(); t = f"s{s}_D{D}_h{M}_{pts}"; out = f"csv/{t}.csv"; b = time.time(); st = f"st2/s{s}_D{D}_M{M}_J{p.split('_J')[1].split('_')[0]}.txt"
    if os.path.exists(out): return
    with open(f"log/{t}.log", "w") as f:
        def go(*a, **env): return subprocess.run(["nice", "-n", "8", "/usr/bin/timeout", "28800", *a], stdout=f, stderr=subprocess.STDOUT, env={**os.environ, **env}).returncode
        rc = 0
        while subprocess.run(["pgrep", "-f", f"rust_big .*{st} "], stdout=subprocess.DEVNULL).returncode == 0: time.sleep(20)
        if not os.path.exists(st): rc = go(P, "pad.py", "st/" + os.path.basename(p), f"st2/{t}.in", M) or go("./rust_big", f"st2/{t}.in", st, repr_n(D), "0", T, "12", "1e-30", LADDER_NUM="big")
        if not rc:
            with open("../data/cone_data.csv") as g, open(f"cone/{t}.csv", "w") as h: h.write("".join(l for i, l in enumerate(g) if i == 0 or l.startswith(f"{s},{D},")))
            rc = go(P, W + "/cone_states.py", "add", f"{s}:128:{st}", OUTER_CONE=os.path.abspath(f"cone/{t}.csv"))
        if not rc: rc = go(P, "-u", W + "/outer_patch.py", "run", f"{D}:128:{s}", *([] if pts == "128" else [f"--points={pts}"]), "--s0=0.12", f"--J={J}", f"--Jc={Jc}", f"--tol={tol}", f"--bits={bits}", "--send=12", "--fast", f"--threads={T}", f"--csv={out}",
                           OUTER_CONE=os.path.abspath(f"cone/{t}.csv"), OUTER_FAST=W + "/outer_fast/target/release/outerfast")
    with open("done.txt", "a") as f: f.write(f"{t} rc {rc} {time.time() - b:.0f} s {time.strftime('%H:%M', time.gmtime())}\n")
def repr_n(D):
    from decimal import Decimal; return str(Decimal(D) - 2)
with concurrent.futures.ThreadPoolExecutor(int(sys.argv[2])) as ex: list(ex.map(one, [v for v in open(sys.argv[1]) if v.strip()]))
open(sys.argv[1] + ".end", "w").write("end\n")
