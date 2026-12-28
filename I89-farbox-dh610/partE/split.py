"""split.py: hours for the 41 nodes of the box (N 41, M 37) on dh610 alone and split over dh610, mm5 and win2, from stages/node14.json.
Assumptions (not measured): a node takes T_NODE on any of the three machines when it runs beside no more than the stated number of other nodes, and the cores
of mm5 and win2 are as fast as dh610's. Peak memory per node is the measured 20.95 GiB (d_N stage); the section holds 8.63 GiB for 3898 s of the 5332 s."""
import json
import math

d = json.load(open("/home/nathan/Source/out-i89box/partE/stages/node14.json")); T = d["time"]["total"]; PEAK = d["parts"][-1]["peak_gib"]; N = 41
M = {"dh610": (20, 62, 13), "mm5": (18, 48, 0), "win2": (20, 95, 0)}
print(f"node total {T:.0f} s = {T / 3600:.3f} h, peak {PEAK:.2f} GiB; nodes {N}")
print(f"{'plan':54s}{'slots':>6s}{'worst peak GiB':>16s}{'hours':>8s}")
plans = [("dh610 alone, 1 node at a time (8 threads)", {"dh610": 1}), ("dh610 alone, 2 nodes at 8-10 threads", {"dh610": 2}),
         ("dh610 2 + mm5 1", {"dh610": 2, "mm5": 1}), ("dh610 2 + mm5 1 + win2 2", {"dh610": 2, "mm5": 1, "win2": 2}),
         ("dh610 2 + mm5 2 + win2 3", {"dh610": 2, "mm5": 2, "win2": 3})]
for name, s in plans:
    slots = sum(s.values()); rounds = math.ceil(N / slots); worst = max(s[m] * PEAK + M[m][2] for m in s)
    fits = all(s[m] * PEAK + M[m][2] <= M[m][1] for m in s)
    print(f"{name:54s}{slots:6d}{worst:16.1f}{rounds * T / 3600:8.1f}  {'fits' if fits else 'TOO BIG'} ({rounds} rounds)")
