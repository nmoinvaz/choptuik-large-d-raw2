# the other solver's rates of solution 2 at D 20.043653 as eigenvalues of the pass map, mu = -exp(lambda Delta/2),
# against the values of the pass matrix
import cmath, csv
half = 2.313280324552 / 2
other = {}
for r in csv.DictReader(open("D:/choptuik-1331control-out/step3/rt_modes_other.csv", encoding="utf-8")):
    if r["solution"] == "2" and r["D"].startswith("20.04365"):
        lam = complex(float(r["lambda"]), float(r["lambda_im"] or 0))
        other[round(lam.real, 1), int(r["M"])] = lam
last = {}
for (k, M), lam in sorted(other.items()):
    last[k] = (M, lam)
rows = list(csv.DictReader(open("D:/choptuik-1331control/solver/matter/data/near_start_second.csv", encoding="utf-8")))
for k, (M, lam) in sorted(last.items(), reverse=True):
    mu = -cmath.exp(lam * half)
    print(f"lambda {lam.real:.6f}{lam.imag:+.6f}i (M {M}): mu {mu.real:.3f}{mu.imag:+.3f}i, |mu| {abs(mu):.2f}")
    for matrix, cells in (("deflated", "8192"), ("extrapolated", "8192*")):
        for w in ("flat", "x6"):
            out = []
            for N in ("7", "8", "9", "10"):
                got = [complex(float(r["mu_re"]), float(r["mu_im"])) for r in rows
                       if (r["solution"], r["matrix"], r["cells"], r["weight"], r["N"], r["amplitude"]) == ("2", matrix, cells, w, N, "1e-06")]
                best = min(got, key=lambda v: min(abs(v - mu), abs(v - mu.conjugate())))
                out.append(f"{min(abs(best - mu), abs(best - mu.conjugate())) / abs(mu):.0%}")
            print(f"  nearest value of {matrix} {cells} {w}, distance over |mu| at N 7..10: {' '.join(out)}")
