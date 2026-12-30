"""after the scan's workers, five at a time.  Each free slot takes the first of: a case named in priority.txt ("set D l", read again at every free slot, so cases can be added while it runs);
a planted truth or control of finals.py; a part that is missing, or that was made before the refinement rule and would have been refined by it (moved to r4_void)"""
import csv, os, shutil, subprocess, sys, threading, time
D = "D:/choptuik-scalarw-out"
scan, fin = {}, {}
exec(open(f"{D}/scan_jobs.py").read().split("with ThreadPoolExecutor")[0], scan)
exec(open(f"{D}/finals.py").read().split("def run(job)")[0], fin)
exec("import time\ndef run(job)" + open(f"{D}/finals.py").read().split("def run(job)")[1].split("with ThreadPoolExecutor(5)")[0], fin)
main = [(fin["run"], j) for j in fin["jobs"]]
lock, taken, listed = threading.Lock(), set(), []


def missing():
    redo = []
    for s, Dv, l in scan["jobs"]:
        name = f"{s}_l{l}_D{Dv:g}"
        part, log = f"{D}/r4/{name}.csv", f"{D}/r4/{name}.log"
        if not os.path.exists(part):
            redo.append((s, Dv, l))
            continue
        rows = list(csv.DictReader(open(part, encoding="utf-8")))
        best = max((float(r["re"]) for r in rows if r["physical"] == "1"), default=-1e9)
        near = [r for r in rows if r["physical"] != "1" and float(r["residual"]) < 1e-4 and float(r["re"]) > max(best, -1e9 if Dv >= 4.5 else -0.3) and max(float(r["M_t"]), float(r["M_r"])) < 0.1]
        if near and "marginal at" not in open(log).read():
            os.makedirs(f"{D}/r4_void", exist_ok=True)
            for p in (part, log):
                shutil.move(p, f"{D}/r4_void/{os.path.basename(p)}")
            redo.append((s, Dv, l))
    print("run again:", redo, flush=True)
    return [(scan["run"], j) for j in redo]


def wait_log(path, pattern):
    subprocess.call(["wait-arriba", "log", "--existing", "--pattern", pattern, path])


def d39(job):
    s, Dv, l = job
    if 3.82 < Dv < 3.98:
        wait_log(f"{D}/sample39.log", f"{Dv:.4f}_M{64 if s == 'm1' else 48} exit")
    scan["run"](job)


def pick():
    with lock:
        if os.path.exists(f"{D}/priority.txt"):
            for line in open(f"{D}/priority.txt").read().split("\n"):
                if line.strip() and line not in taken:
                    taken.add(line)
                    s, Dv, l = line.split()
                    return d39, (s, float(Dv), int(l))
        if not main and not listed:
            for i in range(1, 6):
                wait_log(f"{D}/worker_c{i}.log", "worker done")
            listed.append(1)
            main.extend(missing())
        return main.pop(0) if main else None


def work(i):
    wait_log(f"{D}/worker_c{i}.log", "worker done")          # this thread takes over that worker's slot
    if i == 2:
        wait_log(f"{D}/sample39.log", "sampling done")       # the sampling runs in this slot
    while True:
        t = pick()
        if t is None:
            return
        t[0](t[1])


threads = [threading.Thread(target=work, args=(i,)) for i in range(1, 6)]
for th in threads:
    th.start()
for th in threads:
    th.join()
print("stage 2 done", flush=True)
