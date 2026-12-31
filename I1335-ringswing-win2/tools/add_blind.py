p = 'solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()
new = '''def cmd_blind():
    """step 6, after the prediction: the last pair of solution --k=4 on the full equations.  Its fold (trace 2) is walked from the fold of the averaged
    background up to full pulsing; both rings are then followed down in D from that fold to --D=3.9; light_rays_higher.py's own integrator and Newton scan
    must close the same unstable ray there.  --mutate=period (the half echo times 1.1) must fail"""
    import light_rays_higher as HI
    k = int(KW.get("k", 4)); Dt = float(KW.get("D", "3.9")); sol = Solution(k, KW["bg"]); rows = []
    period = 2 * np.pi * (1.1 if MUT == "period" else 1.0)
    D0, ring = static_fold(sol, "ham", Dt)
    u = np.array([ring["x"], ring["x"] * ring["p"], D0])
    rows.append(["fold", "", 0.0, D0, u[0], u[1], "", 2.0, ""])
    E = End(sol, "ham", period=period)
    path = [(0.0, u)]; sval = 0.0; step = 0.05
    while sval < 1.0:
        nxt = min(1.0, sval + step)
        if len(path) > 1:
            (sa, ua), (sb, ub) = path[-2], path[-1]
            guess = ub + (ub - ua) * (nxt - sb) / (sb - sa)
        else:
            guess = path[-1][1]
        r = E.solve(guess, nxt)
        if r is None or np.abs(r[0] - guess).max() > 0.08:
            step /= 2
            if step < 2e-3:
                break
            continue
        sval = nxt; path.append((sval, r[0])); step = min(step * 1.5, 0.15)
        rows.append(["fold", "", sval, r[0][2], r[0][0], r[0][1], "", 2.0, ""])
        print(f"  s {sval:.4f}: D_end {r[0][2]:.6f} x {r[0][0]:.5f} y {r[0][1]:.5f}", flush=True)
    check(f"solution {k} the fold reaches full pulsing", sval == 1.0, f"s {sval:.4f}, D {path[-1][1][2]:.6f}")
    if sval < 1.0:
        finish()
    fold = path[-1][1][:2]; Df = float(path[-1][1][2])

    def ring_at(D, z):
        mu, G = sol.at(D)
        return closed_ray(Field(mu, G, period=period), z, tol=1e-11)
    # just below the fold the two rings lie on opposite sides of it: find one, mirror it for the other
    near = Df - 0.0005; first = None
    for off in ((0.002, -0.025), (-0.002, 0.025), (0.001, -0.012), (-0.001, 0.012)):
        first = ring_at(near, fold + np.array(off))
        if first and np.abs(np.array([first["x"], first["y"]]) - fold).max() > 1e-3:
            break
    assert first, "no ring just below the fold"
    a = np.array([first["x"], first["y"]])
    ends = {}
    for start in (a, 2 * fold - a):
        hist = [(0.0, fold)]; D = near; step = 0.0005; guess = start; q = None; last = None
        while True:
            t = math.sqrt(Df - D)
            if len(hist) > 2:
                (ta, za), (tb, zb) = hist[-2], hist[-1]
                guess = zb + (zb - za) * (t - tb) / (tb - ta)
            q = ring_at(D, guess)
            z = None if q is None else np.array([q["x"], q["y"]])
            if z is None or np.abs(z - guess).max() > 0.02 or np.abs(z - hist[-1][1]).max() < 1e-5:
                step /= 2
                if step < 2e-5 or len(hist) < 2:
                    break
                D = Df - hist[-1][0] ** 2 - step
                continue
            hist.append((t, z)); last = q
            side = "unstable" if q["tr"] > 2 else "stable" if q["tr"] > -2 else "period doubled"
            rows.append(["ring", side, 1.0, D, q["x"], q["y"], q["turns"], q["tr"], q["rot"]])
            if D <= Dt + 1e-12:
                ends["plus" if q["tr"] > 0 else "minus"] = q
                break
            step = min(step * 1.3, 0.003)
            D = max(D - step, Dt)
        if last:
            print(f"  D {Df - hist[-1][0] ** 2:.6f}: x {last['x']:.6f} y {last['y']:.6f} turns {last['turns']:.4f} trace {last['tr']:+.4f}", flush=True)
    check(f"solution {k} both rings followed down to D {Dt:g}", len(ends) == 2, f"{len(ends)} of 2")
    if len(ends) == 2:
        L = HI.load_rays(); b = HI.rt_state_class(L)(os.path.join(KW["bg"], f"s{k}_{Dt:g}_nq128.npz"))
        q = ends["plus"]
        zz, Phi, ang, nr, _ = L.closed_rays(b, np.linspace(q["x"] - 0.02, q["x"] + 0.02, 5), np.linspace(q["y"] - 0.08, q["y"] + 0.08, 5), 200, (b.XLO, 1.0))
        hit = [(abs(zz[0, j] - q["x"]) + abs(zz[1, j] - q["y"]), float(Phi[0, 0, j] + Phi[1, 1, j])) for j in np.flatnonzero(nr < 1e-9)]
        d, tr = min(hit) if hit else (float("inf"), float("nan"))
        check(f"solution {k} light_rays_higher.py closes the same ray", d < 1e-6 and abs(tr - q["tr"]) < 1e-3 * abs(q["tr"]),
              f"distance {d:.1e}, trace {tr:+.4f} against {q['tr']:+.4f}")
    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["kind", "side", "s", "D", "x", "y", "turns", "trace", "rotation"], rows)
    finish()


'''
mark = "# ------------------------------------------------------------------------------------------------ steps 5 and 7"
assert s.count(mark) == 1
s = s.replace(mark, new + mark)
s = s.replace("derive=cmd_derive, predict=cmd_predict)", "derive=cmd_derive, predict=cmd_predict, blind=cmd_blind)")
open(p, 'w', encoding='utf-8', newline='\n').write(s)
