"""solution 4 down in D, one D at a time, by log_chain.py walk; the harmonics per period grow, since the error left by the harmonics beyond M grows against their size: 10.4 periods
for 1e-7 at D 6.6, 11.5 at 6.3, about 11.7 at 6; stops before a D whose peak would pass 30 GB"""
import json, subprocess, sys, time, os
LAW = {5.75: 3.6, 5.3: 5.5, 4.93: 8.0, 4.6: 11.5, 6.6: 1.7, 6.3: 2.2, 6.0: 2.8, 5.5: 4.5, 5.1: 6.7, 4.75: 9.6, 4.45: 13.7, 4.2: 18.8, 4.0: 24.4}
PY = os.path.expanduser("~/Source/venv-1326k/bin/python")
def states():
    best = {}
    for r in map(json.loads, open("st/p4.jsonl")):
        if r["ok"] and r["tail_M"] < 1e-6 and float(r["D"]) <= 7: best[float(r["D"])] = r
    return best
for D, tries, harm in (("5.75", 0, 11), ("5.5", 6, 11.5), ("5.3", 0, 11.9), ("5.1", 6, 12.2), ("4.93", 0, 12.6), ("4.75", 6, 13), ("4.6", 0, 13.4), ("4.45", 6, 13.8)):
    b = states(); need = 1.5 * LAW[float(D)] * (harm / 9.5) ** 2; near = [b[d] for d in sorted(b)[:6]]; paths = ["st/" + r["state"] for r in near]
    paths = (paths + ["st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz", "st/t4_D8_M65_N124_1.3_0.0153_n1.npz"])[:6]
    print(time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "D", D, f"harm {harm}, expected peak {need:.1f} GB", "from", ",".join(r["D"] + ":" + str(r["M"]) for r in near), flush=True)
    if need > 30: print("STOP: over 30 GB"); break
    r = subprocess.run(["nice", "-n", "10", PY, "tool5/log_chain.py", "walk", "st/p4", D, ",".join(paths), f"--tries={tries}", f"--harm={harm}", "--fine", "--show"], timeout=4 * 3600)
    if r.returncode or float(D) not in states(): print("STOP: no state at D", D); break
print("exit")
