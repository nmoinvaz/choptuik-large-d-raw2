import csv
G = {float(r["D"]): (float(r["gamma"]), r["kind"]) for r in csv.DictReader(open("/home/nathan/Worktrees/choptuik-large-d/midcount/hp/data/gamma_all.csv"))}
for r in csv.DictReader(open("/home/nathan/Worktrees/choptuik-large-d/midcount/solver/newmath/midcount_rates.csv")):
    if r["solution"] == "1" and r["agreed"] == "1":
        D = float(r["D"]); gam, kind = G[D]; x = float(r["rate"])
        print(f"s1 D {D:g} {r['grid']}: rate {x:.9f}  1/gamma {1/gam:.9f} ({kind})  relative diff {x*gam-1:+.1e}")
