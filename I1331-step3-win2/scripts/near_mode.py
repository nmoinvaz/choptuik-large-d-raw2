# solution 1's eigenvalue nearest -9.28 at each N, weight and grid, from the table
import csv, sys
rows = list(csv.DictReader(open("D:/choptuik-1331control/solver/matter/data/near_start_second.csv", encoding="utf-8")))
for amp in ("1e-06", "scaled"):
    for matrix, cells in (("deflated", "4096"), ("deflated", "8192")):
        for w in ("flat", "x6"):
            out = []
            for N in range(7, 14):
                these = [complex(float(r["mu_re"]), float(r["mu_im"])) for r in rows
                         if (r["solution"], r["matrix"], r["cells"], r["weight"], r["N"], r["amplitude"]) == ("1", matrix, cells, w, str(N), amp)]
                if these:
                    g = min(these, key=lambda v: abs(v + 9.28))
                    out.append(f"N{N} {g.real:.3f}{g.imag:+.3f}j")
            print(amp, cells, w, ", ".join(out))
