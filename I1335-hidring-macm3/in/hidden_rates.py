import csv, io, subprocess, numpy as np
R = {3.475: (1.7058098204562417, .00074502, 1.72585 - 2.52433j), 3.5: (1.7113954665442273, .00369157, 1.26676 - 4.51333j)}
def git(name): return csv.DictReader(io.StringIO(subprocess.run(["git", "-C", "/Users/nathan/Source/choptuik-large-d", "show", "origin/wip/i1335-d35two:solver/newmath/" + name], capture_output=True, text=True).stdout))
rows = {}
for name in ("wave_lobes_rates.csv", "wave_lobes_above.csv"):
    for r in git(name): rows[int(r["l"]), round(float(r["D"]), 4)] = float(r["re"])
print("   D    l   solved     ring only   + next  | ring only miss   L*T*miss")
for D, (T, im, tr) in R.items():
    w = np.arccos(tr / 2 + 0j); lossw = abs(w.imag) / 2; last = []
    for (l, d), re in sorted(rows.items()):
        if d != D or l < 4: continue
        n = D - 2; L = l + (n - 1) / 2; p = n / 2 - L * im * 2 * np.pi / T - lossw / T; last.append((l, L, re, p))
    c = last[-1]; K = (c[2] - c[3]) * c[1] * T
    for l, L, re, p in last: print("%.3f %4d  %+.5f   %+.5f   %+.5f  | %+.5f   %+.4f" % (D, l, re, p, p + K / (L * T), p - re, (re - p) * L * T))
    print("   per lobe %.5f, zero point %.4f, |Im w| %.4f Re w %.4f" % (im * 2 * np.pi / T, lossw / T, abs(w.imag), w.real))
