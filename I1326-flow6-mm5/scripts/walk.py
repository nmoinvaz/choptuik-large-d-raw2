#!/usr/bin/env python3
"""walk.py THREADS LOWEST_D: solution 6 downward in D on the first grid, each D from the polynomial through the five nearest solved ones.

State: walk/points.csv (rerun to resume). A step doubles (up to 0.1, or --max=) after two successes. It is halved when the predicted start's residual is above 1e-2 or Newton does not end
in SOLVED. It stops when a period misses its prediction by more than --miss (default 2e-3), or when the step falls below 0.01."""
import csv, os, subprocess, sys, time
from decimal import Decimal as Dec

O = "/Users/nathan/Source/out-flow6"
P = O + "/bin/flow_period"
G1 = "n0=20 nn=24 nf=18 k=50".split()
STEP, SMALL = Dec("0.1"), Dec("0.005")
NODES = 5
LARGEST = Dec(next((a.split("=")[1] for a in sys.argv if a.startswith("--max=")), STEP))
STOPS = [Dec(v) for v in ("7", "6", "5", "4.5", "4")]
FIELDS = ["D", "period", "start_period", "miss", "start_residual", "points_residual", "series_residual", "iterations", "seconds", "nodes", "pieces", "file"]


def env(th):
    return dict(os.environ, RAYON_NUM_THREADS=str(th), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def points():
    path = O + "/walk/points.csv"
    if not os.path.exists(path):
        rows = []
        for d in ("8.25", "8", "7.5", "7.4"):
            t = open(f"{O}/walk/s6_{d}.log").read()
            end = [l for l in t.split("\n") if l.startswith("SOLVED")][0].split()
            rows.append(dict.fromkeys(FIELDS, "") | {"D": d, "period": end[4], "pieces": "20", "file": f"walk/s6_{d}.txt"})
        save(rows)
    return list(csv.DictReader(open(path)))


def save(rows):
    with open(O + "/walk/points.csv", "w", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def say(*a):
    line = " ".join(str(v) for v in (time.strftime("%H:%M:%S", time.gmtime()), *a))
    print(line, flush=True)
    open(O + "/walk/progress.txt", "a").write(line + "\n")


def solve(th, start, out, log, d, pieces):
    """(period, start period, start residual, points, series, iterations) or (None, why)"""
    cmd = ["nice", "-n", "10", P, "solve", start, out, f"d={d}", *G1, "it=30", "tol=1e-13"] + ([f"pieces={pieces}"] if pieces else [])
    p = subprocess.Popen(cmd, cwd=O, env=env(th), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    first, its, res, r0 = None, 0, None, None
    with open(log, "w") as f:
        for line in p.stdout:
            f.write(line)
            f.flush()
            if " start period " in line:
                sp = line.split(" start period ")[1].split()[0]
            if line.startswith("  it "):
                its += 1
                if its == 1:
                    res = (line.split()[3], line.split("(points ")[1].split()[0], line.split(" series ")[1].split(")")[0])
                    if float(res[0]) > 1e-2:
                        p.kill()
                        p.wait()
                        return None, f"start residual {res[0]}"
            if line.startswith("  it ") and (float(line.split(" of ")[1].split()[0]) > 1 or float(line.split()[3]) > 30 * float(res[0])):
                p.kill()
                p.wait()
                return None, "it runs away: step above 1 or residual 30 times the start's"
            if line.startswith("SOLVED"):
                first = line.split()[4]
    p.wait()
    if first is None:
        return None, "not solved: " + open(log).read().strip().split("\n")[-1][:160]
    return first, sp, *res, its


def main():
    th, low = int(sys.argv[1]), Dec(sys.argv[2])
    miss_max = next((float(a.split("=")[1]) for a in sys.argv if a.startswith("--miss=")), 2e-3)
    rows = points()
    step, pieces, good = Dec(next((a.split("=")[1] for a in sys.argv if a.startswith("--step=")), STEP)), None, 0
    while True:
        last = min(Dec(r["D"]) for r in rows)
        if last <= low:
            say("DONE", last)
            return
        d = max([last - step, low] + [s for s in STOPS if s < last])
        near = sorted(rows, key=lambda r: abs(Dec(r["D"]) - d))[:NODES]
        tag = f"walk/s6_{d.normalize():f}"
        t0 = time.time()
        q = subprocess.run(["nice", "-n", "10", P, "predict", tag + "_start.txt", *[r["file"] for r in near], f"d={d}", "cmin=-2"], cwd=O, env=env(th), capture_output=True, text=True)
        if q.returncode:
            r = (None, "predict failed: " + q.stderr.strip()[-200:])
        else:
            r = solve(th, tag + "_start.txt", tag + ".txt", O + "/" + tag + ".log", d, pieces)
        if r[0] is None:
            say("HALVE", f"D {d}", f"step {d - last}", r[1])
            step, good = (last - d) / 2, 0
            if step < SMALL:
                say("STOP step below 0.01 at D", d)
                sys.exit(1)
            continue
        period, sp, res, pts, ser, its = r
        miss = float(Dec(period) - Dec(sp))
        row = {"D": f"{d.normalize():f}", "period": period, "start_period": sp, "miss": f"{miss:.2e}", "start_residual": res, "points_residual": pts,
               "series_residual": ser, "iterations": its, "seconds": f"{time.time() - t0:.0f}", "nodes": " ".join(v["D"] for v in near), "pieces": pieces or 20, "file": tag + ".txt"}
        say("POINT", f"D {row['D']}", f"period {float(period):.10f}", f"miss {miss:+.2e}", f"start residual {res}", f"it {its}", f"{row['seconds']} s")
        if abs(miss) > miss_max:
            say("STOP miss above", miss_max, "at D", d)
            sys.exit(1)
        rows.append(row)
        save(rows)
        good += 1
        if good >= 2:
            step, good = min(LARGEST, step * 2), 0


main()
