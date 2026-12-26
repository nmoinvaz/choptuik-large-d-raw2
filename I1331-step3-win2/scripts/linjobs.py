# the linearity passes of a folder: of its largest and its smallest image, at 10 times the pass's own amplitude.
# linjobs.py FOLDER INITDIR JOBS
import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
folder, init, jobs = sys.argv[1:]
size = ns.image_sizes(np, folder, 4096)
lines = []
for name in (max(size, key=size.get), min(size, key=size.get)):
    eps = 10 * ns.load_run(np, f"{folder}/runbas_{name}_4096.npz")["meta"]["eps"]
    lines.append(f"lin_{name}_10x_4096 {folder}/basis_{name}.npz 4096 {init} {folder} {eps:.1e}")
    print(name, f"image {size[name]:.3g}, amplitude {eps:.1e}")
open(jobs, "w", newline="\n").write("\n".join(lines) + "\n")
