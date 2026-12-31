"""(l0blk) The right side of the l = 0 (1, 1) matching: centre leg part, cone leg part, the sources on the nodes and the circle, and
the cone series of the particular solution by order.
    l0src.py STATE J WORK GUESS"""
import sys
import numpy as np
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/sizeterm2/solver/newmath")
import size_match as sm
import size_term as st

state, J, work, guess = sys.argv[1], int(sys.argv[2]), sys.argv[3], complex(sys.argv[4])
ch = sm.Chain(state, J, 36, guess, work=work, procs=1)
ch.orders()
ch.round()
o, p, xs, bg = ch.o, ch.P[0], ch.o.m.xs, ch.P[0].bg
ab, nu = (1, 1), 2 * ch.m.lam.real
nodes, circ = sm.stack_rows(o, 0, ab)
bn = np.array([sm.matrix_b0(p, float(x), nu, sm.round_rows(p, float(x), {k: v[i] for k, v in nodes.items()},
                                                          sm.st.background_dict(bg, float(x))[2]))[1] for i, x in enumerate(xs)])
bc = np.array([sm.matrix_b0(p, complex(1 - u), nu, sm.round_rows(p, complex(1 - u), {k: v[j] for k, v in circ.items()},
                                                                sm.st.background_dict(bg, complex(1 - u))[2]))[1]
               for j, u in enumerate(p.circle)])
print("J %d  nodes %d  circle %d" % (J, len(xs), len(bc)))
print("source on nodes, max |bn| at x:", " ".join("%.3g:%.3e" % (xs[i], np.abs(bn[i]).max()) for i in range(0, len(xs), max(1, len(xs) // 8))))
print("source on circle: max |bc| %.3e  min over ring points of max|bc_j| %.3e" % (np.abs(bc).max(), np.abs(bc).max(axis=1).min()))
src = sm.Source(p, xs, bn)
Zc, _ = sm.centre_leg_src(p, nu, {}, lambda x: (p.matrix(x, nu), src(x)))
v = Zc[:, -1]
print("|Zc| %.4e" % np.linalg.norm(v))
for i, f in enumerate(("H0", "H2", "chi", "z")):
    seg = v[p.off[i]:p.off[i + 1]]
    h = p.harm[f] if f != "z" else p.harm["chi"]
    print("block %-3s |v| %.3e  harmonics m (|v_m|): %s" % (f, np.linalg.norm(seg), " ".join("%d:%.1e" % (m, abs(a)) for m, a in zip(h, seg) if abs(a) > 0.02 * np.abs(v).max())), flush=True)
