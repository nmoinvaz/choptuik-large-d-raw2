# solution 2 from the M = 25 and the M = 21 states: the control's distance at Delta/4 and Delta/2 and alpha of the
# scale direction, from the state (t*/c0 - 1) and from the two symmetry passes
import os, sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
W = "D:/choptuik-large-d-raw2/I1331-step3-win2"
for cells in (4096, 8192):
    for M, sub in ((25, "s2"), (21, "s2m21"), ("25, shapes of degree 24", "s2g")):
        d = f"{W}/{sub}"
        need = [f"{d}/{n}_{cells}.npz" for n in ("in", "ctrlpw", "run_gauge_T", "run_gauge_scale")]
        if not all(os.path.exists(p) for p in need):
            print(f"M {M}, {cells} cells: not all runs yet")
            continue
        run, C = ns.load_run(np, need[0]), ns.load_run(np, need[1])
        rows = ns.symmetry_rows(np, C, d, cells, "2")
        r = next(r for r in rows if r["mark"] == "scale")
        print(f"M {M}, {cells} cells: distance at Delta/4 {ns.distance(np, run, 4):.6e}, at Delta/2 {ns.distance(np, run, 8):.6e}; "
              f"alpha from the state {ns.gauge_share(np, C):.6f}, from the passes {float(r['coef_T']) + float(r['share']):.6f}; "
              f"scale lambda {r["lambda_re"]}; share of the passes outside the two directions {r["residual"]}; Delta {C['meta']['delta']:.12f}")
