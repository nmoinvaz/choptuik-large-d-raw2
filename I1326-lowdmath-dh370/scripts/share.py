"""the share of dd_matmul in the wall time of one factorization and step: solution 6, D 10, M 81"""
import sys, time; sys.path.insert(0, sys.argv[1]); import multidouble as md, numpy as np
real = md.dd_matmul; T = []
def timed(*a, **k): t = time.perf_counter(); r = real(*a, **k); T.append((t, time.perf_counter())); return r
md.dd_matmul = timed; import log_chain as ch, log_colloc as lc
s, x = lc.load(sys.argv[2], ch.Pieces); s.join(x); f = s.res(x)
def union(): 
    u = 0; e = 0
    for a, b in sorted(T): u += max(0, b - max(a, e)); e = max(e, b)
    return u
t0 = time.perf_counter(); T.clear(); f, J = s.res(x, True); t1 = time.perf_counter(); a = union(); T.clear(); F = s.factors(J, 2 * s.K + 30); d = F.solve(-f); t2 = time.perf_counter(); b = union()
print(f"M {s.M} {s.degrees}: tangent {t1 - t0:.1f} s, of it dd_matmul {a:.1f}; factors and step {t2 - t1:.1f} s, of it {b:.1f}; share {(a + b) / (t2 - t0):.0%}; {F.info}")
