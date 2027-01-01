import csv, sys, time
sys.path.insert(0, ".")
import miss_map as m
S, E = "/Users/nathan/Source/out-branch/states_alt/I1326-dseries-dh610/states", "/Users/nathan/Source/out-branch/target/release/ladder"
old = {(r["number"], r["ln_size"]): list(r.values()) for r in csv.DictReader(open("data/miss_map.csv"))}
for x in (0.5, 3.0, 5.5):
    t = time.time(); rows = m.column((S, E, x)); same = bad = 0
    for x_, r, w, A, g, h in rows:
        new = [f"{x_:.6f}", f"{r:.6f}", f"{w:.8f}", f"{A:.8f}", f"{g:.6e}", f"{h:.6e}"]
        o = old[(new[0], new[1])]; ok = o == new; same += ok; bad += not ok
        if not ok and bad < 4: print("differ", o, new)
    print(x, len(rows), "same", same, "differ", bad, f"{time.time()-t:.0f}s", flush=True)
