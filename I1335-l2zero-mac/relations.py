#!/usr/bin/env python3
"""relations.py: the simple relations of GAPS.md section B, each tried on data that did not suggest it.

    relations.py              every test, printed and written to relations.csv
    relations.py --mutate=shuffle   a control: the solutions' numbers are exchanged in the data (R3: 1 and 2; R7: the rate per unit time
                              for the rate per period), no CSV, exit 1 when a test notices
Reads only stored tables (repository, l2_near_zero.csv here, swings.txt of the kit, mode_rule.py of branch wip/i1326-moderule through git show).
Numerical evidence.  Free = numbers fitted.  Needs numpy, scipy."""
import csv, math, os, re, subprocess, sys, types
import numpy as np
from scipy.interpolate import CubicSpline
HERE = os.path.dirname(os.path.abspath(__file__)); R = "~/Source/choptuik-large-d/"; KIT = "~/Source/choptuik-coordinator-kit/"
MUT = "--mutate=shuffle" in sys.argv; OUT = []
rd = lambda p: list(csv.DictReader(open(p if p[0] == "/" else R + p)))
sw = (lambda k: k + 1 if k % 2 == 0 else k - 1) if MUT else (lambda k: k)


def note(i, what, free, tested, result, verdict, status, source):
    OUT.append(dict(id=i, relation=what, free_numbers=free, tested_on=tested, result=result, verdict=verdict, status=status, source=source)); print(f"{i}: {what}\n    free {free} | tested on {tested}\n    {result}\n    -> {verdict}")


sol = {}
for r in rd("hp/data/solutions_all_D.csv"):
    if r["best"] == "1" and r["D"] != "inf": sol.setdefault(sw(int(r["solution"])) if int(r["solution"]) > 1 else 1, {})[float(r["D"])] = float(r["Delta"])


def period(k, D):
    d = sol[k]; xs = [x for x in sorted(d) if x < 1e4]; keep = [xs[0]]
    for x in xs[1:]:
        if math.log((x - 3) / (keep[-1] - 3)) > 1e-3: keep.append(x)
    return float(CubicSpline(np.log(np.array(keep) - 3), [d[x] for x in keep])(math.log(D - 3)))


# ---- R1 the straight line in l at large D
A1 = {int(r["solution"]): float(r["a1"]) for r in rd("solver/newmath/front_slope.csv") if r["block"] == "B" or int(r["solution"]) not in (1, 2, 3, 4, 5, 6, 7)}
def r1():
    miss = []
    g = {}
    for r in rd("solver/inner_conv/data/mode_scalar.csv"):
        if r["solution"] == "first" and r["class"] == "even" and r["rank"] == "1" and r["D"] in ("10000", "2002"): g[(int(r["l"]), int(r["D"]))] = float(r["lambda_re"])
    lim = lambda y1, y2: y1 + (y1 - y2) * (1 / 9998) / (1 / 2000 - 1 / 9998)
    a = A1[1]; s1 = {l: lim((g[(l, 10000)] + l - 2) * 9998, (g[(l, 2002)] + l - 2) * 2000) / (-a * (l - 1)) - 1 for l in (2, 3, 4, 6)}
    h = {(int(r["l"]), int(r["D"])): float(r["rate_plus_l_minus_2_times_n"]) for r in rd(HERE + "/l2_near_zero.csv") if r["solution"] == "2" and r["parity"] == "even" and r["J"] == "54"}
    b = A1[3] if MUT else A1[2]; s2 = {l: lim(h[(l, 10000)], h[(l, 2002)]) / (-b * (l - 1)) - 1 for l in (2, 3)}
    ok = max(abs(v) for v in list(s1.values()) + list(s2.values())) < 0.01
    note("R1", "large D: scalar-type rate(l) = 2 - l - a1 (l - 1)/n + O(1/n^2), a1 = slope of the growing mode of rate 2 (l = 0: that mode, l = 1: rate 1, the shift of the center)", 0,
         "solution 1, l = 2, 3, 4, 6 (stored; l = 2 had suggested it) and, after the prediction was written down, solution 2, l = 2 and 3", f"limits for D -> infinity miss by {', '.join(f'l={l}: {100*v:+.2f}%' for l, v in s1.items())} (solution 1); {', '.join(f'l={l}: {100*v:+.2f}%' for l, v in s2.items())} (solution 2)",
         "holds" if ok else "FAILS", "l = 2: conditional derivation (L2_MODE.md 9); other l and solution 2: numerical evidence", "mode_scalar.csv, front_slope.csv, l2_near_zero.csv"); return ok


# ---- R2 the action of the averaged mode equation at the exact rate counts the solutions
def r2():
    src = subprocess.run(["git", "-C", R, "show", "origin/wip/i1326-moderule:solver/newmath/mode_rule.py"], capture_output=True, text=True).stdout.split("if __name__")[0]
    src = src.replace('os.path.join(HERE, "..", "inner_conv", "data", "ladder_law_states.csv")', repr(R + "solver/inner_conv/data/ladder_law_states.csv")); av, sys.argv = sys.argv, ["x"]
    m = types.ModuleType("mr"); m.__file__ = "mode_rule.py"; exec(compile(src, "mode_rule", "exec"), m.__dict__); sys.argv = av; c = {}
    for k in [int(r["solution"]) for r in rd("solver/inner_conv/data/ladder_law_states.csv") if int(r["solution"]) > 1]:
        C = m.Closed(sw(k) if sw(k) in range(2, 51) else k); c[k] = k + m.Chain(C, 1j * C.w).nu(1j * C.w).real
    n = {k: sum(1 for q in range(k + 3) if q + 0.5 < k - v) for k, v in c.items()}; ok = all(n[k] == k - 1 for k in c)
    note("R2", "infinite D: the action -Re nu(i omega) of the averaged mode equation, taken at the exact rate 2, goes up by one per solution, so k - 1 modes lie above it", 0,
         f"all {len(c)} stored solutions from 2 to {max(c)} (the branch had predicted lists for 6, 10, 20, 50)", f"k + Re nu runs from {c[2]:.3f} (k = 2) to {c[max(c)]:.3f} (k = {max(c)}); the count is k - 1 while it lies between 0.5 and 1.5",
         "holds" if ok else "FAILS", "formal rule, numerical evidence; its code and the closed form are the branch's, unreviewed", "ladder_law_states.csv, wip/i1326-moderule"); return ok


# ---- R3 one swing costs the same in every solution from 2 on
def r3():
    by = {}; sw = (lambda k: {1: 2, 2: 1}.get(k, k)) if MUT else (lambda k: k)        # a permutation inside 2, 3, ... cannot show here, so 1 and 2 change places
    for r in rd("solver/newmath/cone_law_J.csv"):
        if r["D"] != "inf": by.setdefault(sw(int(r["solution"])), {})[float(r["D"])] = (1 - float(r["x"])) * float(r["Delta"]) / 2
    for r in rd("solver/rt/data/rt_modes.csv"):
        d = by.setdefault(sw(int(r["solution"])), {})
        if r["kind"] == "physical" and r["solution"] in "234" and all(abs(x - float(r["D"])) > 1e-3 for x in d): d[float(r["D"])] = 2 * math.pi * float(r["mu"])
    def w(k, D):
        d = by.get(k, {}); near = min(d, key=lambda x: abs(x - D)) if d else None
        if near is None: return None
        if abs(near - D) < 1e-9: return d[near]
        xs = sorted(d); i = np.searchsorted(xs, D)
        if i == 0 or i == len(xs) or math.log((xs[i] - 2) / (xs[i - 1] - 2)) > 0.3: return None
        return float(CubicSpline(np.log(np.array(xs) - 2), [d[x] for x in xs])(math.log(D - 2)))
    t = []; sp = {}; one = {}
    for D in (3.3, 3.5, 4, 4.5, 5.5, 6, 7, 8, 10, 16, 30):
        v = {k: w(k, D) for k in range(1, 12)}; v = {k: x for k, x in v.items() if x}; h = [x for k, x in v.items() if k > 1]
        if len(h) > 1: sp[D] = 100 * (max(h) - min(h)) / np.mean(h); one[D] = 100 * (v[1] / h[0] - 1) if 1 in v else float('nan'); t.append(f"D {D:g}: k {min(k for k in v if k > 1)} to {max(v)} within {sp[D]:.1f}%, solution 1 {one[D]:+.0f}%")
    ok = sp[4] < 1.5 and sp[5.5] < 1.5 and abs(one.get(4, 0)) > 10
    note("R3", "low D: w = (1 - x) Delta/2, the total exponent of the light-cone ray in half a period, is the same for solutions 2, 3, 4; with Delta = 2 w (1 + 2 J/n) (an identity) even periods mean even steps of J", 0,
         "11 dimensions, 3.3 to 30 (D = 4 had suggested it)", "; ".join(t), "holds from D 3.3 to 6 within 3%, fails above D 7" if ok else "FAILS", "numerical evidence; the identity is known (1 - x = 4 pi mu/Delta)", "cone_law_J.csv, rt_modes.csv"); return ok


# ---- R4 the steps at one D
def r4():
    t = []; res = {}
    for D in (3.9, 4, 5, 6, 7, 8, 10, 12, 16):
        v = [period(k, D) for k in sorted(sol) if min(sol[k]) <= D + 1e-9]; s = np.diff(v)[1:]; res[D] = s; t.append(f"{D:g}: " + " ".join(f"{a:.4f}" for a in s))
    rise = [D for D, s in res.items() if s[-1] > s[-2]]; ok = set(rise) >= {4, 5, 6, 7, 8} and 12 not in rise
    note("R4", "at one D the step Delta(k + 1) - Delta(k), k >= 2, is constant ('even steps')", 0, "9 dimensions, 3.9 to 16", "; ".join(t) + f"; rises at the last solved pair at D {', '.join(f'{d:g}' for d in rise)}",
         "a flat minimum, no constant: 1.6% at D 4; rises at D 4 to 8, falls at 10 to 16" if ok else "FAILS", "numerical evidence", "solutions_all_D.csv"); return ok


# ---- R5 the count of small oscillations of light follows the period
def r5():
    pts = {}
    for L in open(KIT + "anim/lightwave/runs/swings.txt"):
        m = re.match(r"s(\d) D ([\d.]+) half echo ([\d.]+) pairs (\d) \| (.*?)\s*\| xi ([\d.]+) swings ([\d.]+)", L)
        if m: pts.setdefault((m[5].strip(), int(m[1])), {})[float(m[2])] = float(m[7])
    t = []; worst = {}
    for fam in ("inverse square", "plain"):
        for D in (3.2, 3.25, 3.3, 3.35, 3.4):
            n = [float(CubicSpline(*map(np.array, zip(*sorted(pts[(fam, k)].items()))))(D)) for k in (1, 2, 3)]; De = [period(k, D) for k in (1, 2, 3)]
            p = n[1] + (n[1] - n[0]) / (De[1] - De[0]) * (De[2] - De[1]); q = 2 * n[1] - n[0]; worst.setdefault("Delta", []).append(100 * (p / n[2] - 1)); worst.setdefault("k", []).append(100 * (q / n[2] - 1))
    ok = np.mean(np.abs(worst["Delta"])) < 0.5 * np.mean(np.abs(worst["k"]))
    note("R5", "at one D the number of small oscillations of light round its ring in half a period is a straight line in the period Delta_k, not in k", "2 per D (from solutions 1 and 2)", "solution 3 at D 3.2 to 3.4, two averages",
         f"misses {min(worst['Delta']):+.1f} to {max(worst['Delta']):+.1f}% against {min(worst['k']):+.1f} to {max(worst['k']):+.1f}% for a line in k", "holds to 2.6% up to D 3.35, 5% at 3.4" if ok else "FAILS", "numerical evidence, one test value per D; input unreviewed (kit)", "swings.txt, solutions_all_D.csv"); return ok


# ---- R6 where the first pair becomes real
def r6():
    F = sorted((float(r["k_over_n"]), float(r["F"])) for r in rd("solver/inner_conv/data/limit_curve.csv")); f = CubicSpline(*map(np.array, zip(*F))); inf = {int(r["solution"]): float(r["Delta"]) for r in rd("solver/inner_conv/data/ladder_law_solutions.csv")}
    meet = {2: 19.229, 3: 25.697, 4: 32.262, 5: 38.994, 6: 45.9, 7: 52.9, 9: 67.4, 10: 74.6}; z = {k: sw(k) / (D - 2) if MUT else k / (D - 2) for k, D in meet.items()}; q = {k: period(k, D) / inf[k] for k, D in meet.items()}
    hi = [k for k in meet if k >= 7]; a = 100 * (max(z[k] for k in hi) / min(z[k] for k in hi) - 1); b = 100 * (max(q[k] for k in hi) / min(q[k] for k in hi) - 1); ok = a < 0.5 < b
    note("R6", "the lowest pair of growing modes becomes real at one value of k/(D - 2), or at one value of Delta/Delta(infinity)?", 0, "solutions 7, 9, 10 (5 and 6 had suggested both)",
         f"k/(D-2) = {', '.join(f'{k}: {z[k]:.4f}' for k in z)}; Delta ratio = {', '.join(f'{k}: {q[k]:.4f}' for k in q)}; the scaling law at k/n = 0.1377 gives {float(f(0.1377)) * math.sqrt(0.1377) / 4.564:.3f}",
         f"k/(D-2) is steady to {a:.1f}% from k = 7 on, the period ratio is not ({b:.1f}% and falling)" if ok else "FAILS", "numerical evidence", "F1283, F1325, solutions_all_D.csv"); return ok


# ---- R7 the slow modes per period near four dimensions
def r7():
    g = {}         # with --mutate the rate per unit time, lambda, takes the place of the rate per period
    for r in rd("solver/rt/data/rt_modes.csv"):
        if r["kind"] == "physical" and int(r["solution"]) > 1 and r["D"].startswith("4") and r["M"] in ("48", "64"): g.setdefault(int(r["solution"]), []).append(float(r["lambda"]) if MUT else 2 * float(r["rate"]))
    g = {k: sorted(v) for k, v in g.items()}; low = [v for k, v in g.items() if len(v) >= 5]; m = [100 * abs(low[0][i] / low[1][i] - 1) for i in range(4)] if len(low) == 2 else [99]; ok = max(m) < 7
    note("R7", "near D = 4 the j-th slowest growing mode grows by the same factor per period in every higher solution (lambda Delta/2 pi)", 0, "solutions 3 and 4 at D 4, j = 1 to 4; solution 2 at D 4.13",
         "; ".join(f"k {k}: " + " ".join(f"{a:.3f}" for a in v) for k, v in sorted(g.items())), f"to {m[0]:.0f}, {m[1]:.0f}, {m[2]:.0f} and {m[3]:.0f}% for j = 1 to 4; the top two do not repeat" if ok else "FAILS", "numerical evidence, two solutions at one D", "rt_modes.csv"); return ok


# ---- R8 to R11 refused
def r8():
    t = []
    for D in (3.5, 3.9, 4, 5, 6):
        n = D - 2; v = [period(k, D) for k in (2, 3)]; t.append(f"{D:g}: {v[1] - v[0]:.3f} against {2 * math.pi / math.sqrt(2 * n - n * n / 4):.3f}")
    note("R8", "the step of the period is one oscillation of the static scale-invariant solution, 2 pi/sqrt(2n - n^2/4)", 0, "D 3.5 to 6 (D = 4, where both are 3.63, had suggested it)", "; ".join(t), "refused: a coincidence at D = 4", "numerical evidence", "solutions_all_D.csv"); return True


def r9():
    d = {2: 0.33340, 3: 0.53028, 4: 0.53317, 5: 0.48819, 6: 0.42422, 8: 0.27669, 10: 0.10435}
    note("R9", "the nonspherical modes start to grow at a simple fraction of the period's frequency", 0, "l = 3, 4, 5, 6, 8, 10 (l = 2, 0.3334, had suggested 1/3)", "Im lambda/omega at the onset: " + ", ".join(f"l={l}: {v:.3f}" for l, v in d.items()),
         "refused: no other l is near one, and at l = 2 the onset would have to move by 5e-5 in D, three times its spread", "numerical evidence", "round_edges_edge.csv, round_edges_two.csv"); return True


def r10():
    t = {(int(r["solution"]), r["pair"]): float(r["turns"]) for r in rd("solver/newmath/ring_map_merger.csv")}; e = {(int(r["solution"]), r["pair"]): float(r["D_meet"]) for r in rd("solver/newmath/ring_map_merger.csv")}
    note("R10", "light turns half a turn more per half period at the end of the same pair of the next solution; and 4 - D_end halves from one solution to the next", 1, "the lower pairs", f"turns {t}; D_end {e}",
         "undecided: last pairs +0.528, +0.515, second pairs +0.502, but solution 2's extra pair (2.98) is 0.32 below solution 3's third; the halving holds for the last pairs only (0.54, 0.26, 0.13)", "numerical evidence, three differences", "ring_map_merger.csv, ring_map_small_ends.csv"); return True


def r11():
    r = sorted((float(q["D"]) - 3, float(q["Delta"]), 4 * math.pi * float(q["mu"]) / float(q["Delta"])) for q in rd("solver/rt/data/rt_d3.csv") if q["solved"] == "yes"); lo = [q for q in r if q[0] < 5e-5]
    note("R11", "toward D = 3 the period of solution 1 rises steeply but 1 - x (the exponent of the light-cone ray per unit time) does not", 0, f"{len(lo)} solved dimensions with D - 3 from {lo[0][0]:.1e} to {lo[-1][0]:.1e}",
         f"Delta from {min(q[1] for q in lo):.3f} to {max(q[1] for q in lo):.3f}, 1 - x from {min(q[2] for q in lo):.4f} to {max(q[2] for q in lo):.4f}, largest near D - 3 = {max(lo, key=lambda q: q[2])[0]:.1e}", "holds where mu is stored; not known for the last points up to Delta 2.97", "numerical evidence", "rt_d3.csv"); return True


def r12():
    av = ["--mutate=number"] if MUT else []; q = subprocess.run([sys.executable, HERE + "/one_line_check.py"] + av, capture_output=True, text=True); ok = q.returncode == 0
    note("R12", "growing modes M against the phase of the smoothness condition, with and without an echo (the coordinator's line M - [<F^2>/2 + e])", 0,
         "60 solutions with an echo, 22 mode counts without one (5 of them made today), 14 cases at finite D, and solutions 110 and 125 by a forecast",
         "one growing mode per half turn of the phase in both families. The phase itself is forced. Without an echo number q has q - 1 modes, not q, so the two remainders are -0.50 to +0.25 and +0.70 to +1.86: two lines, one mode apart. "
         "The drift with an echo is the angle of the tail's own factor (0.04 turn from k = 8) and comes to a stop: 1.8459, 1.8588, 1.8626 at 100, 110, 125", "holds as two lines, not as one" if ok else "FAILS",
         "numerical evidence; the mode counts are the only input that is not forced", "one_line_check.py, forecast_line.md"); return ok


ok = [f() for f in (r1, r2, r3, r4, r5, r6, r7, r8, r9, r10, r11, r12)]
if MUT: print("noticed by", sum(not v for v in ok), "of the eight tests that use the number of the solution"); sys.exit(0 if all(ok) else 1)
with open(HERE + "/relations.csv", "w", newline="") as h: w = csv.DictWriter(h, list(OUT[0]), lineterminator="\n"); w.writeheader(); w.writerows(OUT)
print("PASS" if all(ok) else "FAIL"); sys.exit(0 if all(ok) else 1)
