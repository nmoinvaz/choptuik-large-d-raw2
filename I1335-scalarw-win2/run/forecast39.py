"""forecast of l = 2 at D 3.95, 3.90, 3.85 from the rows at D 3.7, 3.8, 4 of scalar_waves_rates.csv: the parabola through the three, and the straight line between 3.8 and 4"""
import csv, numpy as np
rows = list(csv.DictReader(open("D:/choptuik-scalarw/solver/newmath/scalar_waves_rates.csv", encoding="utf-8")))
v = {D: max(float(r["re"]) for r in rows if float(r["D"]) == D and r["l"] == "2" and r["physical"] == "1") for D in (3.7, 3.8, 4.0)}
p = np.polyfit(list(v), list(v.values()), 2)
for D in (3.95, 3.9, 3.85):
    print(f"D {D}: parabola {np.polyval(p, D):+.4f}, line 3.8 to 4 {v[3.8] + (D - 3.8) / 0.2 * (v[4.0] - v[3.8]):+.4f}")
