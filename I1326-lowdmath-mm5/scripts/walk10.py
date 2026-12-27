"""solution 4 down in D from 5.75 in halved steps, one D at a time, by log_chain.py walk; stops before a D whose peak would pass 30 GB"""
import json, subprocess, time, os
LAW = {5.62: 4.0, 5.5: 4.5, 5.39: 5.1, 5.28: 5.7, 5.18: 6.3, 5.08: 6.9, 5.0: 7.5}
PY = os.path.expanduser("~/Source/venv-1326k/bin/python"); T = os.environ["RAYON_NUM_THREADS"]
for D, tries, harm in (("5.62", 0, 11.2), ("5.5", 6, 11.5), ("5.39", 0, 11.8), ("5.28", 0, 12), ("5.18", 6, 12.2), ("5.08", 0, 12.4), ("5", 6, 12.6)):
    need = 1.5 * LAW[float(D)] * (harm / 9.5) ** 2; print(time.strftime("%Y-%m-%d %H:%M", time.gmtime()), "D", D, f"harm {harm}, expected peak {need:.1f} GB, {T} threads", flush=True)
    if need > 30: print("STOP: over 30 GB"); break
    r = subprocess.run(["nice", "-n", "10", PY, "tool6/log_chain.py", "walk", "st/p4", D, "st/p4.jsonl,st/n4_D7.5_M73_N148_1.3_0.0108_n1.npz,st/t4_D8_M65_N124_1.3_0.0153_n1.npz", f"--tries={tries}", f"--harm={harm}", "--fine", "--show"], timeout=2 * 3600)
    if r.returncode: print("STOP: no state at D", D); break
print("exit")
