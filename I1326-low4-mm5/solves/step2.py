# the M 96 solves of step 2 against the stored log-grid periods of solution 4
import csv, re
s4 = {r["D"]: float(r["Delta"]) for r in csv.DictReader(open("/Users/nathan/Worktrees/choptuik-large-d/low4/hp/data/points_log_s4.csv")) if r["solution"] == "4"}
for D in ("6", "5.5", "5.39", "5.28", "5.18", "5.08", "5"):
    m = re.search(r"^SOLVED.*? Delta ([0-9.]+) M \d+; constraint ([0-9.e+-]+), top quarter of harmonics ([0-9.e+-]+)", open(f"s/{D}.log").read(), re.M)
    print(f"D {D:5} Delta {float(m[1]):.12f} stored {s4[D]:.12f} diff {float(m[1]) - s4[D]:+.1e} constraint {m[2]} top {m[3]}")
