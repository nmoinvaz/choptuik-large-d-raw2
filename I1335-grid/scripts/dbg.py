import sys, json, numpy as np
sys.argv = ["x", "--Jc=30","--Mc=23","--M2=9","--dN=40","--dL=30","--rho=1/36","--tol=1e-14","--errv=weighted","--Jc=40","--Mc=31","--M2=21","--dN=50","--dL=40","--tol=1e-14"]
from fractions import Fraction
from flint import arb
import importlib.util
def load(src, name):
    spec = importlib.util.spec_from_file_location(name, src); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
out = {}
for name, src in (("old", "/tmp/nk_point_b588.py"), ("new", "/tmp/nk_point_1b30.py")):
    mod = load(src, "m_" + name); e = 1 / (Fraction("10002") - 2)
    pt = mod.Point(arb(0), Fraction("1/36"), 14, 9, lambda *v: None); full, w, Eh = pt.load("~/in361box/centre_36_m131.json"); pt.defect(pt.real(full), w, Eh, True, 5); pt.st.derivative_fields()
    mt = mod.Matrices(pt.st, 14, pt.M2, pt.Lm, pt.N1, pt.tol); n = len(mt.jr); out[name] = mt, n
(mo, n), (mn, _) = out["old"], out["new"]
rng = np.random.default_rng(7); wt = rng.random(n)
a, b = mo.weighted(wt), mn.weighted(wt); idx = np.nonzero(a != b)[0]; print("columns differing", idx, a[idx], b[idx])
# the same weights as sums of the same per-row values
print("V equal", np.array_equal(mo.V, mn.V))
