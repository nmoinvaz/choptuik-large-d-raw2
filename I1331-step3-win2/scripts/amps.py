# one amplitude per basis function, 3e-8 / max|image|, and the job list: amps.py SIZES INITDIR OUTDIR JOBS
# SIZES: the folder whose passes give the images' sizes (4096 cells); a degree it lacks takes its largest degree's size
# times (k / that degree)^4
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
sizes, init, out, jobs = sys.argv[1:]
W = ns.basis_images(np, sizes, 4096, project=False)[1]
size = {k: float(np.abs(W[k]).max()) for k in W}
lines = []
for c in (8192, 4096, 2048):
    for k in range(14):
        for f in "qr":
            have = max(j for g, j in size if g == f and j <= k)
            eps = 3e-8 / (size[f, have] * (k / have if have else 1.0) ** 4)
            lines.append(f"runbas_{f}{k}_{c} {out}/basis_{f}{k}.npz {c} {init} {out} {eps:.1e}")
open(jobs, "w", newline="\n").write("\n".join(lines) + "\n")
print(len(lines), "jobs; amplitudes", f"{min(float(l.split()[-1]) for l in lines):.1e}", "to", f"{max(float(l.split()[-1]) for l in lines):.1e}")
