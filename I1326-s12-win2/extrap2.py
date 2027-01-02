"""Delta of solution 12 at D 20.5 and 20 by polynomials in 1/(D - 2) through the solved points nearest them: a spread over orders, not a solution"""
import json, numpy as np
P = {25.0: 3.4072458344345, 24.5: 3.469921186101, 24.0: 3.535846665048, 23.0: 3.678495919762, 22.0: 3.837581372961, 21.0: 4.016087639526}
P.update({float(r["D"]): float(r["Delta"]) for r in map(json.loads, open("walk12/walk.jsonl")) if 26 <= float(r["D"]) <= 30})
Ds = sorted(P)
for D in (21, 20.5, 20):
    got = []
    for k in (4, 5, 6, 7, 8):
        near = [d for d in Ds if d != D][:k]
        xs = np.array([1 / (d - 2) for d in near]); w = [np.prod([(1 / (D - 2) - b) / (u - b) for b in xs if b != u]) for u in xs]
        got.append(float(np.dot(w, [P[d] for d in near])))
    print(D, " ".join(f"k{k} {v:.6f}" for k, v in zip((4, 5, 6, 7, 8), got)), f" solved {P[D]:.6f}" if D in P else "")
for D, lo in ((22, 23), (21, 22), (20, 22)):
    for k in (4, 5, 6):
        near = [d for d in Ds if d >= lo][:k]
        xs = np.array([1 / (d - 2) for d in near]); w = [np.prod([(1 / (D - 2) - b) / (u - b) for b in xs if b != u]) for u in xs]
        print(f"D {D} from D >= {lo}, k{k}: {float(np.dot(w, [P[d] for d in near])):.6f}", f" solved {P[D]:.6f}" if D in P else "")
