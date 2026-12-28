import sys; sys.argv = ["x"]
exec(open("table.py").read().split('if __name__')[0])
E_lo, E_hi = 1 / 173, 1 / 98
def minN(name, e1, e2, mode, target=1.5):
    for N in range(9, 121):
        r = row(name, e1, e2, N, mode)
        if r["m5"] >= target and r["m"] >= target: return r
    return None
out = []
for mode in ("rho3", "bfix"):
    print("mode", mode)
    one = minN("one D100-175", E_lo, E_hi, mode); print(one); out.append(one)
    for Ds in (110, 115, 120, 130):
        es = 1 / (Ds - 2); r1 = minN(f"D100-{Ds}", es, E_hi, mode); r2 = minN(f"D{Ds}-175", E_lo, es, mode)
        print(r1); print(r2)
        if r1 and r2: print("   total nodes", r1["N"] + r2["N"], f"hours at 5203 s per node: {(r1['N'] + r2['N']) * 5203 / 3600:.1f}")
        out += [r1, r2]
import json; json.dump(out, open("table.json", "w"), indent=0)
