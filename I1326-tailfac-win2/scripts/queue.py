"""The held states still wanted at omega 11.4376, 12 and 12.4, one solve per job, safe to start again at any time.

    queue.cmd                     (detached: see NEXT.md)
    python queue.py --list        what is done, waiting and failed
    python queue.py --selftest    the family check accepts a good pair and rejects the known wrong state

A job is done when its state exists in q/<job>/ or in the round that was already making it.  It starts when its source
state exists and its round has ended or gone quiet.  Stop rules: a solve that the ladder cannot finish ends the job
(tailfac.py exits non-zero); a job past JOB_HOURS is ended; a state whose first-harmonic ratio differs from its
source's by more than FAMILY is set aside as another family; no job starts after DEADLINE or while a file STOP exists;
the driver ends when nothing runs and nothing can start."""
import calendar, glob, gzip, os, shutil, subprocess, sys, tempfile, time

O = "C:/Users/nathan/Source/out-tailfac"
CODE = "D:/Worktrees/choptuik-large-d/tailfac/solver/inner_conv"
CORES, THREADS, JOB_HOURS, FAMILY = 12, 3, 4, 0.2
DEADLINE = calendar.timegm((2027, 1, 2, 10, 0, 0))  # UTC; the task ends 10:26
# rounds started by hand before the driver, with their threads
ROUNDS = {"r39": 2, "r40": 3, "r43": 3, "r44": 3}
J = {11.4376: 420, 12: 480, 12.4: 500}
SCALE = {11.4376: 0.0042, 12: 0.00382, 12.4: 0.00358}
BY_HAND = {(11.4376, 0.85): "r39", (11.4376, 0.87): "r40", (11.4376, 0.89): "r40", (11.4376, 0.9): "r40",
           (11.4376, 0.91): "r40", (12.4, 0.8): "r43", (12.4, 0.83): "r44"}
KEPT = {(11.4376, 0.8): "r34", (11.4376, 0.83): "r38", (12, 0.8): "r34", (12, 0.83): "r41"}


def name(w, a2, jay):
    return f"w{float(w)}_a{a2}_J{jay}_M21.txt.gz"


def state(w, a2, jay=None):
    """the path of the state at (w, a2), or None"""
    jay = jay or J[w]
    own = [f"{O}/q/w{w}_a{a2}_J{jay}/{name(w, a2, jay)}"]
    hand = [d[(w, a2)] for d in (BY_HAND, KEPT) if (w, a2) in d and jay == J[w]]
    return next((p for p in own + [f"{O}/{r}/{name(w, a2, jay)}" for r in hand] if os.path.exists(p)), None)


def alive(r):
    """a round runs if it wrote within 90 minutes, and after the last end its done.txt records"""
    times = [os.path.getmtime(p) for p in glob.glob(f"{O}/{r}/**", recursive=True)
             if os.path.isfile(p) and not p.endswith("done.txt")]
    ended = os.path.getmtime(f"{O}/{r}/done.txt") if os.path.exists(f"{O}/{r}/done.txt") else 0
    return bool(times) and max(times) > ended + 5 and time.time() - max(times) < 5400


def jobs():
    """(w, a2, J, scale, source (w, a2, J)) in the order of worth"""
    out = []
    # the shapes the rounds by hand were making, if they did not
    for a2, src in ((0.85, (9.996, 0.85)), (0.87, (9.996, 0.87)), (0.89, (11.4376, 0.87)), (0.9, (11.4376, 0.89)),
                    (0.91, (11.4376, 0.9))):
        out.append((11.4376, a2, 420, 0.0042, src))
    for a2 in (0.85, 0.87, 0.89, 0.9, 0.91):
        out.append((12, a2, 480, SCALE[12], (11.4376, a2)))
    out.append((12.4, 0.8, 500, SCALE[12.4], (12, 0.8)))
    out.append((12.4, 0.83, 500, SCALE[12.4], (12, 0.83)))
    for a2 in (0.85, 0.87, 0.89, 0.9, 0.91):
        out.append((12.4, a2, 500, SCALE[12.4], (12, a2)))
    # a second J at 11.4376, for the error of the reading
    for a2 in (0.8, 0.85, 0.87, 0.89, 0.9, 0.91):
        out.append((11.4376, a2, 440, 0.0042, (11.4376, a2)))
    return out


def source(spec):
    w, a2 = spec[:2]
    if w == 9.996:
        p = [f"{O}/r36/{name(w, a2, 340)}", f"{O}/r28/{name(w, a2, 340)}"]
        return next((q for q in p if os.path.exists(q)), None)
    return state(w, a2)


def ratio(path):
    """|Y_(0,1) / Y_(0,0)| of a state: how much of the second odd harmonic the center holds"""
    sys.path.insert(0, CODE)
    import ladder_climb as lc

    with tempfile.TemporaryDirectory(dir=O) as tmp:
        with gzip.open(path, "rb") as f, open(f"{tmp}/s", "wb") as o:
            shutil.copyfileobj(f, o)
        Y = lc.read(f"{tmp}/s")[4]
    return abs(Y[0, 1] / Y[0, 0])


def same_family(new, old):
    return abs(ratio(new) / ratio(old) - 1) <= FAMILY


def start(job):
    w, a2, jay, scale, src = job
    out = f"{O}/q/w{w}_a{a2}_J{jay}"
    os.makedirs(out, exist_ok=True)
    frm = source(src)
    step = 0.5 if src[0] == 9.996 else 0.6
    env = {**os.environ, "LADDER_NUM": "fixed", "LADDER_WORDS": "6,4", "OPENBLAS_NUM_THREADS": "1",
           "OMP_NUM_THREADS": "1"}
    cmd = [f"{O}/venv/Scripts/python.exe", "-u", "tailfac.py", "chain", out, str(w), str(jay), "21", str(a2),
           f"--a={scale}", f"--from={frm}", f"--states={out}/states_w{w}_J{jay}_M21.csv",
           f"--exe={O}/target/release/ladder.exe", f"--threads={THREADS}", f"--dw={step}"]
    log = open(f"{out}/log_w{w}_J{jay}_M21.txt", "w")
    say("start", out, "from", frm)
    return subprocess.Popen(cmd, cwd=CODE, env=env, stdout=log, stderr=log,
                            creationflags=subprocess.IDLE_PRIORITY_CLASS), out, frm, time.time()


def say(*words):
    print(time.strftime("%d %H:%M:%S", time.gmtime()), *words, flush=True)


def status(job):
    w, a2, jay, scale, src = job
    if state(w, a2, jay):
        return "done"
    if os.path.exists(f"{O}/q/w{w}_a{a2}_J{jay}/FAILED"):
        return "failed"
    r = BY_HAND.get((w, a2)) if jay == J[w] else None
    if r and alive(r):
        return "waiting for " + r
    return "ready" if source(src) else "waiting for its source"


def main():
    # a state is written at the end of its solve, but a job cut while compressing would leave half of one
    running = {}
    while True:
        for key, (p, out, frm, since) in list(running.items()):
            w, a2, jay = key
            target = f"{out}/{name(w, a2, jay)}"
            if p.poll() is None:
                if time.time() - since > JOB_HOURS * 3600:
                    subprocess.run(["taskkill", "/T", "/F", "/PID", str(p.pid)], capture_output=True)
                    open(f"{out}/FAILED", "w").write("past the time cap\n")
                    if os.path.exists(target):
                        os.remove(target)
                continue
            del running[key]
            if p.returncode or not os.path.exists(target):
                open(f"{out}/FAILED", "w").write(f"exit {p.returncode}\n")
                if os.path.exists(target):
                    os.replace(target, target + ".partial")
                say("failed", out, "exit", p.returncode)
            elif not same_family(target, frm):
                os.replace(target, target + ".wrong")
                open(f"{out}/FAILED", "w").write(f"another family: ratio {ratio(target + '.wrong'):.3f} "
                                                 f"against {ratio(frm):.3f}\n")
                say("another family", out)
            else:
                say("done", out)
        busy = sum(t for r, t in ROUNDS.items() if alive(r)) + THREADS * len(running)
        if time.time() < DEADLINE and not os.path.exists(f"{O}/STOP"):
            for job in jobs():
                key = job[:3]
                if busy + THREADS > CORES:
                    break
                if key not in running and status(job) == "ready":
                    running[key] = start(job)
                    busy += THREADS
        if not running and not any(alive(r) for r in ROUNDS):
            say("nothing runs and nothing can start")
            break
        time.sleep(30)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for job in jobs():
            print(f"omega {job[0]} alpha2 {job[1]} J {job[2]}: {status(job)}")
    elif "--selftest" in sys.argv:
        good = same_family(f"{O}/r38/{name(11.4376, 0.83, 420)}", f"{O}/r34/{name(11.4376, 0.8, 420)}")
        bad = same_family(f"{O}/r38/{name(11.4376, 0.85, 420)}", f"{O}/r38/{name(11.4376, 0.83, 420)}")
        print("good pair accepted", good, "| wrong state accepted", bad)
        sys.exit(0 if good and not bad else 1)
    else:
        main()
