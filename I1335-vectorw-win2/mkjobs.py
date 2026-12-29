# writes jobs_NAME.txt: one line per job, "NAME ARGS"
import os
import sys
sys.path.insert(0, "D:/choptuik-vectorw/solver/newmath")
sys.argv = [sys.argv[0]] + sys.argv[1:]
import vector_waves as V
BG = "D:/choptuik-vectorw-out/in/bg"
Ds = [3.2, 3.3, 3.4, 3.5, 3.55, 3.6, 3.8, 4.0, 5.0]
ls = [2, 3, 4, 6, 8, 12, 16, 24]
def job(name, D, l, which, extra=""):
    return f"{name}_{which}_D{D:g}_l{l} {V.bg_file(BG, D, which).replace(os.sep, "/")} {l} {extra}".strip()
m1 = [job("v", D, l, "m1") for l in reversed(ls) for D in Ds]
m1 += [job("t", D, l, "m1", "--type=test") for l in ls for D in (3.55, 3.6)]
m2 = [job("v", D, l, "m2", "--nochecks") for l in ls for D in Ds]
m2 += [job("t", D, l, "m2", "--type=test --nochecks") for l in ls for D in (3.55, 3.6)]
om = [job("o", D, l, "m1", "--var=omega --nochecks") for D in (3.2, 3.5, 3.55) for l in (2, 4, 8, 16)]
for n, j in (("m1", m1), ("m2", m2), ("om", om)):
    open(f"D:/choptuik-vectorw-out/jobs_{n}.txt", "w", newline="\n").write("\n".join(j) + "\n")
    print(n, len(j))
