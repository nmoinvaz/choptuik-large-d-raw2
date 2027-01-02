#!/usr/bin/env python3
"""reasons.py LOG...: one line per solve of a walk log: start, step, iterations, end and why it ended"""
import re, sys, os
IT = re.compile(r"\s+it (\d+) residual (\S+) \(points (\S+) series (\S+)\) -> (\S+) step (\S+) of (\S+) dh")
out = []
for f in sys.argv[1:]:
    blocks = open(f).read().split("\n$ ")
    states = None
    for b in blocks:
        L = b.split("\n")
        cmd = L[0].split()
        if "predict" in cmd:
            st = [c for c in cmd[cmd.index("predict") + 2:] if "=" not in c]
            d = float([c for c in cmd if c.startswith("d=")][0][2:])
            ds = [float(re.search(r"_([0-9.]+)_G", s)[1]) for s in st]
            states = (d, ds)
        if "solve" in cmd:
            its = [m.groups() for m in map(IT.match, L) if m]
            end = next((l for l in L if l.startswith(("SOLVED", "NOT SOLVED"))), "")
            trail = [l for l in L if l.startswith("#")]
            hdr = "".join(l for l in L if "start period" in l)
            if not its: continue
            res = [float(i[1]) for i in its]
            fin = float(its[-1][4])
            killed = any("killed" in l for l in trail)
            lam = [float(i[5]) for i in its]
            if end.startswith("SOLVED"): why = "solved"
            elif min(res + [fin]) < 1e-22: why = "floor"
            elif killed: why = "killed by the walker"
            elif len(its) >= 10: why = "iteration cap" + (" (residual falling fast)" if fin < 1e-4 and fin < 0.1 * res[-1] else "")
            else: why = "newton stopped (line search)"
            d, ds = states or (0, [])
            out.append((os.path.join(os.path.basename(os.path.dirname(f)), os.path.basename(f)), d, d - ds[-1] if ds else 0, len(ds), res[0], float(its[0][3]), float(its[0][2]), len(its), fin, lam[-1], why))
print("log,D,step,states,R0,R0_series,R0_points,iters,final,last_lam,why")
for o in out: print("%s,%g,%.4f,%d,%.2e,%.1e,%.1e,%d,%.2e,%.3f,%s" % o)
