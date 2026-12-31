import sys, pickle
sys.path.insert(0, '.')
import sympy as sp
from axi_eqs import *
src = pickle.load(open('D:/choptuik-axicollapse-out/work/src.pkl', 'rb'))
sig = {"gam": src["gam"], "b": src["b"], "B": src["B"], "f": src["f"], "psi": src["psi"]}
q = sp.Symbol("S")
for k, v in sig.items():
    num, den = sp.fraction(sp.together(sp.powsimp(v, deep=True)))
    den = sp.factor(den)
    jets = [s for s in (num.free_symbols) if s.name not in ("y", "n", "pi")]
    num = sp.powsimp(sp.expand(sp.powsimp(sp.expand(num, power_exp=False), deep=True), power_exp=False))
    terms = {}
    for t in sp.Add.make_args(num):
        c, m = sp.S(1), sp.S(1)
        for f in sp.Mul.make_args(t):
            base = f.as_base_exp()[0]
            if base.free_symbols and all(s.name not in ("y", "n") for s in base.free_symbols) and base != sp.pi:
                m *= f
            else:
                c *= f
        terms[m] = terms.get(m, 0) + c
    print("=====", k, "den =", den, " monomials", len(terms))
    for m, c in sorted(terms.items(), key=lambda t: str(t[0])):
        fc = sp.factor(c)
        if fc != 0:
            print("  ", m, " :: ", fc)
