p = 'solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()
new = '''def cmd_predict():
    """the pairs of light rings of a solution from its averaged ring alone, with no ring of the pulsing background used: predict --k=4 --D=3.9,4.2
    At each D: n of the averaged ring (family ham); for each whole m < n the drive F of harmonic m and the end n - m = delta = 3 (kappa F^2 / 4)^(1/3); the pair
    m exists where n - m > delta.  The last pair (m = 0): the fold of the static ring, and that fold moved by second-order averaging in the turning frame"""
    k = int(KW["k"]); sol = Solution(k, KW["bg"]); rows = []; hint = None; prof = []
    for D in [float(v) for v in KW["D"].split(",")]:
        mu, G = sol.at(D); r = center(Ham(mu, G, "ham"), hint=hint)
        if not r:
            print(f"  D {D:g}: no static ring"); rows.append([k, D, "static", "", "", "", "", "", ""]); continue
        hint = (r["x"], r["p"]); n = r["omega"]
        H = Ham(mu, G, "ham").harmonics(r["x"], r["p"], 2 * int(n) + 2)
        pairs = 1
        print(f"  D {D:g}: n {n:.4f} at x {r['x']:.4f}", flush=True)
        for m in range(1, int(n) + 1):
            nf = normal_form(r["A"], r["K"], H, m); d = shift(nf["kappa"], nf["F"])
            have = bool(n - m > d); pairs += have
            rows.append([k, D, m, n, nf["kappa"], nf["F"], float(d), float(n - m), int(have)])
            print(f"    m {m}: n - m {n - m:.4f}, delta {d:.4f} (kappa {nf['kappa']:.3f}, F {nf['F']:.4f}): pair {'yes' if have else 'no'}", flush=True)
        print(f"    pairs predicted: {pairs} (the last one included)")
        prof.append((D, pairs))
    Dg = float(KW["D"].split(",")[0])
    D0, r0 = static_fold(sol, "ham", Dg)
    print(f"  last pair, static fold: D {D0:.5f} at x {r0['x']:.4f}", flush=True)
    st = sol.stencil(D0)
    mu, G = sol.at(D0 - 0.01, st); r = center(Ham(mu, G, "ham"))
    about = (r0["x"], r0["p"], normal_form(r["A"], r["K"], r["H"], 0)["T"])
    got = walk_fold(sol, st, 0, about, 2, (0.0, 0.0, D0), [0.01, 0.1, 0.3, 1.0], False)
    D2 = float(got[1.0][2]) if 1.0 in got else float("nan")
    print(f"  last pair, second-order averaging: D {D2:.5f}")
    rows.append([k, D0, 0, "", "", "", "", "", "static"]); rows.append([k, D2, 0, "", "", "", "", "", "second order"])
    if "out" in KW:
        write_csv(KW["out"], ["solution", "D", "whole", "n", "kappa", "F", "delta", "n_minus_m", "pair"], rows)
    finish()


'''
mark = "# ------------------------------------------------------------------------------------------------ steps 5 and 7"
assert s.count(mark) == 1
s = s.replace(mark, new + mark)
s = s.replace("resonant=cmd_resonant, derive=cmd_derive)", "resonant=cmd_resonant, derive=cmd_derive, predict=cmd_predict)")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
