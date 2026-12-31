#!/usr/bin/env python3
"""one_line_check.py: the coordinator's line "growing modes M against <F^2>/2 + e, with and without an echo" (anim/modes/one_line.py), taken apart.

e = (1/pi)[arg Gamma(1 + i w) + w ln(2 atanh(k_shape)/w^2)], 0 without an echo.  Forecasts: forecast_line.md.
    one_line_check.py [--mutate=number]   four parts; exit 1 when a part fails.  --mutate=number takes one_line.py's numbering (M = number) without an echo
Reads ladder_law_states.csv, no_echo_phase.csv, no_echo_modes.csv, cone_law_J.csv (repository), no_echo_counts.csv and high_centers.csv (here: counts of no_echo_modes.py --count and
the centers of solutions 110 and 125 from the raw states)."""
import csv, math, os, sys
import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline
HERE = os.path.dirname(os.path.abspath(__file__)); R = "~/Source/choptuik-large-d/"; MUT = "--mutate=number" in sys.argv; sys.argv = sys.argv[:1]; bad = 0
sys.path[:0] = [R + "solver/newmath", R + "solver/inner_conv"]
import cone_law as CL
import limit_next as L
rd = lambda p: list(csv.DictReader(open(p if p[0] == "/" else R + p)))
def e(w, t0): return (float(mp.im(mp.loggamma(1 + 1j * mp.mpf(w)))) + w * math.log(2 * t0 / w ** 2)) / math.pi
def say(ok, t):
    global bad
    bad += not ok; print(("PASS " if ok else "FAIL ") + t)


S = {int(r["solution"]): (float(r["omega"]), math.atanh(float(r["k"])), float(r["half_mean_F2"])) for r in rd("solver/inner_conv/data/ladder_law_states.csv")}
rem = {k: 2 * k - 1 - s - e(w, t) for k, (w, t, s) in S.items()}
c = [s + e(w, t) - 2 * L.LEFT[k].imag / 2 / math.pi for k, (w, t, s) in S.items()]
say(max(c) - min(c) < 2e-3 and abs(np.mean(c) - 0.5) < 2e-3, f"1. with an echo <F^2>/2 + e is twice the phase of the period condition plus {np.mean(c):.4f} (spread {max(c) - min(c):.0e}, 60 solutions): the step of 2 per solution is forced")
r2 = {int(r["number"]): float(r["r2"]) / 2 for r in rd("solver/newmath/no_echo_phase.csv")}; rows = rd("solver/newmath/no_echo_modes.csv") + rd(HERE + "/no_echo_counts.csv"); t = {}; off = []
for r in rows:
    if r["winding"] == "nan": continue
    g = sum(1 for v in r["real_rates"].split() if float(v) > 1e-6 and abs(float(v) - 1) > 1e-6); full = round(float(r["winding"])) - (2 if r["D"] == "inf" else 1); number = int(r["j"]) + 1
    t[(r["D"], number)] = full; off.append(full - (number if MUT else number - 1)); short = full - g
    if short: print(f"   number {number}: the winding holds {short} more than the search on the real axis finds (its step is 0.05), so two close or complex rates")
    if short % 2: off[-1] = 99
say(not any(off), f"2. without an echo solution number q (r = 1 is number 1) has q - 1 growing modes besides the shift of time, in all {len(off)} counts (infinite D: numbers 1 to {max(q for D, q in t if D == 'inf')}; D 5, 7, 12, 22)")
v = {q: t[("inf", q)] - r2[q] for D, q in t if D == "inf"}; print("   M - r^2/2 without an echo: " + ", ".join(f"{q}: {v[q]:+.3f}" for q in sorted(v)) + f"; at 100 it is {99 - r2[100]:+.3f} if the pattern goes on, the limit is +1/4")
print("   M - sum with an echo:      " + ", ".join(f"{k}: {rem[k]:+.3f}" for k in (1, 2, 3, 5, 8, 10, 20, 50, 100)))
d = [rem[k] - v[2 * k] for k in (1, 2, 3, 4) if 2 * k in v]; print(f"   at the same phase (echo k, no echo number 2k) the two differ by {', '.join(f'{x:.2f}' for x in d)}: two lines, about one mode apart")
cases, find = CL.conditions(); ks = sorted(S); W = np.array([S[k][0] for k in ks]); A = np.array([rem[k] for k in ks]); f = CubicSpline(W, A); g = lambda w: float(f(w)) if w >= W[0] else A[0] + (A[4] - A[0]) / (W[4] - W[0]) * (w - W[0]); miss = []
print("3. finite D, with M counted there: solution, D, omega, M - (J + e), M - (twice the phase of the period condition at that D + 1/2), and the value at infinite D at the same omega (a line below omega 3.82)")
for k, D in ((1, 10), (1, 20.04), (1, 60.3), (2, 12), (2, 16), (3, 24.4812), (3, 39.11), (3, 63.8), (4, 30.5369), (4, 46), (4, 68), (5, 39.6), (5, 46), (5, 79)):
    q = min((r for r in rd("solver/newmath/cone_law_J.csv") if r["D"] != "inf" and int(r["solution"]) == k), key=lambda r: abs(float(r["D"]) - D)); n, x, w, J = float(q["D"]) - 2, float(q["x"]), float(q["omega"]), float(q["J"])
    z = find(k, n, x, w); a = 2 * k - 1 - J - e(w, z[2]); b = 2 * k - 1 - 2 * L.balance(w, n, z[2]).imag / 2 / math.pi - 0.5; miss.append((k, abs(b - g(w)))); print(f"   {k} {n + 2:8.3f} {w:.3f} {a:+.3f} {b:+.3f} {g(w):+.3f}")
say(max(m for k, m in miss if k > 1) < 0.06, f"3. for solutions 2 to 5 the line holds at finite D with the phase condition of that D (largest difference {max(m for k, m in miss if k > 1):.3f}), not with <F^2>/2 + e as it stands; solution 1 is off by up to {max(m for k, m in miss if k == 1):.2f}")
tau = {8: -0.034, 12: -0.043, 16: -0.071, 20: -0.127, 28: -0.187}; h = {int(r["solution"]): 2 * int(r["solution"]) - 1 - float(r["half_mean_F2"]) - e(float(r["omega"]), math.atanh(float(r["shape_number"]))) for r in rd(HERE + "/high_centers.csv")}
print("4. the drift: k, M - sum, 1 - 2 (turns of the tail's own factor, measured, LADDER_LAW.md): " + "; ".join(f"{k}: {rem[k]:.3f}, {1 - 2 * a:.3f}" for k, a in tau.items()))
say(max(abs(rem[k] - 1 + 2 * a) / 2 for k, a in tau.items()) < 0.05, "4. the drift is the angle of the tail's own factor, within 0.04 turn from solution 8 on")
print(f"   per five solutions it grows by {rem[55] - rem[50]:.4f} (50 to 55), {rem[80] - rem[75]:.4f} (75 to 80), {rem[100] - rem[95]:.4f} (95 to 100), {(h[110] - rem[100]) / 2:.4f} (100 to 110), {(h[125] - h[110]) / 3:.4f} (110 to 125); values 100: {rem[100]:.4f}, 110: {h[110]:.4f}, 125: {h[125]:.4f}")
say(abs(h[110] - 1.861) < 0.003 and abs(h[125] - 1.867) < 0.008, "4. solutions 110 and 125 lie where the forecast put them (1.861 +- 0.003, 1.867 +- 0.008): the drift comes to a stop")
print("FAIL" if bad else "PASS"); sys.exit(1 if bad else 0)
