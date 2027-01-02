"""The bisection of `aim_tune.py border` with the next `--depth` levels run side by side.

    python msect.py CODE --refs=NPZ --name=NAME --out=DIR --J=320 --sol=2 --mode=1 --eps=0 --margin=1.75 --cut=1.1
                    --lo=P --hi=P [--dd --cache=DIR] [--tol=1e-28] [--depth=3] [--procs=7] [--until=EPOCH]
    python msect.py CODE compare SERIAL/NAME OTHER/NAME     exit 0 iff the two runs are bit-identical

CODE is the folder solver/matter that holds aim_tune_d4.py.  The path through the bisection is the serial one: each level
takes the midpoint of the bracket that the level above left, and the points off the path are thrown away.  border.json,
lo.npz and hi.npz are written as `border` writes them.  --until stops the bisection at that clock time and writes the
final runs from the bracket reached; a file `until` in the run's folder, holding an epoch time, overrides it.  --mutate=swap takes the wrong half at the third step (a control for compare).
Needs no long double."""
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

os.environ["OPENBLAS_NUM_THREADS"] = os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np                                                  # noqa: E402

W = {}


def init(code, kw):
    sys.path.insert(0, code)
    import aim_tune_d4 as D4
    A = D4.A
    wider = float(kw["cut"]) / D4.NUMBERS["CUT"]
    D4.FRAME, D4.LIVE = wider * D4.FRAME, wider * D4.LIVE
    dd = "dd" in kw
    if dd:
        import gmpy2
        gmpy2.get_context().precision = D4.OS.PREC
        number = gmpy2.mpfr
        f = A.DDFlow(int(kw["J"]), cache=kw["cache"])
    else:
        number, f = float, A._flow(int(kw["J"]))
    R = np.load(kw["refs"])
    F0 = A.start(R, f, int(kw["sol"]), int(kw["mode"]), float(kw["eps"]), float(kw["margin"]))
    W.update(A=A, f=f, F0=F0, number=number, dd=dd, C=float(kw["cut"]), bh=float(kw.get("bh", A.BH)))


def run(p, sample=0):
    A, f = W["A"], W["f"]
    extra = dict(sample=sample) if sample else {}
    return A.evolve(f, f.load(W["F0"], p), W["C"], bh=W["bh"], aim=None, turned=False, **extra)


def side(A, p, r):
    s = {"collapse": 1, "late": A.LATE, "disperse": 1 if r["top"] > A.PULSE else -1}.get(r["why"])
    if s is None:
        raise SystemExit(f"no border: the run at p {p} ended in {r['why']}")
    return s


def tree(lo, hi, depth):
    if not depth:
        return []
    p = (lo + hi) / 2
    return [p] + tree(lo, p, depth - 1) + tree(p, hi, depth - 1)


def compare(a, b):
    ja, jb = (json.load(open(os.path.join(d, "border.json"))) for d in (a, b))
    bad = [k for k in ("lo", "hi", "steps", "bracket", "mu_start") if ja[k] != jb[k]]
    for tag in ("lo", "hi"):
        za, zb = (np.load(os.path.join(d, tag + ".npz")) for d in (a, b))
        bad += [f"{tag}.npz:{k}" for k in za.files if za[k].shape != zb[k].shape or za[k].tobytes() != zb[k].tobytes()]
    print("differ in: " + ", ".join(bad) if bad else f"bit-identical: {len(ja['steps'])} runs, {len(ja['bracket'])} bracket steps")
    return 1 if bad else 0


def main(argv):
    code = os.path.abspath(argv[0])
    if argv[1] == "compare":
        return compare(argv[2], argv[3])
    kw = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in argv[1:])
    init(code, kw)
    A, number = W["A"], W["number"]
    lo, hi = number(kw["lo"]), number(kw["hi"])
    tol = float(kw.get("tol", 1e-28 if W["dd"] else 1e-15))
    depth, until = int(kw.get("depth", 3)), float(kw.get("until", 1e18))
    out = os.path.join(kw["out"], kw["name"])
    os.makedirs(out, exist_ok=True)
    meta = dict(name=kw["name"], sol=int(kw["sol"]), mode=int(kw["mode"]), eps=float(kw["eps"]), J=int(kw["J"]), margin=float(kw["margin"]),
                cut=W["C"], bh=W["bh"], aim=None, mutate=kw.get("mutate", ""), mu_start=float(A._flow(int(kw["J"])).rhs(W["F0"])[2].max()),
                dd=W["dd"], resumed=dict(lo=str(lo), hi=str(hi)))
    t0, steps, log = time.time(), [], []

    def take(p, r):
        steps.append(dict(p=str(p), why=r["why"], zeros=len(r["zeros"]), end=r["end"], top=float(r["top"])))
        return side(A, p, r), r

    with ProcessPoolExecutor(int(kw.get("procs", 7)), initializer=init, initargs=(code, kw)) as ex:
        ends = [ex.submit(run, p) for p in (lo, hi)]
        first = True
        while True:
            moved = os.path.join(out, "until")
            stop = float(open(moved).read()) if os.path.exists(moved) else until
            live = hi - lo > tol and time.time() < stop
            points = tree(lo, hi, 2 if first else depth) if live else []
            jobs = {str(p): ex.submit(run, p) for p in points}
            if first:
                (sl, rl), (sh, rh) = take(lo, ends[0].result()), take(hi, ends[1].result())
                if not (sl == -1 and sh == 1):
                    raise SystemExit(f"the ends do not bracket: {rl['why']}, {rh['why']}")
                print(f"{kw['name']}: ends {rl['why']} {len(rl['zeros'])} zeros, {rh['why']} {len(rh['zeros'])} zeros [{time.time() - t0:.0f} s]", flush=True)
                first = False
            if not live:
                break
            for _ in points:
                if not hi - lo > tol:
                    break
                p = (lo + hi) / 2
                if p in (lo, hi) or str(p) not in jobs:
                    break
                s, r = take(p, jobs[str(p)].result())
                if kw.get("mutate") == "swap" and len(log) == 2:
                    s = -s
                if s < 0:
                    lo, rl = p, r
                else:
                    hi, rh = p, r
                log.append(A.ends(rl, rh, lo, hi))
                e = log[-1]
                json.dump(dict(lo=str(lo), hi=str(hi)), open(os.path.join(out, "progress.json"), "w"))
                print(f"{kw['name']}: step {len(log)} width {hi - lo:.1e} zeros {e['zeros_lo']} {e['zeros_hi']} shared {e['shared']} "
                      f"[{time.time() - t0:.0f} s]", flush=True)
            if hi - lo > tol and (lo + hi) / 2 in (lo, hi):
                break
        finals = [ex.submit(run, p, 10) for p in (lo, hi)]
        for tag, p, job in (("lo", lo, finals[0]), ("hi", hi, finals[1])):
            r = job.result()
            z = r["zeros"]
            np.savez_compressed(os.path.join(out, f"{tag}.npz"), p=float(p), p_text=str(p), why=r["why"], end=r["end"], record=np.array(r["record"]),
                                u=np.array([q["u"] for q in z]), s=np.exp([q["ls"] for q in z]), gap=np.array([q["gap"] for q in z]),
                                peak=np.array([q["peak"] for q in z]), S=np.array([q["S"] for q in z]), F0=W["F0"])
            print(f"{kw['name']} {tag}: p {p} {r['why']} at u {r['end']:.9f}, {len(z)} zeros", flush=True)
    json.dump(dict(meta, steps=steps, bracket=log, lo=str(lo), hi=str(hi), seconds=time.time() - t0),
              open(os.path.join(out, "border.json"), "w"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
