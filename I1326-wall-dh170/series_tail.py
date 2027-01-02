#!/usr/bin/env python3
"""series_tail.py STATE...: size of the cone series' coefficients of a flow state (last k unknowns of each piece), worst over the pieces"""
import sys, math
def load(p):
    t = open(p).read().split(); i = 2
    D = float(t[i]) + 2; h = float(t[i+2]); S = int(float(t[i+4])); i += 5
    sp = [float(x) for x in t[i:i+9]]; i += 9; k = int(sp[8]); pieces = []
    for _ in range(S):
        j, mm = int(t[i]), int(t[i+1]); i += 2
        v = [float(t[i+2*q]) for q in range(mm)]; i += 2*mm
        pieces.append((j, mm, v))
    return D, h, S, k, sp, pieces
for p in sys.argv[1:]:
    D, h, S, k, sp, pcs = load(p)
    worst = [0.0]*k
    for j, mm, v in pcs:
        for q, x in enumerate(v[mm-k:]): worst[q] = max(worst[q], abs(x))
    print("%s D %.5f h %.5f k %d k/(D-2) %.3f pieces %d" % (p.split('/')[-1], D, h, k, k/(D-2), S))
    print("  |c_j| max over pieces at j=", " ".join("%d:%.1e" % (q, worst[q]) for q in (0, 5, 10, 20, 30, 40, 45, 49)))
    # geometric rate of decay between j=20 and j=49
    if worst[20] > 0 and worst[49] > 0:
        print("  decay per term j 20..49: %.3f, tail/head %.1e" % ((worst[49]/worst[20])**(1/29), worst[49]/worst[0]))
