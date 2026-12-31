"""l = 1 rates near 0 and 1 at finite D from mode_scalar.py's pencil.  usage: boost.py J M STATE..."""
import sys, numpy as np
sys.path.insert(0, "/Users/nathan/Worktrees/choptuik-large-d/l2line/solver/inner_conv")
import mode_scalar as ms
J, M = int(sys.argv[1]), int(sys.argv[2])
for path in sys.argv[3:]:
    bg, B, S = ms.case(path, 1, J, M, "even")
    A = ms.pencil(S); U = ms.unused_blocks(S, J)
    w, V = ms.eig_shift(S, A, [0.02 + 0.01j, 0.98 + 0.01j], nev=6)
    for k in np.argsort(-w.real):
        if abs(w[k].imag) > 0.2 or not -0.4 < w[k].real < 1.3:
            continue
        c = ms.constraint_residuals(S, U, w[k], V[:, k], 6, 3)
        print(path.split("/")[-1], f"{w[k].real:+.9f} {w[k].imag:+.9f}i", " ".join(f"{a} {b:.1e}" for a, b in c.items()), flush=True)
