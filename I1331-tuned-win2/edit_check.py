p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


swap('''"depth", "least_after", "change", "width", "tstar", "factor_per_echo")''',
     '''"depth", "least_after", "change", "width", "tstar", "factor_per_echo",
           "cfl", "speed", "margin", "fill", "t", "floor", "field", "mu_rel")''')

swap('''def mend(ref, floor, tests, mutate=""):''', '''def mend(ref, floor, tests, mutate="", grades=None):''')
swap('''    --mutate=shift sets each test cell against the reference one cell out"""''',
     '''    --mutate=shift sets each test cell against the reference one cell out. grades: a list that takes the rows"""''')
swap('''            ok = worst <= 10 * low[t] and rel <= MU_REL
''', '''            ok = worst <= 10 * low[t] and rel <= MU_REL
            if grades is not None:
                grades.append(dict(row="grade", mode=os.path.basename(path)[:-4], outcome="PASS" if ok else "FAIL",
                                   t=f"{t:g}", floor=f"{low[t]:.2e}", field=f"{worst:.2e}", mu_rel=f"{rel:.2e}"))
''')
swap('''def margin_change(off, on):''', '''def mend_rows(folder):
    """the runs with a mended end or another step, and their grades against the run from 1.15"""
    rows, graded = [], []
    for f in sorted(glob.glob(os.path.join(folder, "*.npz"))):
        name = os.path.basename(f)[:-4]
        with np.load(f) as d:
            if "meta" not in d.files or name.startswith("same_"):
                continue
        m = meta_of(f)
        rows.append(run_row(m, row="mend", sol=2, K=m["K"], pair=m["pair"], E=f"{m['E']:g}", mode=name,
                            cfl=m.get("cfl", 0.3), speed=m.get("speed", SPEED), margin=m.get("margin", MARGIN),
                            fill=int(m.get("fill", False))))
        if kept(f) and name != "ref":
            graded.append(f)
    with contextlib.redirect_stdout(io.StringIO()):
        mend(os.path.join(folder, "ref.npz"), os.path.join(folder, "floor.npz"), graded, grades=rows)
    return rows


def margin_change(off, on):''')

swap('''        name = re.fullmatch(r"s([12])_K(\\d+)_([ab])(?:_E(0|1e-5))?(_race)?", os.path.basename(folder))''',
     '''        name = re.fullmatch(r"s([12])_K(\\d+)_([ab])(?:_E(0|1e-5))?(_race)?(?:_cfl(0\\.15))?",
                            os.path.basename(folder))''')
swap('''        head = dict(sol=int(name[1]), K=int(name[2]), pair=name[3], E=name[4] or "1e-3", planted="race" if name[5] else "")''',
     '''        head = dict(sol=int(name[1]), K=int(name[2]), pair=name[3], E=name[4] or "1e-3",
                    planted="race" if name[5] else "", cfl=name[6] or "0.3")''')
swap('''    rows += measure_rows(raw)
''', '''    rows += measure_rows(raw)
    rows += mend_rows(os.path.join(raw, "mend"))
''')

swap('''    sets = sorted({(int(v["sol"]), int(v["K"]), v["pair"], v["E"]) for v in pick(row="bisection", planted="")
                   if not (part == "control" and v["sol"] == "2")})''',
     '''    sets = sorted({(int(v["sol"]), int(v["K"]), v["pair"], v["E"])
                   for v in pick(row="bisection", planted="", cfl="0.3")
                   if not (part == "control" and v["sol"] == "2")})''')
swap('''        head = dict(sol=sol, K=K, pair=pair, E=E, planted="")''',
     '''        head = dict(sol=sol, K=K, pair=pair, E=E, planted="", cfl="0.3")''')
swap('''    if part != "control":
        for v in pick(row="end", sol=2):''', '''    def step_test():
        """is the change of label at step 0.3 also there, the same, at step 0.15"""
        one = pick(row="bisection", planted="", cfl="0.15", sol=1)
        old = pick(row="bisection", planted="", cfl="0.3", sol=1, K=512, pair="a")
        if not (one and old):
            return bar(False, "step 0.15: solution 1's bisection was made")
        call, why = judged(sol=1, K=512, pair="a", E=one[0]["E"], planted="", cfl="0.15")
        shift = abs(float(one[0]["p"]) - float(old[0]["p"]))
        bar(call == "threshold" and shift <= STEP_SHIFT,
            f"step 0.15, solution 1: {call}, p* moves by {shift:.1e} (at most {STEP_SHIFT:.0e}): {why}")
        head = dict(sol=2, K=1024, pair="a", E="1e-5", planted="", cfl="0.15")
        tuned = pick(row="bisection", **head)
        old = pick(row="bisection", **dict(head, cfl="0.3"))
        if not (tuned and old):
            return bar(False, "step 0.15: solution 2's bisection was made")
        pstar, before = float(tuned[0]["p"]), float(old[0]["p"])
        runs = {float(v["p"]): dict(v) for v in pick(row="run", **head)}
        side = {k: sorted((p for p, v in runs.items() if side_of(v["outcome"]) == k), key=lambda p: abs(p - pstar))
                for k in ("bh", "no deep collapse")}
        if mutate == "step":                    # one of each thing the bars look for
            before += 2 * STEP_SHIFT
            far = max(runs, key=lambda p: abs(p - pstar))
            runs[far]["outcome"] = "bh" if side_of(runs[far]["outcome"]) != "bh" else "no deep collapse"
            near = side["no deep collapse"][2]
            runs[near]["deep_mu"] = str(float(runs[near]["deep_mu"]) - 0.2)
            runs[near]["smin_deep"] = str(2 * float(runs[near]["smin_deep"]))
            for k in side:
                side[k] = [p for p in side[k] if abs(p - pstar) > STEP_CLOSE or p == near]
        counts = [sum(abs(p - pstar) <= 1e-3 for p in v) for v in side.values()]
        nearest = [abs(v[0] - pstar) if v else float("inf") for v in side.values()]
        bar(min(counts) >= 8 and max(nearest) <= STEP_CLOSE,
            f"step 0.15, solution 2: {counts} runs on the two sides, the nearest of each within {max(nearest):.1e} of p*")
        turns = changes([(p, v["outcome"]) for p, v in runs.items()], pstar)
        far = [w for w in turns if w[0] > ROUNDING]
        near_ = [w for w in turns if w[0] <= ROUNDING]
        bar(len(far) == 1, f"step 0.15, solution 2: {said(far, near_)}")
        bar(abs(pstar - before) <= STEP_SHIFT,
            f"step 0.15, solution 2: p* = {pstar!r}, {abs(pstar - before):.1e} from the one at step 0.3 "
            f"(at most {STEP_SHIFT:.0e})")
        ten = [p for v in side.values() for p in v[:10]]
        small = [float(runs[p]["smin_deep"]) for p in ten]
        small_ok = bool(small) and all(abs(v / STEP_S - 1) <= 0.2 for v in small)
        bar(small_ok, f"step 0.15, solution 2: smallest deep s of the ten closest on each side {min(small):.3e} to "
            f"{max(small):.3e} (within 20 % of {STEP_S:.2e})")
        deep = [float(runs[p]["deep_mu"]) for p in sorted(ten)]
        jump = max(abs(b - a) for a, b in zip(deep, deep[1:]))
        jump_ok = jump <= 0.1 and min(deep) <= BH_MU <= max(deep)
        bar(jump_ok, f"step 0.15, solution 2: deep 2m/r from {min(deep):.4f} to {max(deep):.4f} across them, largest "
            f"step between neighbours {jump:.4f} (at most 0.1)")
        call, why = judged(**head)
        spread = max((max(abs(p - STEP_AT), abs(q - STEP_AT)) for _, p, q in turns), default=float("nan"))
        print(f"     not the ruling, the 04:34 wording: the label rule says {call} (step 0.3: "
              f"{judged(**dict(head, cfl='0.3'))[0]}); {len(turns)} changes within {spread:.1e} of {STEP_AT}; "
              f"s {'passes' if small_ok else 'fails'}; 2m/r {'passes' if jump_ok else 'fails'}")

    if part == "step":
        missed.clear()
        step_test()
        print(f"{len(missed)} bars of the step test missed" + (f" (mutated: {mutate})" if mutate else ""))
        return len(missed)
    step_test()
    if part != "control":
        for v in pick(row="end", sol=2):''')
swap('''MUTATIONS = ("two", "stretch", "off", "label", "target", "race", "shallow", "second", "rounding")''',
     '''MUTATIONS = ("two", "stretch", "off", "label", "target", "race", "shallow", "second", "rounding", "step")
# the test at step 0.15: how far p* may move, how near it the runs must come, the smallest s, and p*
STEP_SHIFT, STEP_CLOSE, STEP_S, STEP_AT = 1e-5, 1e-8, 4.10e-4, 0.00018611''')
swap("\nimport glob\n", "\nimport contextlib\nimport glob\nimport io\n")
open(p, 'w', encoding='utf-8', newline='').write(s)
