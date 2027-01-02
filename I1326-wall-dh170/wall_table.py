#!/usr/bin/env python3
"""wall_table.py RATES_DIR: per wall state, D, half period h, k/(D-2), the fastest rate and its growth over a half period"""
import re, sys, math, os
D = sys.argv[1]
walls = {2: ("18.895", "19.0256"), 3: ("16",), 4: ("11",), 5: ("9.375",), 1: ("10",)}
print("sol D h k/(D-2) top_rate growth_half_period=exp(top*h) sum_growth=exp(sum*h) n_rates")
for s, Ds in walls.items():
    for d in Ds:
        for g in ("G4", "G1", "G6"):
            p = f"{D}/s{s}_{d}_{g}.out"; st = f"{D}/s{s}_{d}_{g}.txt"
            if os.path.exists(p) and os.path.exists(st):
                t = open(st).read().split("\n"); h = float(t[2].split()[0]); Dd = float(t[1].split()[0]) + 2
                k = float(t[3].split()[-1])
                r = [float(m[1]) for m in map(re.compile(r"\s+rate (\S+) phase").match, open(p)) if m and float(m[1]) > 0.05]
                print(f"s{s} D {Dd:.4f} {g} h {h:.4f} k/(D-2) {k/(Dd-2):.3f} top {max(r):.4f} top*h {max(r)*h:.3f} exp {math.exp(max(r)*h):.1f} sum*h {sum(r)*h:.2f} n {len(r)}")
                break
