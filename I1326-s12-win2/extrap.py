"""Delta of solution 12 below D 25 by polynomials in x = 1/(D-2) through the solved points nearest D 25: a spread over orders, not a solution"""
import json, numpy as np
P = {float(r["D"]): float(r["Delta"]) for r in map(json.loads, open("walk12/walk.jsonl"))}
P[25.0] = 3.407245705        # log_chain.py, chain/D25_conv.log
Ds = sorted(P)
law = {r.split(",")[0]: [float(v) for v in r.split(",")[1:]] for r in open("D:/Worktrees/choptuik-large-d/s12/solver/inner_conv/data/s12_forecast.csv").read().split()[1:]}
for D in (24, 23, 22, 21, 20):
    got = []
    for k in (4, 5, 6, 7, 8):
        xs = np.array([1 / (d - 2) for d in Ds[:k]]); w = [np.prod([(1 / (D - 2) - b) / (u - b) for b in xs if b != u]) for u in xs]
        got.append(float(np.dot(w, [P[d] for d in Ds[:k]])))
    print(D, " ".join(f"k{k} {v:.5f}" for k, v in zip((4, 5, 6, 7, 8), got)), " forecast", law.get(str(D)))
print("points used:", Ds[:8])
