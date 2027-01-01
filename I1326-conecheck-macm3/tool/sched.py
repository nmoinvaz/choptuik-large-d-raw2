"""sched.py CODE RUNS SCRATCH [--until=YYYY-MM-DDTHH:MM] [--adopt=TAG:PID:SLOT] [--plan]

The control and the rows' solves (`log_chain.py solve ... --exact` of the code repository CODE), up to three at once,
inside 18 GB by the estimate below and 6 threads.  RUNS takes each solve's record, log and state, SCRATCH the solver's
--dir files (one folder for each running solve).  Each row: the stored M with CONE points on the light cone's piece,
again from its own state when the last step is 1e-10 or more, and with 16 more cone points while the tail ratio is 1 or
more.  Then, from that state, 10 % more points in the other pieces, and M + 8 when the period differs from the stored one
by more than 1e-8 or by more than the stored error.  A job over 18 GB alone is not
run, except that its M + 8 solve becomes M - 8.  --adopt takes over a solve that another sched.py started and that is
still running.  A solve whose log ends in `rc` is not repeated.  No solve starts
after --until (UTC).  Only one sched.py may use a SCRATCH at a time.  --plan lists the first solves and their memory estimates and runs nothing."""
import datetime
import fcntl
import glob
import json
import math
import os
import resource
import subprocess
import sys

a = [v for v in sys.argv[1:] if not v.startswith("--")]
kw = dict((v[2:].split("=", 1) + [""])[:2] for v in sys.argv[1:] if v.startswith("--"))
code, R, scratch = a
H = os.path.expanduser("~")
TOOL = os.path.dirname(os.path.abspath(__file__))
PY = f"{H}/Source/venv-1328s4/bin/python"
L, P, I = f"{H}/Source/out-1326low6/st", f"{H}/Source/out-lowd28/st", f"{H}/Source/out-conecheck/in"
LIMIT, THREADS, ALONE = 18.0, 6, 18.1

# solution D M inner-pieces uend u0 cut stored-period start cone, in the order they run
ROWS = f"""
6 8.8  113 28+28+28+28+27+27 1.2 0.00994 0.7 6.965464551429 {L}/r6_D8.8_M113_N28+*.npz 110
6 8.5  129 25+25+25+25+25+25+24+24 1.2 0.00816 0.7 7.293821082644 {L}/r6_D8.5_M129_N25+*.npz 110
6 8.25 137 25+25+25+25+24+24+24+24 1.2 0.00683 0.7 7.595979264851 {L}/r6_D8.25_M137_N25+*.npz 110
6 9.1  105 26+26+25+25+25+25 1.2 0.0119 0.7 6.669478851222 {L}/r6_D9.1_M105_N26+*.npz 106
4 7    81 30+30+30+30 1.3 0.00717 0.7 6.908310122774 {I}/s4_D7_M81_N160_*.npz 90
4 6.6  81 25+25+25+25+24+24 1.2 0.00482 0.7 7.481069794262 {P}/p4_D6.6_M81_N25+*.npz 90
4 7.5  73 28+28+28+28 1.3 0.0108 0.7 6.321292761727 {P}/n4_D7.5_M73_*.npz 90
4 5.75 109 26+26+26+26+26+25+25+25 1.2 0.00148 0.7 9.123274702073 {P}/p4_D5.75_M109_*.npz 90
4 5.62 109 28+28+28+28+28+27+27+27 1.2 0.00117 0.7 9.436286673533 {P}/p4_D5.62_M109_*.npz 90
6 9.7  89 24+24+24+24+23 1.2 0.0165 0.7 6.157768183616 {L}/r6_D9.7_M89_*.npz 106
6 10.5 81 25+25+24+24 1.2 0.0238 0.7 5.604912256082 {L}/r6_D10.5_M81_*.npz 106
6 11   81 34+33+33 1.3 0.0291 0.4 5.316800078970 {L}/r6_D11_M73_*.npz 106
4 8    65 26+26+26+26 1.3 0.0153 0.7 5.843296296477 {P}/t4_D8_M65_*.npz 90
4 8.5  65 30+30+30 1.3 0.0206 0.7 5.447632836344 {I}/t4_D8.5_M65_*.npz 90
4 10   57 32+32 1.3 0.0413 0.7 4.588931518346 {I}/t4_D10_M57_*.npz 90
4 12   57 28+28 1.3 0.0788 0.7 3.881116805972 {I}/t4_D12_M57_*.npz 90
8 15.5 113 39+39+39 1.3 0.0642 0.4 4.382107916571 {I}/x8_D15.5_M113_*.npz 90
8 16.2 105 39+39+39 1.3 0.0747 0.4 4.194853140445 {I}/x8_D16.2_M105_*.npz 90
"""
stored_error = {}
for name in ("points_log_s4", "points_log_s6_s11"):
    lines = subprocess.run(["git", "-C", code, "show", f"HEAD:hp/data/{name}.csv"], check=True, capture_output=True, text=True).stdout.split("\n")
    for v in lines[1:]:
        if v:
            k, D, _, err = v.split(",")[:4]
            stored_error[int(k), float(D)] = float(err) if err else None


def estimate(M, inner, cone):
    """GB: the solves above 10 GB measured 8 to 17 % over the formula, the largest 9 %"""
    pts = sum(map(int, inner.split("+")))
    return 1.09 * (1.0 + 1.36 * 3.2e-8 * (M + 1) ** 2 * (29.5 * pts + cone * (cone + 1)))


def job(tag, rank, D, M, inner, cone, ue, u0, cut, start, it, kind, row=None, out=None):
    gb = 12.5 if kind == "control" else estimate(M, inner, cone)
    return dict(tag=tag, rank=rank, D=D, M=M, inner=inner, cone=cone, ue=ue, u0=u0, cut=cut, start=start, it=it,
                kind=kind, row=row, out=out or tag, gb=gb, threads=6 if gb + 2.4 > LIMIT else 2,
                spec=f"{M}:{inner}+{cone}:{ue}:{u0}:n1:{cut}")


def one(pattern):
    found = sorted(glob.glob(pattern))
    if not found:
        sys.exit(f"no state {pattern}")
    return found[0]


K = "29+29+29+28+28+28+27+27+27"
pending = [job("control_60", (0, 0), "8", 161, K, 60, "1.2", "0.00563", "0.4", one(f"{L}/l8_D8_M161_*.npz"), 8, "control", out="control")]
rows = []
for i, v in enumerate(ROWS.strip().split("\n")):
    k, D, M, inner, ue, u0, cut, old, start, cone = v.split()
    row = dict(k=int(k), D=D, M=int(M), inner=inner, ue=ue, u0=u0, cut=cut, stored=old, rank=i)
    rows.append(row)
    pending.append(job(f"s{k}_D{D}_base", (1, i), D, int(M), inner, int(cone), ue, u0, cut, one(start), 6, "base", row))
if "plan" in kw:
    for j in pending:
        print(f"{j['tag']:18s} {j['gb']:5.1f} GB  {j['threads']} threads  {j['spec']}")
    sys.exit(0)

for d in ("log", "base"):
    os.makedirs(f"{R}/{d}", exist_ok=True)
os.makedirs(scratch, exist_ok=True)
lock = open(f"{scratch}/lock", "w")
try:
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
except OSError:
    sys.exit(f"another sched.py is using {scratch}")
running, waiting6 = {}, {r["D"] + "_" + str(r["k"]) for r in rows if r["k"] == 6}
until = datetime.datetime.fromisoformat(kw["until"]) if "until" in kw else None
subprocess.Popen(["caffeinate", "-is", "-w", str(os.getpid())])


def now():
    return datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None)


def say(*v):
    print(f"{now():%F %T}", *v, flush=True)


def record(j):
    path = f"{R}/{j['out']}.jsonl"
    return json.loads(open(path).read().strip().split("\n")[-1]) if os.path.exists(path) else None


def done_before(j):
    log = f"{R}/log/{j['tag']}.log"
    return os.path.exists(log) and open(log).read().rstrip().split("\n")[-1].startswith("rc ")


def start(j):
    slot = min(set(range(1, 4)) - {v["slot"] for v in running.values()})
    env = dict(os.environ, PYTHONPATH=f"{H}/Source/md-107a-site", RAYON_NUM_THREADS=str(j["threads"]),
               OMP_NUM_THREADS=str(j["threads"]), OPENBLAS_NUM_THREADS=str(j["threads"]))
    cmd = ["/usr/bin/time", "-l", PY, "-u", f"{code}/solver/inner_conv/log_chain.py", "solve", j["start"], j["D"],
           j["spec"], "--exact", f"--it={j['it']}", "--show", f"--out={R}/{j['out']}", f"--dir={scratch}/slot{slot}"]
    with open(f"{R}/log/{j['tag']}.log", "w") as log:
        p = subprocess.Popen(cmd, env=env, stdout=log, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL,
                             preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_CPU, (259200, resource.RLIM_INFINITY)))
    running[p.pid] = dict(j, slot=slot, p=p)
    say(f"start {j['tag']} {j['D']} {j['spec']} from {os.path.basename(j['start'])}: {j['gb']:.1f} GB estimated, {j['threads']} threads, "
        f"{len(running)} running, {sum(v['gb'] for v in running.values()):.1f} GB")


def finish(j, rc):
    r = record(j)
    if j["kind"] == "control":
        g = subprocess.run([sys.executable, f"{TOOL}/gate.py", f"{R}/control.jsonl", "8", "161", "60", "7.927955356294", "differs"],
                           capture_output=True, text=True)
        say(("control: " if g.returncode == 0 else "FAIL control: ") + (g.stdout + g.stderr).strip().replace("\n", " "))
        return
    row = j["row"]
    name = f"solution {row['k']} D {row['D']}"
    if r is None or not r["ok"]:
        say(f"FAIL {j['tag']} rc {rc}: " + ("no record" if r is None else f"not solved, last step {r['newton_step']:.0e}"))
        waiting6.discard(row["D"] + "_" + str(row["k"])) if j["kind"] == "base" else None
        return
    state = f"{R}/{r['state']}"
    move = float(r["Delta"]) - float(row["stored"])
    ratio = r["tail_ratio"]
    say(f"done {j['tag']}: {r['Delta']}, minus stored {move:+.2e}, last step {r['newton_step']:.0e}, tail ratio "
        f"{'none' if ratio is None else f'{ratio:.1e}'}, {r['seconds']:.0f} s, {r['GB']:.1f} GB")
    if j["kind"] == "base" and abs(move) > 1e-6:
        say(f"MOVED>1e-6 {name}: {r['Delta']}, minus stored {move:+.2e}, tail ratio {ratio}, cone {j['cone']}")
    again = lambda **new: pending.append(job(rank=j["rank"], D=j["D"], M=j["M"], inner=j["inner"], ue=j["ue"], u0=j["u0"], cut=j["cut"],
                                             start=state, kind=j["kind"], row=row, **dict(dict(cone=j["cone"], it=j["it"]), **new)))
    if not r["newton_step"] < 1e-10 and not j["tag"].endswith("again"):
        again(tag=j["tag"] + "again")
    elif j["kind"] == "base" and not (ratio is not None and ratio < 1) and j["cone"] < 140:
        again(tag=f"s{row['k']}_D{row['D']}_base{j['cone'] + 16}", cone=j["cone"] + 16, it=6)
    elif j["kind"] == "base":
        with open(f"{R}/base/{row['k']}_{row['D']}", "w") as h:
            print(row["k"], row["D"], row["M"], row["inner"], j["cone"], row["ue"], row["u0"], row["cut"], row["stored"], state, j["tag"], file=h)
        err = stored_error.get((row["k"], float(row["D"])))
        moved = abs(move) > min(1e-8, err or 1)
        say(f"ROW {name}: {r['Delta']}, minus stored {move:+.2e}, stored error {err}, cone {j['cone']}, "
            f"{'moved' if moved else 'as stored'}")
        more = dict(D=row["D"], cone=j["cone"], ue=row["ue"], u0=row["u0"], cut=row["cut"], start=state, it=3, row=row)
        rank = (lambda n: (2, -abs(move), n)) if moved else (lambda n: (3, row["rank"], n))
        if moved:
            M = row["M"] + (8 if estimate(row["M"] + 8, row["inner"], j["cone"]) <= ALONE else -8)
            pending.append(job(f"s{row['k']}_D{row['D']}_mstep", rank(0), M=M, inner=row["inner"], kind="mstep", **more))
        grown = "+".join(str(math.ceil(int(v) * 1.1 - 1e-9)) for v in row["inner"].split("+"))
        pending.append(job(f"s{row['k']}_D{row['D']}_nstep", rank(1), M=row["M"], inner=grown, kind="nstep", **more))
        waiting6.discard(row["D"] + "_" + str(row["k"]))
        if row["k"] == 6 and not waiting6:
            say("SOL6 DONE: every row of solution 6 has its solve at the stored M")


if "adopt" in kw:
    tag, pid, slot = kw["adopt"].split(":")
    j = next(j for j in pending if j["tag"] == tag)
    pending.remove(j)
    p = subprocess.Popen(["wait-arriba", "pid", pid], stdout=subprocess.DEVNULL)
    running[p.pid] = dict(j, slot=int(slot), p=p)
    say(f"adopt {tag}: process {pid}, slot {slot}, {j['gb']:.1f} GB estimated")

while pending or running:
    pending.sort(key=lambda j: j["rank"])
    top = None
    for j in list(pending):
        if done_before(j):
            pending.remove(j)
            say(f"{j['tag']} done before")
            finish(j, "before")
            continue
        if j["gb"] > ALONE:
            pending.remove(j)
            say(f"not run: {j['tag']}, {j['gb']:.1f} GB estimated, over {LIMIT:.0f} GB")
            waiting6.discard(j["row"]["D"] + "_" + str(j["row"]["k"]))
            continue
        if until and now() > until:
            continue
        fits = len(running) < 3 and sum(v["gb"] for v in running.values()) + j["gb"] <= (LIMIT if running else ALONE) \
            and sum(v["threads"] for v in running.values()) + j["threads"] <= THREADS
        if fits and (top is None or j["gb"] + top["gb"] <= LIMIT):
            pending.remove(j)
            start(j)
        elif top is None:
            top = j
    if not running:
        if any(done_before(j) for j in pending):
            continue
        break
    pid, status = os.wait()
    if pid not in running:
        continue
    j = running.pop(pid)
    rc = os.waitstatus_to_exitcode(status)
    j["p"].returncode = rc
    with open(f"{R}/log/{j['tag']}.log", "a") as log:
        print(f"rc {rc}", file=log)
    finish(j, rc)
for j in pending:
    say(f"not run: {j['tag']} {j['spec']}")
say("ALL DONE")
