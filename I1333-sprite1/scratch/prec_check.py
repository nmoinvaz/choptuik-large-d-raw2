"""prec_check.py: the pair of r_1 at D 12 at 400 and 900 bits, K 80"""
import sys
sys.argv = ["x", "--prec=400"]
sys.path.insert(0, "~/wwinding/solver/newmath")
import no_echo_pairs as P
from flint import ctx
for prec in (400, 900):
    ctx.prec = prec
    r, f = P.build(10.0, 1, 80); z = P.newton(f, complex(-2.5206, 0.3562)); print(prec, f"{float(r):.15f}", z, flush=True)
