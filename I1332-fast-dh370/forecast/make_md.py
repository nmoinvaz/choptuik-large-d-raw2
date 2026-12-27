"""appends the scores and the forecast of the horizon runs to forecast.md, from forecast.csv, cmp/timing.txt and the scaling files"""
import csv, statistics as st, subprocess
rows = list(csv.DictReader(open("/home/nathan/Source/out-1332fast/forecast/forecast.csv")))
t = {}
for l in open("/home/nathan/Source/out-1332fast/cmp/timing.txt"):
    c, th, s, *_ = l.split()
    t.setdefault((c, int(th)), []).append(float(s))
pred = {("64", 0): 150, ("64", 1): 30, ("64", 2): 20, ("64", 4): 15, ("128", 0): 900, ("128", 1): 200, ("128", 2): 120, ("128", 4): 80}
o = ["", "## Score of the timing run (written %s)" % subprocess.check_output(["date", "-u", "+%F %H:%M UTC"], text=True).strip(), "",
     "| case | threads | predicted s | measured mean s | spread (min to max) s | predicted/measured |", "|---|---|---|---|---|---|"]
for (c, th), p in pred.items():
    v = t[(c, th)]
    o.append("| %s points | %s | %d | %.1f | %.1f to %.1f | %.2f |" % (c, "Python" if th == 0 else th, p, st.mean(v), min(v), max(v), p / st.mean(v)))
o += ["", "The spread is the smallest and largest of three timings on a loaded machine, not an error bar of the mean.",
      "Met: the 1-thread gain of the timing run (-78% to -80% predicted, -79% measured); 4 threads gave more than predicted, 2 threads on 128 points less.",
      "Not met: the line 'Speed gain on one thread: -85% to -92%' of the first forecast; measured -79% at 64 and 128 points, and -75% to -82% in A, B and C (cmp/*.log, final/compare_A.log).",
      "Not met: 'step sizes identical in all three'. At the job's bits, B differs in 106 of 240 step sizes by at most 2e-10 of the step, as much as the Python loop differs from itself 64 bits wider (6.5e-11).", ""]
o += ["## Gain against the width of the numbers (cmp/scaling.txt, scaling_wide.txt)", "",
      "Case 12:64:4, J 40, Jc 150, tol 1e-40, send 1, 385 steps, 1 thread each, alternating Python and fast. Widths above 960 bits ran on a scratch build",
      "(`Big<N>` with N up to 32, which needs a longer ln 2 table; the branch's `Big<N>` stops at N = 15, 960 bits).", "",
      "| bits | limbs | Python s | fast s | change % |", "|---|---|---|---|---|"]
sc = {}
for f in ("scaling.txt", "scaling_wide.txt"):
    for l in open("/home/nathan/Source/out-1332fast/cmp/" + f):
        p = l.split()
        if len(p) >= 4 and p[0].isdigit():
            sc.setdefault(int(p[0]), {})[p[1]] = float(p[2])
for b in sorted(sc):
    d = sc[b]
    o.append("| %d | %d | %.0f | %.0f | %.1f |" % (b, -(-b // 64), d["py"], d["fast"], (d["fast"] / d["py"] - 1) * 100))
o += ["", "## Forecast for the runs of solutions 1 to 5 at D 200, 300, 500 and the %d cases near D = 3 that lose 150 digits or more (not started; the task says 22, the rule 0.92 a > 150 holds for 23 rows of the cone data, one of them, solution 10 at D 21, by 0.3 in a)" % sum(r["case"] == "near3" for r in rows), "",
      "Rules of the task. points = c Delta (D - 2), x 1.5 below D 20, rounded up to a multiple of 8; digits = 0.92 a + 23; J = 0.88 digits; bits = 3.33 (digits + 85);",
      "Jc/J of the nearest row (same solution, nearest in ln D) of data/cauchy_horizon.csv when that row has J above 70, else 4.5. a = (n/2)/min(1 - g0) from the cone data (forecast/cone_a.csv);",
      "for D 200 to 500 a and Delta are extrapolated from the last six D of each solution (a linearly in D, Delta linearly in 1/D); solution 2's cone data end at D 16.",
      "Steps: ln steps = 0.362 + 1.185 ln M + 0.693 ln D - 0.448 ln J + 0.336 ln send (fit to the 249 table runs of 60 s or more, rms 0.44 in ln, so a factor of 1.6",
      "one-sigma, spread of the fit over runs). Seconds = work x ns per work unit (a power law of the bits, 0.614, rms 0.44 in ln), work = steps (4.04 M J^2 + M^2 J) + 3.5 M Jc^2 + M^3 Jc/3.",
      "The model against the two timing cases: 137 s against 155 s measured (64 points), 1049 s against 1199 s (128 points): 0.88 both.",
      "Fast time = Python time x the ratio of the table above at the same bits (1 thread; the ratio is interpolated in ln bits; beyond 1792 bits it is set to 1, no gain).",
      "Forecast python h and fast h are for one thread on this loaded machine; four threads gave -92% against Python in the 576-bit cases.", "",
      "| solution | D | a | points | digits | J | Jc | bits | limbs | steps | Python h | fast h | change % | branch binary runs it |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
for r in rows:
    o.append("| %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (r["solution"], r["D"], r["a"], r["points"], r["digits"], r["J"], r["Jc"], r["bits"], r["limbs"], r["steps"], r["python_h"], r["fast_h"], r["change_pct"], "yes" if r["limbs_ok"] == "True" else "no"))
far = [r for r in rows if r["case"] == "far"]; near = [r for r in rows if r["case"] == "near3"]
f = lambda rs, k: sum(float(r[k]) for r in rs)
o += ["", "Totals (hours, one thread): far 15 cases, Python %.0f, fast %.0f; near D = 3, %d cases, Python %.0f, fast %.0f." % (f(far, "python_h"), f(far, "fast_h"), len(near), f(near, "python_h"), f(near, "fast_h")),
      "", "Where the change is 0.0 the fast loop gives no gain (above 1792 bits it was measured as -2% and the branch's Big<N> stops at 960 bits); those cases stay on the Python path.",
      "What each uncertainty is: steps and seconds are fits over the table's runs (rms 0.44 in ln each, so the product is uncertain by a factor of about 2); a and Delta at D 200 to 500 are",
      "extrapolations the cone data do not reach (solution 1 only goes to D 200, the others stop at D 16 to 79); the ratio column is one case (J 40) at J 40, so it is a guess where J is 100 or more.", ""]
open("/home/nathan/Source/out-1332fast/forecast.md", "a").write("\n".join(o))
print("\n".join(o[-12:]))
