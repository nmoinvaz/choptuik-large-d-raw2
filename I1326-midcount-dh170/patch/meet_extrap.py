import csv
rows = list(csv.DictReader(open("/home/nathan/Worktrees/choptuik-large-d/midcount/solver/newmath/midcount_rates.csv")))
# gap of the two upper-middle lines of solution 2: from the counted D 18.895 (G1) and the nn = 24 grids of D 19 (G1, unsettled)
import re
def lines(fn):
    L = [tuple(map(float, m.groups())) for m in map(re.compile(r"\s+rate (\S+) phase (\S+) residual (\S+) change (\S+)").match, open(fn)) if m]
    return [v[0] for v in L if abs(v[1]) < 1e-6 and max(v[2], v[3]) < 1e-10]
a = lines("/home/nathan/Source/out-midcount/rates/all/s2_18.895_G1.out")
b = lines("/home/nathan/Source/out-midcount/rates/unsettled/s2_19_G1.out")
gap = lambda x: [v for v in x if 2.2 < v < 2.55]
ga, gb = gap(a), gap(b)
print("D 18.895 lines", ga, "D 19 lines", gb)
s = lambda x: (max(x) - min(x)) ** 2
d = 19 - 18.895
print("gap^2", s(ga), s(gb), "zero of the straight line in gap^2 at D", 19 + s(gb) * d / (s(ga) - s(gb)))
