"""solution 4 down in D, one D at a time, by log_chain.py walk; stops before a D whose peak would pass 30 GB"""
import json, subprocess, sys, time, os
LAW = {6.6: 1.7, 6.3: 2.2, 6.0: 2.8, 5.5: 4.5, 5.1: 6.7, 4.75: 9.6, 4.45: 13.7, 4.2: 18.8, 4.0: 24.4}
PY = os.path.expanduser("~/Source/venv-1326k/bin/python")
def states():
    best = {}
    for r in map(json.loads, open("st/p4.jsonl")):
        if r["ok"] and r["M"] >= 65 and float(r["D"]) <= 7: best[float(r["D"])] = r
    return best
for D, tries in (("6", 0), ("5.5", 6), ("5.1", 6), ("4.75", 0), ("4.45", 6), ("4.2", 0), ("4", 6)):
    b = states(); last = b[min(b)]; ratio = max(r["GB"] / LAW[d] for d, r in b.items() if d in LAW); need = ratio * LAW[float(D)]
    near = [b[d] for d in sorted(b)[:5]]; paths = ["st/" + r["state"] for r in near]
    if len(paths) < 5: paths.append("st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz")
    print(time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "D", D, f"expected peak {need:.1f} GB", "from", ",".join(r["D"] for r in near), flush=True)
    if need > 30: print("STOP: over 30 GB"); break
    r = subprocess.run(["nice", "-n", "10", PY, "tool5/log_chain.py", "walk", "st/p4", D, ",".join(paths), f"--tries={tries}", "--fine", "--show"], timeout=4 * 3600)
    if r.returncode or float(D) not in states(): print("STOP: no state at D", D); break
print("exit")
