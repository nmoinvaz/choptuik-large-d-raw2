#!/usr/bin/env python3
"""auto.py: finish the large solves, read each and push it to raw2.  Run detached; run again to restart.

A job is done when its NPZ exists.  A job whose pid file names a live process is waited for, not started again.  A job
that ends without its NPZ is marked failed and left: read its log, no retry.  Stop rules: every Newton solve ends after
30 steps, each process has 20000 CPU seconds, and at STOP (UTC) what still runs is ended.  macOS only (kqueue, lockf).
"""
import calendar, os, select, signal, subprocess, sys, time

O = os.path.expanduser("~/Source/out-lowk")
N = f"{O}/new"
CODE = os.path.expanduser("~/Worktrees/choptuik-large-d/lowk/solver/inner_conv")
PY = os.path.expanduser("~/Source/venv-1274/bin/python")
STOP = calendar.timegm(time.strptime("2027-01-02 12:00", "%Y-%m-%d %H:%M"))
W, V = "9.995994", "11.437562"
#       folder      omega  l     J    path J  state to start from                            log
JOBS = [("w10.00_f", W, "6.35", 600, 332, f"{O}/in/states2/up/n36_M57.txt", "h10h"),
        ("w10.00_g", W, "6.5", 600, 332, f"{N}/w10.00_f/held_w10.00_l6.35_J332_M33.txt", "h10i"),
        ("w10.00_h", W, "6.8", 700, 332, f"{N}/w10.00_g/held_w10.00_l6.5_J332_M33.txt", "h10j"),
        ("w10.00_i", W, "6.42", 600, 332, f"{N}/w10.00_f/held_w10.00_l6.35_J332_M33.txt", "h10k"),
        ("w11.44_e", V, "6.7", 800, 445, f"{N}/w11.44_b/held_w11.44_l6.7_J445_M33.txt", "h11g"),
        ("w11.44_f", V, "7.0", 900, 445, f"{N}/w11.44_c/held_w11.44_l6.7_J600_M33.txt", "h11h")]


def target(j):
    return f"{N}/{j[0]}/held_w{float(j[1]):.2f}_l{j[2]}_J{j[3]}_M33.npz"


def alive(j):
    try:
        pid = int(open(f"{N}/{j[0]}/pid").read())
        os.kill(pid, 0)
        return pid
    except (OSError, ValueError):
        return None


def slots():
    try:
        return int(open(f"{O}/slots").read())
    except (OSError, ValueError):
        return 3


def say(*a):
    print(time.strftime("%H:%M:%S", time.gmtime()), *a, flush=True)


def start(j):
    folder, w, l, J, path, state, log = j
    os.makedirs(f"{N}/{folder}", exist_ok=True)
    p = subprocess.Popen(
        ["/bin/sh", "-c", 'ulimit -t 20000; exec nice -n 10 "$0" "$@"', PY, "-W", "ignore", "low_k.py", "solve", state,
         f"{w}:{l}:{J}", "--m=33", f"--J={path}", "--threads=1", f"--keep={N}/{folder}"],
        cwd=CODE, env={**os.environ, "LADDER_WORDS": "5,4"}, stdout=open(f"{N}/{log}.log", "a"),
        stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True)
    open(f"{N}/{folder}/pid", "w").write(str(p.pid))
    say("started", folder, p.pid)


def finish(j):
    say("done", j[0])
    t = subprocess.run([PY, "-W", "ignore", "low_k.py", "low", target(j)], cwd=CODE, capture_output=True, text=True)
    head = f"# {j[0]} omega {j[1]} l {j[2]} J {j[3]}\n"
    if not os.path.exists(f"{O}/readings.txt") or head not in open(f"{O}/readings.txt").read():
        with open(f"{O}/readings.txt", "a") as f:
            f.write(head + t.stdout + t.stderr[-500:])
    t = subprocess.run(["/bin/bash", f"{O}/push.sh", f"I1326-lowk-m3: add the solve at omega {float(j[1]):.3f}, l {j[2]}, J {j[3]}"],
                       capture_output=True, text=True)
    say("push", t.returncode, (t.stdout + t.stderr).strip()[-200:])


def main():
    subprocess.Popen(["caffeinate", "-is", "-w", str(os.getpid())])
    open(f"{O}/auto.pid", "w").write(str(os.getpid()))
    over, started = set(), {j[0] for j in JOBS if os.path.exists(f"{N}/{j[0]}/pid")}
    while True:
        for j in JOBS:
            if j[0] in over:
                continue
            if os.path.exists(target(j)) and not alive(j):
                over.add(j[0])
                finish(j)
            elif j[0] in started and not alive(j):
                over.add(j[0])
                say("failed, not retried:", j[0], "log", j[6])
            elif j[0] not in started and os.path.exists(j[5]) and sum(bool(alive(x)) for x in JOBS) < slots() and time.time() < STOP:
                start(j)
                started.add(j[0])
        live = [alive(j) for j in JOBS if alive(j)]
        if not live:
            break
        if time.time() >= STOP:
            for pid in live:
                os.kill(pid, signal.SIGTERM)
            say("stopped at STOP", live)
            break
        kq = select.kqueue()
        for pid in live:
            try:
                kq.control([select.kevent(pid, select.KQ_FILTER_PROC, select.KQ_EV_ADD, select.KQ_NOTE_EXIT)], 0)
            except OSError:
                pass
        kq.control(None, 1, min(300, max(1, STOP - time.time())))
        kq.close()
        try:
            while os.waitpid(-1, os.WNOHANG)[0]:
                pass
        except ChildProcessError:
            pass
    say("end; jobs not started:", [j[0] for j in JOBS if j[0] not in started and j[0] not in over])


if __name__ == "__main__":
    main()
