import sys, pickle
sys.path.insert(0, '.')
import sympy as sp
import axi_eqs as A
from axi_eqs import *
E = A.jets()
sol = A.derive(E)
pickle.dump((E, sol), open('D:/choptuik-axicollapse-out/work/sol.pkl', 'wb'))
two = {n: 2}
P = A.paper_sources()
lower = {J("gam", "r"): sol["gam_r"].xreplace(two), J("gam", "ry"): dword(sol["gam_r"], "y").xreplace(two),
         J("b", "rr"): sol["b_rr"].xreplace(two), J("b", "rry"): dword(sol["b_rr"], "y").xreplace(two)}
lhs = J("Xf") + r * sol["Xf_r"].xreplace(two)
e = lhs - (P["Sf"].xreplace(lower) + J("B") * J("f", "r"))
for seed in (1,2,3):
    pt = A.random_point([e], seed)
    v = e.xreplace(pt)
    print(seed, sp.N(v, 80, maxn=2000))
num = sp.together(e)
nu, de = sp.fraction(num)
nu = sp.expand(sp.powsimp(sp.expand(nu), deep=True))
print(len(nu.args))
print(sp.factor_terms(nu) if len(nu.args) < 40 else sp.collect(nu, [J('f'), J('f','y'), J('f','r')]).args[:10])
