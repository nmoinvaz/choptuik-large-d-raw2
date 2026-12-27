p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


# a time limit a run applies to itself
swap('''           cfl=0.3):
    """one run.''', '''           cfl=0.3, cap=0.0, until=0.0):
    """one run.''')
swap('''kept, the run stepping onto each"""''', '''kept, the run stepping onto each. cap: seconds, and until: the clock time, after which it stops as undecided"""''')
swap('''            outcome, why = "undecided", "clock stopped by the margin"      # its lapse sets the step for every cell
''', '''            outcome, why = "undecided", "clock stopped by the margin"      # its lapse sets the step for every cell
        if not outcome and (cap and time.time() - t0 > cap or until and time.time() > until):
            outcome, why = "undecided", "time cap"
''')
swap('''x0=x0, speed=speed, margin=margin, fill=fill, cfl=cfl,
''', '''x0=x0, speed=speed, margin=margin, fill=fill, cfl=cfl, cap=cap, until=until,
''')
swap('fill="fill" in kw, cfl=float(kw.get("cfl", 0.3)))', '''fill="fill" in kw, cfl=float(kw.get("cfl", 0.3)),
                cap=float(kw.get("cap", 0)), until=float(kw.get("until", 0)))''')
swap('''        if E["settings"] == kw and E["base"] == os.path.basename(base):''',
     '''        same = lambda v: {k: w for k, w in v.items() if k not in ("cap", "until")}
        if same(E["settings"]) == same(kw) and E["base"] == os.path.basename(base):''')
swap('''            if abs(hi - lo) < tol:
                break''', '''            if abs(hi - lo) < tol or (kw.get("until") and time.time() > kw["until"]):
                break
            was_lo, was_hi = lo, hi''')
swap('''            write(side, odd)
            print(f"round {r}''', '''            write(side, odd)
            if (lo, hi) == (was_lo, was_hi):                    # no progress: the same points would come again
                print("no progress; stopped", flush=True)
                break
            print(f"round {r}''')

# the rows of one bisection's folder, for the table and for the grading of one folder
start = s.index('    for folder in sorted(glob.glob(os.path.join(raw, "bis", "s[12]_K*"))):')
end = s.index('    for f in sorted(glob.glob(os.path.join(raw, "labels", "*.npz"))):')
body = s[start:end]
s = s[:start] + '''    for folder in sorted(glob.glob(os.path.join(raw, "bis", "s[12]_K*"))):
        rows += folder_rows(folder)
''' + s[end:]
lines = body.split('\n')[1:]
body = '\n'.join(v[4:] for v in lines).rstrip() + '\n'
body = body.replace('(?:_cfl(0\\.15))?', '(?:_cfl(0\\.15|0\\.1))?').replace('continue', 'return rows')
assert body.count('(0\\.15|0\\.1)') == 1
body = body.replace('''    rows += [run_row(meta_of(os.path.join(folder, f"run_{v[0]!r}.npz")), row="run", mode="scan", **head)
             for v in scan if v[0] not in {w[0] for w in B["runs"]}]
''', '''    rows += [run_row(meta_of(os.path.join(folder, f"run_{v[0]!r}.npz")), row="run", mode="scan", **head)
             for v in scan if v[0] not in {w[0] for w in B["runs"]}]
    if head["sol"] == 2 and head["cfl"] != "0.3":       # each of the two runs next to p*, on its own zeros
        for end in ("lo", "hi"):
            file = os.path.join(folder, f"run_{B[end]!r}")
            run = load(file + ".npz")
            rows += zero_rows(run, run["zeros"], file + ".dist.json", mode="path_" + end, **head)
''')
assert 'path_" + end' in body
swap('''def table(raw, out):''', '''def folder_rows(folder):
    """the table's rows from one folder of a bisection or a scan, [] if it is not one"""
    rows = []
''' + body + '''    return rows


def ab_grade(rows, mutate=""):
    """the conditions fixed before the last two runs, A at step 0.1 and B on h = 1/2048, from the table's rows: {batch:
    the conditions it misses}, for the batches the rows hold. --mutate=ab breaks what each condition looks at"""
    rows = [{k: str(v.get(k, "")) for k in COLUMNS} for v in rows]

    def pick(**want):
        return [v for v in rows if all(v[k] == str(w) for k, w in want.items())]

    out, broken = {}, mutate == "ab"
    ref = AB_P + (3 * AB_SHIFT if broken else 0.0)
    later_delta = DELTA[2] if broken else DELTA[1]
    for batch, K, cfl in (("A", 1024, "0.1"), ("B", 2048, "0.15")):
        head = dict(sol=2, K=K, pair="a", E="1e-5", planted="", cfl=cfl)
        tuned = pick(row="bisection", **head)
        if not tuned:
            continue
        missed = out[batch] = []

        def bar(n, ok, text):
            print("PASS" if ok else "FAIL", f"{batch}{n}: {text}")
            if not ok:
                missed.append(n)

        pstar = float(tuned[0]["p"])
        runs = {float(v["p"]): dict(v) for v in pick(row="run", **head)}
        if broken:
            far = max(runs, key=lambda p: abs(p - pstar))
            runs[far]["outcome"] = "bh" if side_of(runs[far]["outcome"]) != "bh" else "no deep collapse"
            for v in runs.values():
                v["smin_deep"] = str(1000 * float(v["smin_deep"])) if v["smin_deep"] else ""
        ended = {p: v for p, v in runs.items() if side_of(v["outcome"]) in ("bh", "no deep collapse")}
        turns = changes([(p, v["outcome"]) for p, v in ended.items()], pstar)
        bar(1, len(turns) == 1, f"{len(turns)} changes of label among the {len(ended)} runs that ended "
            f"({len(runs) - len(ended)} did not), p* = {pstar!r} +- {0.5 * float(tuned[0]['width']):.1e}")
        if batch == "A":
            bar(2, abs(pstar - ref) <= AB_SHIFT, f"p* is {abs(pstar - ref):.2e} from step 0.15's (at most {AB_SHIFT})")
        else:
            print(f"     B: p* moves by {pstar - AB_P:+.2e} from h = 1/1024")
        small = {k: min((float(v["smin_deep"]) for v in ended.values() if side_of(v["outcome"]) == k and v["smin_deep"]),
                        default=float("inf")) for k in ("bh", "no deep collapse")}
        bar(3, max(small.values()) < AB_S,
            "smallest s " + ", ".join(f"{v:.2e} ({k})" for k, v in small.items()) + f", under {AB_S}")
        fine = True
        for end in ("path_lo", "path_hi"):
            z = [v for v in pick(row="zero", mode=end, **head) if v["index"] != "0"]
            half, d1, d2 = ([float(v[k]) if v[k] else float("nan") for v in z] for k in ("half_period", "d1", "d2"))
            first = bool(half) and abs(half[0] / DELTA[2] - 1) <= 0.01 and all(v <= AB_D for v in d2[:3])
            later = [(k + 1, half[k]) for k in range(1, len(z) - 2)
                     if abs(half[k] / later_delta - 1) <= 0.01 and all(v <= AB_D for v in d1[k:k + 3])]
            print(f"     {batch} {end[5:]}: first echo {half[:1]} with distance to solution 2 up to "
                  f"{max(d2[:3], default=float('nan')):.4f}; later periods within 1 % at distance to solution 1 <= "
                  f"{AB_D}: " + (", ".join(f"{v:.4f} from zero {k}" for k, v in later) or "none"))
            fine = fine and first and len(later) >= 2
        bar(4, fine, "both runs next to p* go from solution 2's echo to two periods of solution 1's")
    if out.get("A") == [] and out.get("B") == []:
        print("RESULT: numerical evidence, two grids and two steps: one parameter tuned near solution 2 leads to "
              "solution 1, and the change of label is a threshold")
    elif out.get("A"):
        print("RESULT: not decided, step 0.15 is not converged")
    elif out.get("B"):
        print(f"RESULT: A passes; B fails condition {out['B']}")
    else:
        print("RESULT: A passes; B not graded")
    return out


def table(raw, out):''')

# check
swap('''    if part == "step":
        missed.clear()''', '''    if part == "ab":
        out = ab_grade(rows, mutate)
        n = sum(len(v) for v in out.values()) + 2 - len(out)
        print(f"{n} conditions missed or batches absent" + (f" (mutated: {mutate})" if mutate else ""))
        return n
    if part == "step":
        missed.clear()''')
swap('''    if part != "control":
        step_test()
''', '''    if part != "control":
        step_test()
        missed += [f"{k}{n}" for k, v in ab_grade(rows, mutate).items() for n in v]
''')
swap('"second", "rounding", "step")', '"second", "rounding", "step", "ab")')
swap('''STEP_AROUND = 1e-6      # at least 8 runs on each side within this of p*''',
     '''STEP_AROUND = 1e-6      # at least 8 runs on each side within this of p*
# the last two runs: p* at step 0.15, how far A's may be from it, s on both sides, the distance that counts as near
AB_P, AB_SHIFT, AB_S, AB_D = 0.00018749296588274633, 1.4e-6, 4.1e-5, 0.01''')
swap('''    if pos[:1] == ["mend"]:''', '''    if pos[:1] == ["ab"]:
        rows = folder_rows(kw["a"]) + (folder_rows(kw["b"]) if "b" in kw else [])
        out = ab_grade(rows, kw.get("mutate", ""))
        return 1 if not out or any(out.values()) else 0
    if pos[:1] == ["mend"]:''')
swap('''    near_tuned.py ends DIR --out=FILE.csv''', '''    near_tuned.py ab --a=DIR [--b=DIR] [--mutate=ab]   (the conditions on the last two runs; exit 1 on a miss)
    near_tuned.py ends DIR --out=FILE.csv''')
swap('''                      [--cfl=0.3]''', '''                      [--cap=S] [--until=T]   (a run stops itself after S seconds or at the clock time T)
                      [--cfl=0.3]''')
open(p, 'w', encoding='utf-8', newline='').write(s)
