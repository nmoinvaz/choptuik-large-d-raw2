p = 'D:/choptuik-ringswing/solver/newmath/ring_resonance.py'
s = open(p, encoding='utf-8').read()


def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)


code = '''def cmd_further():
    """a further pair of a solution with no rings on record: its end on the full equations, walked up in s from the resonant start at weak pulsing, and both
    its rings followed down from there to --D.  --k solution, --m whole number, --start a D just above the end at s = 0.01"""
    k, m = int(KW["k"]), int(KW["m"]); sol = Solution(k, KW["bg"]); s0 = 0.01; rows = []; name = f"solution {k} m {m}"

    def at(D):
        mu, G = sol.at(D, sol.stencil(float(KW["D"]) + 0.05)); h = Ham(mu, G, "ham"); r = center(h)
        return r, normal_form(r["A"], r["K"], h.harmonics(r["x"], r["p"], 2 * m + 2), m), h

    def g(D):
        nf = at(D)[1]
        return nf["omega"] - m - shift(nf["kappa"], nf["F"], s0)

    a, b = float(KW["start"]), float(KW["start"]) - 0.02; ga, gb = g(a), g(b)
    for _ in range(20):
        a, b, ga = b, b - gb * (b - a) / (gb - ga), gb; gb = g(b)
        if abs(b - a) < 1e-7:
            break
    r, nf, h = at(b)
    c = substitute(substitute(h.harmonics(r["x"], r["p"], 2 * m + 2)[m], nf["T"]), ZQ)[1, 0]
    w0 = -np.cbrt(s0 * nf["F"] / (2 * nf["kappa"])) * np.conj(c) / abs(c)                    # the merged ring of the driven oscillator
    dq = nf["T"] @ (math.sqrt(2) * np.array([w0.real, w0.imag]))
    x = r["x"] + dq[0]
    E = End(sol, "ham"); sigma = s0 ** (1 / 3); step = 0.07
    q = E.solve(np.array([x, x * (r["p"] + dq[1]), b]), s0)
    assert q is not None, "no end at the start"
    path = [(sigma, q[0])]; rows.append(["end", s0, q[0][2], q[0][0], q[0][1], 2.0, rotation(q[1], q[2])])
    while sigma < 1 - 1e-12 and step > 2e-3:
        nxt = min(1.0, sigma + step)
        guess = path[-1][1] if len(path) < 2 else path[-1][1] + (path[-1][1] - path[-2][1]) * (nxt - sigma) / (sigma - path[-2][0])
        got = E.solve(guess, nxt ** 3)
        if got is None or np.abs(got[0] - guess).max() > 0.08:
            step /= 2
            continue
        q = got; sigma = nxt; path.append((sigma, q[0])); step = min(0.07, step * 1.4)
        rows.append(["end", sigma ** 3, q[0][2], q[0][0], q[0][1], 2.0, rotation(q[1], q[2])])
    u, M, rot, _ = q; turns = rotation(M, rot)
    check(f"{name}: the end reaches full pulsing", sigma > 1 - 1e-12, f"s {sigma ** 3:.4f}, D {u[2]:.6f}")
    want = m + 1 if MUT == "whole" else m                                                    # the control: the next whole number
    check(f"{name}: the rotation number at the end is {want}", abs(turns - want) < 1e-3, f"D {u[2]:.6f}, rotation {turns:.5f}")
    print(f"  {name}: the pair ends at D {u[2]:.6f}", flush=True)
    target = float(KW["D"]); D0 = u[2] - 0.002
    v = np.linalg.svd(ring_rotation(sol, u[2], u[:2], 1.0)["M"] - np.eye(2))[2][-1]            # the direction in which the two rings part
    v = v / abs(v[0] if abs(v[0]) > 0.05 else v[1]); rings = []
    for eps in (0.004, 0.008, 0.015, 0.025, -0.004, -0.008, -0.015, -0.025):
        w = ring_rotation(sol, D0, u[:2] + eps * v, 1.0)
        if w and all(abs(w["x"] - o["x"]) > 1e-4 or abs(w["y"] - o["y"]) > 1e-3 for o in rings):
            rings.append(w)
        if len(rings) == 2:
            break
    check(f"{name}: two rings just below the end", len(rings) == 2, f"{len(rings)} at D {D0:.5f}")
    for i, w in enumerate(rings):
        D = D0; track = [(D, np.array([w["x"], w["y"]]))]; step = 0.003; last = w
        while D > target + 1e-12 and step > 1e-5:
            nxt = max(target, D - step)
            guess = track[-1][1] if len(track) < 2 else track[-1][1] + (track[-1][1] - track[-2][1]) * (nxt - D) / (D - track[-2][0])
            got = ring_rotation(sol, nxt, guess, 1.0)
            if got and np.abs(np.array([got["x"], got["y"]]) - guess).max() < 0.02:
                D = nxt; track.append((D, np.array([got["x"], got["y"]]))); last = got; step = min(0.02, step * 1.4)
            else:
                step /= 2
        check(f"{name}: ring {i + 1} followed down to D {target:g}", abs(D - target) < 1e-9, f"D {D:.5f}, trace {last['tr']:+.4f}, rotation {last['rot']:.4f}")
        rows.append([f"ring {i + 1}", 1.0, D, last["x"], last["y"], last["tr"], last["rot"]])
    if "out" in KW and MUT is None:
        write_csv(KW["out"], ["row", "s", "D", "x", "y", "trace", "rotation"], rows)
    finish()


'''
sub('FAMS = ("ham", "mean", "inv1", "ln", "inv2")', code + 'FAMS = ("ham", "mean", "inv1", "ln", "inv2")')
sub('normal=cmd_normal, low=cmd_low)', 'normal=cmd_normal, low=cmd_low, further=cmd_further)')
a = '    ring_resonance.py blind --k=4 --bg=DIR --out=CSV [--mutate='
sub(a, '''    ring_resonance.py further --k=4 --m=1 --start=3.87 --D=3.6 --bg=DIR --out=CSV [--mutate=whole]   a further pair's end and its two rings below it
''' + a)
sub('    ring_resonance.py low --bg=BGLOW --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv\n',
    '    ring_resonance.py low --bg=BGLOW --out=ring_resonance_low.csv --ends_out=ring_resonance_low_ends.csv\n'
    '    ring_resonance.py further --k=4 --m=1 --start=3.87 --D=3.6 --bg=BG4LOW --out=ring_resonance_further.csv\n'
    '    ring_map.py pairs BGLOW/s1_*.npz --solution=1 --xmin=0.005 --nx=56 --csv=ring_resonance_low_search.csv\n')
open(p, 'w', encoding='utf-8', newline='\n').write(s)
