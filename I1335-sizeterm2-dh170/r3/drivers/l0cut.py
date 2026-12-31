"""(l0cut) The right side of the l = 0 (1, 1) matching: centre leg part, cone leg part, the sources on the nodes and the circle, and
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
for W in (6, 8, 12, 16):
    print("width %d: |Zc| %.4e" % (W, np.linalg.norm(sm.centre_leg_src(p, nu, {}, (lambda src: (lambda x: (p.matrix(x, nu), src(x))))(sm.Source(p, xs, bn, width=W)))[0][:, -1])), flush=True)
for cut in (0.001, 0.01, 0.05):
    b = bn.copy()
    b[xs < cut] = 0
    src = sm.Source(p, xs, b)
    print("sources below x %g set to 0: |Zc| %.4e" % (cut, np.linalg.norm(sm.centre_leg_src(p, nu, {}, lambda x: (p.matrix(x, nu), src(x)))[0][:, -1])), flush=True)
src = sm.Source(p, xs, 0 * bn)
print("all sources 0 (control): |Zc| %.4e" % np.linalg.norm(sm.centre_leg_src(p, nu, {}, lambda x: (p.matrix(x, nu), src(x)))[0][:, -1]), flush=True)
