import sys
sys.argv = ['x']
sys.path.insert(0, '/home/nathan/Worktrees/choptuik-large-d/wip-i89-far-box/solver/inner_conv')
import far_box_ends as fe, far_box_join as fj
from flint import ctx
ctx.prec = 200
u = fe.unique_d100()
print("D 100 unique radius", u["r_unique"], "lam old", u["lam"])
for M in (29, 33, 37, 41):
    k = fe.kappa_star(dict(J=90, M=M, lam=0.8), dict(J=90, M=33, lam=u["lam"]))
    print(f"new M {M}, lambda 0.8 -> old (M 33, lambda {u['lam']:.6f}): kappa {k:.6f}; dist 0 lets r_new reach {u['r_unique'] / k:.4e}")
