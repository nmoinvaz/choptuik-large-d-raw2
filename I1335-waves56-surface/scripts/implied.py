import csv, sys
import numpy as np
sys.path.insert(0, "C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath")
rings = [r for r in csv.DictReader(open("C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath/waves_higher_rings56.csv")) if r["solution"] == "5" and r["D"] == "4.2" and r["rank"] == "0"][0]
h = float(rings["half_echo"]); D = 4.2
t = complex(float(rings["turns_re"]), float(rings["turns_im"])); tr = complex(float(rings["trace_re"]), float(rings["trace_im"]))
w = np.arccos(tr / 2)
if w.imag * t.imag < 0:
    w = -w
per = 2 * np.pi / h
def fold(f):
    return abs(f - per * np.round(f / per))
print("h %.4f period %.5f turns %s w %s" % (h, per, t, w))
for l in (8, 16, 24, 32):
    L = l + (D - 3) / 2
    z = L * 2 * np.pi * t + w / 2
    print("l %d ring rate %+.4f freq %.4f  signed %.4f   without w/2: %.4f" % (l, (D - 2) / 2 - abs(z.imag) / h, fold(z.real / h), (z.real / h) % per, fold((L * 2 * np.pi * t.real) / h)))
for name, a, b in (("dxi .0075", 0.62579 + 0.1671j, 0.44746 + 0.1191j), ("dxi .01", 0.62719 + 0.1671j, 0.44137 + 0.1302j)):
    slope = (a.real - b.real) / 8
    print("%s: implied |Im turns| %.5f (ring %.5f), intercept %.4f (ring %.4f)" % (name, slope * h / (2 * np.pi), abs(t.imag), a.real + 8.6 * slope, (D - 2) / 2 - abs(w.imag) / 2 / h))
    for sa in (1, -1):
        for sb in (1, -1):
            d = (sb * b.imag - sa * a.imag) % per
            base = (8 * 2 * np.pi * t.real / h) % per
            for sgn, v in (("same", base), ("flipped", per - base)):
                if abs(d - v) < 0.012:
                    print("   freq step %.4f against ring %.4f (%s): offsets %.4f %.4f" % (d, v, sgn, (sa * a.imag - (1 if sgn == "same" else -1) * ((8.6 * 2 * np.pi * t + w / 2).real / h)) % per, (sb * b.imag - (1 if sgn == "same" else -1) * ((16.6 * 2 * np.pi * t + w / 2).real / h)) % per))
