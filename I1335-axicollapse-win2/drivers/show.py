import sys, pickle
sys.path.insert(0, '.')
import sympy as sp
from axi_eqs import *
E, sol = pickle.load(open('D:/choptuik-axicollapse-out/work/sol.pkl', 'rb'))
src = integrands(sol)
pickle.dump(src, open('D:/choptuik-axicollapse-out/work/src.pkl', 'wb'))
for k, v in src.items():
    print("=====", k, sp.count_ops(v), sorted(s.name for s in v.free_symbols))
    print(v if sp.count_ops(v) < 700 else str(v)[:3000])
