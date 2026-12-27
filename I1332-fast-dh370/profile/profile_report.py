"""Splits the cProfile of solution 4, D 12, 64 points (prof_first.pstats) and counts multiplications per step."""
import pstats
J, Jc, M, steps = 77, 350, 64, 72
p = pstats.Stats('/home/nathan/Source/out-1332fast/prof_first.pstats')
t = {k[2]: v for k, v in p.stats.items()}
tot = p.total_tt
conv, solve, step, cone = t['conv'][3], t['solve'][3], t['step_series'][3], t['cone_series'][3]
tri = lambda n: n * (n + 1) // 2
step_conv = 7 * M * tri(J)            # p2, b x2, m, K, K.pt, g.p per order
step_conv += M * tri(J - 1)           # the K.q sum
step_mv = J * M * M
cone_conv = 5 * M * tri(Jc) + 2 * M * tri(Jc)  # p2 + rhs's four, K.pt, g.p
cone_solve = Jc * (M ** 3 // 3)
print(f"total {tot:.1f} s under cProfile")
print(f"step_series cum {step:.1f} s ({100*step/tot:.0f}%), cone_series cum {cone:.1f} s ({100*cone/tot:.0f}%), solve {solve:.1f} s")
print(f"mults per step: convs {step_conv}, matvec {step_mv}; x {steps} steps = {steps*(step_conv+step_mv)/1e6:.1f} M")
print(f"cone: convs {cone_conv/1e6:.1f} M, solves {cone_solve/1e6:.1f} M")
print(f"conv() total (both) {conv:.1f} s tottime+sum")
