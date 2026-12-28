"""acc_big_summary.py: medians of acc_big/ and the differences of the three solves' outputs"""
import re
import statistics
import subprocess
import sys

O = "/Users/nathan/Source/out-1336"
med = {}
print("| run | wall s 1, 2, 3 | wall s median | CPU s median | peak MB median | last line |")
print("|---|---|---|---|---|---|")
for b in ("cpp", "od", "big"):
    wall, cpu, rss = [], [], []
    for r in (1, 2, 3):
        t = open(f"{O}/acc_big/{b}.{r}.time").read()
        w, u, s = re.search(r"([\d.]+) real\s+([\d.]+) user\s+([\d.]+) sys", t).groups()
        wall.append(float(w))
        cpu.append(float(u) + float(s))
        rss.append(int(re.search(r"(\d+)\s+maximum resident", t)[1]) / 1048576)
    med[b] = statistics.median(wall)
    last = open(f"{O}/acc_big/{b}.3.log").read().splitlines()[-1]
    print(f"| {b} | {', '.join(f'{v:.2f}' for v in wall)} | {med[b]:.2f} | {statistics.median(cpu):.2f} | {statistics.median(rss):.0f} | {last} |")
for b in ("od", "big"):
    print(f"{b} wall against cpp: {100 * (med[b] / med['cpp'] - 1):+.1f}%")
for a, b in (("cpp", "od"), ("cpp", "big"), ("od", "big")):
    d = subprocess.run([sys.executable, f"{O}/cmp/diff.py", f"{O}/acc_big/{a}.out", f"{O}/acc_big/{b}.out"], capture_output=True, text=True, check=True)
    print(f"{a} against {b}: {d.stdout.strip()}")
