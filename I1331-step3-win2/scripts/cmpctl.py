# step 2's matrix values before and after the passes' amplitude change, from the two tables
import csv
old, new = ({r["row"]: r for r in csv.DictReader(open(p, encoding="utf-8"))} for p in
            ("D:/choptuik-1331control-out/step3/control_old.csv",
             "D:/choptuik-1331control/solver/matter/data/near_start_control.csv"))
print("rows", len(old), len(new), "changed non-matrix rows:", sum(old[k] != new[k] for k in old if not k.startswith("matrix")))
for label, rows in (("1e-6", old), ("scaled", new)):
    lead = {}
    for k, r in rows.items():
        if k.startswith("matrix1-"):
            lead[int(r["degree"]), r["weight"], int(r["cells"])] = float(r["growth"])
    f = [lead[8, "flat", c] for c in (2048, 4096, 8192)]
    print(label, "N8 flat", " ".join(f"{v:.3f}" for v in f), f"(4 v8192 - v4096)/3 {(4 * f[2] - f[1]) / 3:.3f}")
    for name, Ns in (("N 7..8", (7, 8)), ("N 4..6", (4, 5, 6))):
        vals = [v for (N, w, c), v in lead.items() if N in Ns and c == 8192]
        print(label, name, f"8192, {len({w for N, w, c in lead if N in Ns})} weights: {max(vals):.3f} to {min(vals):.3f}")
