# no-solve test: the start that ladder_climb leap would give solution 100 from states up to a limit, against the solved one
import glob, os, shutil, sys
import numpy as np

OUT = "/Users/nathan/Source/out-k500"
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/wip-i1326-k500/solver/inner_conv")
import ladder_climb as L


class Stop(Exception):
    pass


def no_solve(*a):
    raise Stop


L.solve = no_solve
_, J, a, w, Y, _ = L.read(f"{OUT}/up/n100.txt")
M = Y.shape[1] * 2 - 1
A = abs(Y[0, 0])
_, _, _, w95, Y95, _ = L.read(f"{OUT}/up/n95.txt")
dw, dA = (w - w95) / 5, (A - abs(Y95[0, 0])) / 5
print(f"solved 100: omega {w:.9f} A {A:.9f}; one solution up: omega {dw:+.5f} A {dA:+.5f}; pass: both within 0.2 of that")
worst = 0
if "--mutate=state" in sys.argv:
    w, Y = w * 1.001, Y * 1.001
for near in ((50, 55, 60), (50, 55, 60, 65, 70), (55, 60, 65, 70), (50, 60, 70, 80), (60, 65, 70, 75, 80), (65, 70, 75, 80)):
    d = f"{OUT}/run/nosolve"
    for p in glob.glob(f"{d}/*"):
        os.remove(p)
    for m in near:
        os.symlink(f"{OUT}/up/n{m}.txt", f"{d}/n{m}.txt")
    L.OPT.clear()
    L.OPT["near"] = ",".join(map(str, near))
    try:
        L.leap(d, 100, M)
    except Stop:
        pass
    _, _, _, ws, Ys, _ = L.read(f"{d}/start100.txt")
    c, cs = Y[0], Ys[0]
    off = (ws - w) / dw, (abs(cs[0]) - A) / dA
    worst = max(worst, *map(abs, off))
    span = (np.sqrt(101) - np.sqrt(near[-1] + 1)) / (np.sqrt(near[-1] + 1) - np.sqrt(near[0] + 1))
    h = np.abs(cs - c)
    print(
        f"  near {near} (reach {span:.2f} spans): off {off[0]:+.3f} {off[1]:+.3f} steps; omega {ws - w:+.2e} (rel {(ws - w) / w:+.2e})  A {abs(cs[0]) - A:+.2e}  center harmonics: "
        f"largest difference {h.max() / A:.2e} of A, at harmonic {2 * h.argmax() + 1}; "
        + " ".join(f"{2 * i + 1}:{h[i] / abs(c[i]):.1e}" for i in (0, 1, 2, 5, 11))
    )
print(f"worst {worst:.3f} steps")
sys.exit(int(worst > 0.2))
