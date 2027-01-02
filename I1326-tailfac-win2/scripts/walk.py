"""Held states at high shapes, walked up in alpha^2 in small steps.  Safe to start again at any time.

    walk.cmd                   (detached: see NEXT.md)
    python walk.py --list      the highest good state of every line
    python walk.py --selftest  a good state is accepted and a known wrong one refused (--mutate=loose must fail)

A line is one omega, J and map scale.  Each step is one `tailfac.py chain` call from the last good state.  A state is
good if |Y_(0,1)/Y_(0,0)| is within TOL of the curve of the omega 7.962646 states and the phase of Y_(0,1)/Y_(0,0)^3
within PHASE of -pi.  Stop rules: a refused or failed step is halved, and a line ends below LEAST; a step past
STEP_HOURS is ended and counts as failed; no step starts after DEADLINE or while a file STOP exists."""
import calendar, csv, glob, gzip, os, shutil, subprocess, sys, tempfile, time
import numpy as np

O = "C:/Users/nathan/Source/out-tailfac"
CODE = "D:/Worktrees/choptuik-large-d/tailfac/solver/inner_conv"
sys.path.insert(0, CODE)
import ladder_climb as lc

THREADS, TOL, PHASE, LEAST, STEP_HOURS = 3, 0.03, 0.08, 0.002, 2
DEADLINE = calendar.timegm((2027, 1, 2, 10, 0, 0))  # UTC
TOP = [0.87, 0.89, 0.9, 0.91]
# name, omega, J, map scale, start state, targets, a state at a lower shape (for the first predictor), M
LINES = [
    ("w11_J420_M29", 11.4376, 420, 0.0042, "w11_J420/w11.4376_a0.87_J420_M21", TOP,
     "r39/w11.4376_a0.85_J420_M21", 29),
    ("w11_J460_M29", 11.4376, 460, 0.0042, "w11_J460/w11.4376_a0.85_J460_M21", [0.85] + TOP,
     "r38/w11.4376_a0.83_J420_M21", 29),
    ("w12_J360_M29", 12, 360, 0.0048, "r50/w12.0_a0.83_J300_M29", [0.83, 0.85] + TOP,
     "w12_J360/w12.0_a0.815_J360_M21", 29),
    ("w12_J420_M29", 12, 420, 0.0048, "r50/w12.0_a0.83_J300_M29", [0.83, 0.85] + TOP,
     "w12_J420/w12.0_a0.8_J420_M21", 29),
]


def curve():
    rows = [r for r in csv.DictReader(open(f"{CODE}/data/tailfac_family.csv"))
            if float(r["omega"]) == 7.962646 and int(r["in_family"]) and float(r["alpha2"]) >= 0.45]
    return [np.array(v) for v in zip(*sorted({(float(r["alpha2"]), float(r["ratio"])) for r in rows}))]


def alpha2_of(path):
    return float(os.path.basename(path).split("_a")[1].split("_")[0])


def good(path, tol=TOL):
    with tempfile.TemporaryDirectory(dir=O) as tmp:
        with gzip.open(path, "rb") as f, open(f"{tmp}/s", "wb") as o:
            shutil.copyfileobj(f, o)
        y = lc.read(f"{tmp}/s")[4][0]
    a2, ref = curve()
    ratio, phase = abs(y[1] / y[0]), np.angle(y[1] / y[0] ** 3)
    turn = abs((phase + 2 * np.pi) % (2 * np.pi) - np.pi)
    return abs(ratio / np.interp(alpha2_of(path), a2, ref) - 1) <= tol and turn <= PHASE


def say(*words):
    print(time.strftime("%d %H:%M:%S", time.gmtime()), *words, flush=True)


def states(name):
    return sorted(glob.glob(f"{O}/{name}/w*_M*.txt.gz"), key=alpha2_of)


def good_states(name):
    return [p.replace("\\", "/") for p in states(name) if good(p)]


def predict(name, last, before, to):
    """a start file at alpha^2 `to` on the line through two states of one omega and scale, the lower one padded to the
    J and M of the upper; else the last state itself"""
    if not before:
        return last
    got = []
    with tempfile.TemporaryDirectory(dir=O) as tmp:
        for i, path in enumerate((before, last)):
            with gzip.open(path, "rb") as f, open(f"{tmp}/{i}", "wb") as o:
                shutil.copyfileobj(f, o)
            got.append(lc.read(f"{tmp}/{i}"))
        (M0, J0, a0, w0, Y0, Z0), (M, J, a, w, Y, Z) = got
        if (a0, w0) != (a, w) or alpha2_of(last) - alpha2_of(before) < 1e-9:
            return last
        Y0, Z0 = lc.fit(Y0, M, J), lc.fit(Z0, M, J)
        t = (to - alpha2_of(last)) / (alpha2_of(last) - alpha2_of(before))
        lc.write(f"{tmp}/p", M, J, a, w, Y + t * (Y - Y0), Z + t * (Z - Z0))
        os.makedirs(f"{O}/{name}", exist_ok=True)
        with open(f"{tmp}/p", "rb") as f, gzip.open(f"{O}/{name}/start.gz", "wb", compresslevel=1) as o:
            shutil.copyfileobj(f, o)
    return f"{O}/{name}/start.gz"


def begin(line, frm, to):
    name, w, jay, a, start, targets, before, M = line
    out = f"{O}/{name}"
    os.makedirs(out, exist_ok=True)
    env = {**os.environ, "LADDER_NUM": "fixed", "LADDER_WORDS": "6,4", "OPENBLAS_NUM_THREADS": "1",
           "OMP_NUM_THREADS": "1"}
    cmd = [f"{O}/venv/Scripts/python.exe", "-u", "tailfac.py", "chain", out, str(w), str(jay), str(M), str(to),
           f"--a={a}", f"--from={frm}", f"--states={out}/states_w{w}_J{jay}_M{M}.csv",
           f"--exe={O}/target/release/ladder.exe", f"--threads={THREADS}", "--dw=0.6"]
    log = open(f"{out}/log_w{w}_J{jay}_M{M}.txt", "a")
    say(name, "step to", to, "from", frm[len(O) + 1:])
    return subprocess.Popen(cmd, cwd=CODE, env=env, stdout=log, stderr=log,
                            creationflags=subprocess.IDLE_PRIORITY_CLASS)


def main():
    work = {}
    for line in LINES:
        ok = good_states(line[0])
        frm = ok[-1] if ok else f"{O}/{line[4]}.txt.gz"
        pool = [f"{O}/{x}.txt.gz" for x in (line[6], line[4]) if x] + ok
        lower = [p for p in pool if alpha2_of(p) < alpha2_of(frm) - 1e-9]
        before = max(lower, key=alpha2_of) if lower else None
        top = alpha2_of(frm) if ok else 0
        work[line[0]] = dict(line=line, frm=frm, before=before, at=alpha2_of(frm),
                             left=[t for t in line[5] if t > top + 1e-9], p=None, to=None, since=0, mid=None)
    while True:
        for name, q in work.items():
            line = q["line"]
            if q["p"] is not None:
                if q["p"].poll() is None:
                    if time.time() - q["since"] < STEP_HOURS * 3600:
                        continue
                    subprocess.run(["taskkill", "/T", "/F", "/PID", str(q["p"].pid)], capture_output=True)
                    q["p"].wait()
                target = f"{O}/{name}/w{float(line[1])}_a{q['to']}_J{line[2]}_M{line[7]}.txt.gz"
                made = os.path.exists(target) and os.path.getmtime(target) > q["since"]
                q["p"] = None
                if made and good(target):
                    say(name, "good at", q["to"])
                    if q["to"] > q["at"] + 1e-9:
                        q["before"] = q["frm"]
                    q["frm"], q["at"] = target, q["to"]
                    q["left"] = [t for t in q["left"] if t > q["to"] + 1e-9]
                    q["mid"] = None
                else:
                    say(name, "refused" if made else "failed", "at", q["to"])
                    step = (q["to"] - q["at"]) / 2
                    if step < LEAST:
                        say(name, "line ends: step below", LEAST, "at", q["at"])
                        q["left"] = []
                    else:
                        q["mid"] = round(q["at"] + step, 4)
            if not q["left"] or time.time() > DEADLINE or os.path.exists(f"{O}/STOP"):
                continue
            q["to"] = q["mid"] or q["left"][0]
            q["mid"] = None
            q["since"] = time.time() - 1
            q["p"] = begin(line, predict(name, q["frm"], q["before"], q["to"]), q["to"])
        if not any(q["p"] for q in work.values()):
            if time.time() > DEADLINE or os.path.exists(f"{O}/STOP") or not any(q["left"] for q in work.values()):
                say("nothing runs and nothing can start")
                return
        time.sleep(20)


if __name__ == "__main__":
    if "--list" in sys.argv:
        for line in LINES:
            p = good_states(line[0])
            print(line[0], p[-1][len(O) + 1:] if p else "nothing yet")
    elif "--selftest" in sys.argv:
        tol = 0.5 if "--mutate=loose" in sys.argv else TOL
        taken = good(f"{O}/r49/w12.0_a0.8_J300_M21.txt.gz", tol)
        refused = not good(f"{O}/r34/w12.0_a0.8_J480_M21.txt.gz", tol)
        print("good state accepted", taken, "| wrong state refused", refused)
        sys.exit(0 if taken and refused else 1)
    else:
        main()
